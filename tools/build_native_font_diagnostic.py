"""Build v0.3.32 native-font boot isolation; dry run unless --write.

This is not a playable translation build. Keep v0.3.29 data and boot-file LBA,
retain the complete English executable except sixteen native-font words.
"""
import argparse
import hashlib
import json
import struct
import subprocess

from sp_disc import ROOT, SOURCE, EXE, Disc, require, file_sha, sha

BASE_SHA = '0b0efcdb5783f2b2f53c146324d3fd6b1aafd03cbb51fb646b8824911dd99cec'
NATIVE_EXE_SHA = '9c345c4a19e7abd791b00af707fe1f44086da6b1b21b8a4344a5872b307c5101'


FONT_VAS = (0x13a618,0x13a61c,0x13ab34,0x13ad00,0x13ad04,0x13b240,
            0x13b508,0x13b50c,0x13b580,0x13b584,0x13b5c8,0x13b608,
            0x13b60c,0x13b61c,0x13b8fc,0x13bda4)
B_BASE = 0xff680


def verify_libraries(exe, disc):
    from library_text import TABLES, fields
    from sp_disc import decode
    result = {}
    for key, (oa, sa, count) in TABLES.items():
        blob = disc.read('DATA/MTVZKN'+key+'.BIN')
        offsets = struct.unpack_from('<%dI'%(count+1),exe,oa)
        sizes = struct.unpack_from('<%dI'%count,exe,sa)
        require(offsets[0] == 0 and offsets[-1] == len(blob) and
                list(offsets) == sorted(set(offsets)), 'Library bounds '+key)
        for i,(lo,hi) in enumerate(zip(offsets,offsets[1:])):
            raw,used = decode(blob[lo:hi])
            require(len(raw) == sizes[i] and not any(blob[lo+used:hi]), 'Library record '+key+'/'+str(i))
            fields(raw)
        result[key] = count
    return result


def plan(base, native):
    original = native.read(EXE)
    require(sha(original) == NATIVE_EXE_SHA, 'Unexpected Japanese executable')
    english = base.read(EXE)
    require(sha(english) == '332cb96636aa2a16a00317ab0d26761d95ff4291b778b0a95b67dcd0abb30804', 'v0.3.29 executable drift')
    payload = bytearray(english)
    for va in FONT_VAS:
        at = va-B_BASE
        require(original[at:at+4] != english[at:at+4], 'Font preimage drift')
        payload[at:at+4] = original[at:at+4]
    changed_words = {i for i in range(0,len(payload)-3,4) if payload[i:i+4] != english[i:i+4]}
    require(changed_words == {v-B_BASE for v in FONT_VAS}, 'Unexpected executable changes')
    require(payload[0x13a5a0-B_BASE:0x13c270-B_BASE] == original[0x13a5a0-B_BASE:0x13c270-B_BASE], 'Font region not native')
    verify_libraries(payload,base)
    entry = base.entries[EXE]
    require(entry['lba'] == 1836550 and entry['size'] == len(payload), 'Boot extent drift')
    require(EXE not in base.runtime, 'Unexpected executable runtime mapping')
    return [(entry['lba']*2048, bytes(payload))], bytes(payload)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    base_path = ROOT / 'work/output/SRW Z Special Disc English v0.3.29.iso'
    target = ROOT / 'work/output/SRW Z Special Disc Diagnostic v0.3.32.iso'
    patch = ROOT / 'work/output/SRWZ-SP-Diagnostic-v0.3.29-to-v0.3.32.xdelta'
    base = Disc(base_path)
    writes, native_exe = plan(base, Disc(SOURCE))
    print('v0.3.32: complete English executable except sixteen font words restored to Japanese.', flush=True)
    if not args.write:
        print('DRY RUN: no files written')
        return
    require(not target.exists() and not patch.exists(), 'Diagnostic output already exists')
    source_hash = hashlib.sha256()
    target_hash = hashlib.sha256()
    position = 0
    print('Writing diagnostic and checking base image...', flush=True)
    with base_path.open('rb') as source, target.open('xb') as output:
        while block := source.read(8 << 20):
            source_hash.update(block)
            expected = bytearray(block)
            for offset, data in writes:
                lo = max(position, offset)
                hi = min(position + len(block), offset + len(data))
                if lo < hi:
                    expected[lo-position:hi-position] = data[lo-offset:hi-offset]
            output.write(expected)
            target_hash.update(expected)
            position += len(block)
    require(source_hash.hexdigest() == BASE_SHA, 'Wrong v0.3.29 source; output is not validated')
    print('Verifying complete diagnostic readback...', flush=True)
    expected_sha = target_hash.hexdigest()
    require(target.stat().st_size == base.size and file_sha(target) == expected_sha, 'Diagnostic image readback mismatch')
    disc = Disc(target)
    require(disc.read(EXE) == native_exe, 'Diagnostic executable readback mismatch')
    require(disc.entries[EXE]['lba'] == base.entries[EXE]['lba'], 'Boot file moved')
    require(all(disc.entries[n] == e for n, e in base.entries.items() if n != EXE), 'Unrelated directory change')
    require(disc.read('SYSTEM.CNF') == base.read('SYSTEM.CNF'), 'Boot configuration changed')
    require(disc.read('VMAP.DAT') == base.read('VMAP.DAT'), 'Runtime file map changed')
    xdelta = str(ROOT.parent / 'SRW Z/xdelta3.exe')
    print('Creating v0.3.29-to-v0.3.32 diagnostic patch...', flush=True)
    subprocess.run([xdelta, '-e', '-9', '-A', '-s', str(base_path), str(target), str(patch)], check=True)
    print('Applying patch and checking the complete reconstructed image...', flush=True)
    reconstructed_hash = hashlib.sha256()
    reconstructed_size = 0
    with subprocess.Popen([xdelta, '-d', '-c', '-s', str(base_path), str(patch)], stdout=subprocess.PIPE) as process:
        while block := process.stdout.read(8 << 20):
            reconstructed_hash.update(block)
            reconstructed_size += len(block)
        require(process.wait() == 0, 'Patch decoding failed')
    require(reconstructed_hash.hexdigest() == expected_sha and reconstructed_size == base.size, 'Patch reconstruction mismatch')
    receipt = dict(version='0.3.32', purpose='Boot isolation only; not for gameplay or saving',
        base_version='0.3.29', source_sha256=BASE_SHA, target_sha256=expected_sha,
        target_bytes=base.size, native_reference_exe_sha256=NATIVE_EXE_SHA, diagnostic_exe_sha256=sha(native_exe), native_font_word_addresses=list(FONT_VAS), library_records_verified=verify_libraries(native_exe,disc),
        boot_lba_unchanged=base.entries[EXE]['lba'], translated_data_unchanged=True,
        allowed_changes=[dict(offset=o, bytes=len(d)) for o, d in writes],
        whole_image_readback_verified=True, roundtrip_verified=True,
        patch=patch.name, patch_bytes=patch.stat().st_size, patch_sha256=file_sha(patch),
        hardware_test='pending')
    target.with_suffix('.json').write_text(json.dumps(receipt, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(receipt, indent=2), flush=True)


if __name__ == '__main__':
    main()
