"""Build v0.3.33: native main-code scan region, English tables and assets.

Boot isolation only, not a playable translation. Dry run unless --write.
"""
import argparse
import hashlib
import json
import struct
import subprocess

from sp_disc import ROOT, SOURCE, SOURCE_SHA, EXE, Disc, require, file_sha, sha
from build_native_font_diagnostic import verify_libraries
from build_reserved_boot_diagnostic import HEAP_WORDS, NATIVE_EXE_SHA
from ps2_elf_layout import headers, simulate_loadfile, BLOCK_SIZES

BASE_SHA = '3c11d2aa5a46452f99e6189f2d522b04f42d73c9251c5244ed381bff6d960e00'
BASE_EXE_SHA = 'f998613550424f453cb2f3aba848f09e54d098cc186ecb7eb6f178b328cd1748'
CONTROL_EXE_SHA = '02479381d443a4c75b36d017ad7b031bbccfd15dc3d3db40d3ace31ed4bfa0cc'
# Same conservative main-code scan window used by reuse_system_text.py.
# The final changed word is at 0x33D5F8; no changes occur in the gap to CODE_END.
CODE_START, CODE_END = 0x980, 0x34e000


def plan(base, native, control):
    original, english, reserved = native.read(EXE), base.read(EXE), control.read(EXE)
    require(sha(original) == NATIVE_EXE_SHA, 'Native executable drift')
    require(sha(english) == BASE_EXE_SHA, 'v0.3.32 executable drift')
    require(sha(reserved) == CONTROL_EXE_SHA, 'v0.3.31 control executable drift')
    payload = bytearray(english)
    payload[CODE_START:CODE_END] = original[CODE_START:CODE_END]
    for offset, expected in HEAP_WORDS.items():
        require(struct.unpack_from('<I', english, offset)[0] == expected, 'Heap preimage drift')
        payload[offset:offset+4] = english[offset:offset+4]
    changed = [i for i in range(0, len(english)-3, 4) if payload[i:i+4] != english[i:i+4]]
    require(len(changed) == 134 and changed[0] == 0xd6a2c and changed[-1] == 0x33d5f8,
            'Unexpected code edit inventory')
    require(all(CODE_START <= i < CODE_END and i not in HEAP_WORDS for i in changed),
            'Unexpected changes outside main-code scan window')
    require(payload[CODE_START:CODE_END] == reserved[CODE_START:CODE_END],
            'Main code does not match v0.3.31 control')
    require(payload[:CODE_START] == english[:CODE_START] and payload[CODE_END:] == english[CODE_END:],
            'ELF metadata, translated tables or added segment changed')
    require(headers(payload) == headers(english), 'ELF headers changed')
    for block in BLOCK_SIZES:
        require(simulate_loadfile(payload, block)['ok'], 'Loader-model failure')
    libraries = verify_libraries(payload, base)
    entry = base.entries[EXE]
    require(entry['lba'] == 1836550 and entry['size'] == len(payload), 'Boot extent drift')
    require(EXE not in base.runtime, 'Unexpected executable runtime mapping')
    return bytes(payload), changed, libraries


def make_patch(source, target, patch, source_hash, target_hash):
    require(not patch.exists(), 'Patch already exists: '+patch.name)
    require(file_sha(source) == source_hash, 'Patch source image hash mismatch')
    xdelta = str(ROOT.parent / 'SRW Z/xdelta3.exe')
    print('Encoding '+patch.name, flush=True)
    subprocess.run([xdelta, '-e', '-9', '-A', '-s', str(source), str(target), str(patch)], check=True)
    print('Verifying complete reconstruction: '+patch.name, flush=True)
    digest, size = hashlib.sha256(), 0
    with subprocess.Popen([xdelta, '-d', '-c', '-s', str(source), str(patch)], stdout=subprocess.PIPE) as process:
        while block := process.stdout.read(8 << 20):
            digest.update(block)
            size += len(block)
        require(process.wait() == 0, 'Patch decode failed')
    require(digest.hexdigest() == target_hash and size == target.stat().st_size, 'Reconstruction mismatch')
    receipt = dict(source_sha256=source_hash, target_sha256=target_hash, target_bytes=size,
                   patch=patch.name, patch_bytes=patch.stat().st_size, patch_sha256=file_sha(patch),
                   roundtrip_verified=True)
    patch.with_suffix('.json').write_text(json.dumps(receipt, indent=2)+'\n', encoding='utf-8')
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    base_path = ROOT / 'work/output/SRW Z Special Disc Diagnostic v0.3.32.iso'
    control_path = ROOT / 'work/output/SRW Z Special Disc Diagnostic v0.3.31.iso'
    target = ROOT / 'work/output/SRW Z Special Disc Diagnostic v0.3.33.iso'
    upgrade = ROOT / 'work/output/SRWZ-SP-Diagnostic-v0.3.32-to-v0.3.33.xdelta'
    original_patch = ROOT / 'work/output/SRWZ-SP-Diagnostic-v0.3.33-from-original.xdelta'
    base = Disc(base_path)
    payload, changed, libraries = plan(base, Disc(SOURCE), Disc(control_path))
    print('v0.3.33: restore 134 main-code words; retain matching translated tables and assets.', flush=True)
    print('Library records verified: '+str(libraries), flush=True)
    if not args.write:
        print('DRY RUN: no files written')
        return
    require(not any(p.exists() for p in (target, upgrade, original_patch)), 'Diagnostic output already exists')
    offset = base.entries[EXE]['lba'] * 2048
    source_digest, target_digest, position = hashlib.sha256(), hashlib.sha256(), 0
    print('Writing image and checking v0.3.32 source...', flush=True)
    with base_path.open('rb') as source, target.open('xb') as output:
        while block := source.read(8 << 20):
            source_digest.update(block)
            expected = bytearray(block)
            lo, hi = max(position, offset), min(position+len(block), offset+len(payload))
            if lo < hi:
                expected[lo-position:hi-position] = payload[lo-offset:hi-offset]
            output.write(expected)
            target_digest.update(expected)
            position += len(block)
    require(source_digest.hexdigest() == BASE_SHA, 'Wrong base image; output is not validated')
    target_hash = target_digest.hexdigest()
    print('Verifying full-image readback...', flush=True)
    require(target.stat().st_size == base.size and file_sha(target) == target_hash, 'Image readback mismatch')
    disc = Disc(target)
    require(disc.read(EXE) == payload and disc.entries == base.entries, 'Executable or directory readback mismatch')
    require(disc.read('SYSTEM.CNF') == base.read('SYSTEM.CNF'), 'Boot configuration changed')
    require(disc.read('VMAP.DAT') == base.read('VMAP.DAT'), 'Runtime map changed')
    require(verify_libraries(payload, disc) == libraries, 'Library readback mismatch')
    patches = [make_patch(base_path, target, upgrade, BASE_SHA, target_hash),
               make_patch(SOURCE, target, original_patch, SOURCE_SHA, target_hash)]
    receipt = dict(version='0.3.33', purpose='Boot isolation only; no gameplay or saving',
        base_version='0.3.32', source_sha256=BASE_SHA, target_sha256=target_hash,
        target_bytes=base.size, diagnostic_exe_sha256=sha(payload), restored_word_offsets=changed,
        main_code_matches_v0331=True, translated_tables_and_assets_preserved=True,
        library_records_verified=libraries, whole_image_readback_verified=True,
        loader_model_passed=True, patches=patches, hardware_test='pending')
    target.with_suffix('.json').write_text(json.dumps(receipt, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({k:v for k,v in receipt.items() if k != 'restored_word_offsets'}, indent=2), flush=True)


if __name__ == '__main__':
    main()
