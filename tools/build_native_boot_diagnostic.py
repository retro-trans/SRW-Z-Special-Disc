"""Build v0.3.30 native-executable boot isolation; dry run unless --write.

This is not a playable translation build. Keep v0.3.29 data and boot-file LBA,
restore the exact Japanese executable, and emit a v0.3.29 upgrade xdelta.
"""
import argparse
import hashlib
import json
import struct
import subprocess

from sp_disc import ROOT, SOURCE, EXE, Disc, require, file_sha, sha

BASE_SHA = '0b0efcdb5783f2b2f53c146324d3fd6b1aafd03cbb51fb646b8824911dd99cec'
NATIVE_EXE_SHA = '9c345c4a19e7abd791b00af707fe1f44086da6b1b21b8a4344a5872b307c5101'


def plan(base, native):
    payload = native.read(EXE)
    require(sha(payload) == NATIVE_EXE_SHA, 'Unexpected Japanese executable')
    entry = base.entries[EXE]
    require(entry['lba'] == 1836550 and entry['size'] == 4131344, 'v0.3.29 executable layout drift')
    require(EXE not in base.runtime, 'Unexpected executable runtime mapping')
    capacity = (entry['size'] + 2047) // 2048 * 2048
    require(len(payload) <= capacity, 'Native executable exceeds reserved extent')
    writes = [
        (entry['directory_record'] + 10, struct.pack('<I', len(payload)) + struct.pack('>I', len(payload))),
        (entry['lba'] * 2048, payload + bytes(capacity - len(payload))),
    ]
    return writes, payload


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    base_path = ROOT / 'work/output/SRW Z Special Disc English v0.3.29.iso'
    target = ROOT / 'work/output/SRW Z Special Disc Diagnostic v0.3.30.iso'
    patch = ROOT / 'work/output/SRWZ-SP-Diagnostic-v0.3.29-to-v0.3.30.xdelta'
    base = Disc(base_path)
    writes, native_exe = plan(base, Disc(SOURCE))
    print('v0.3.30: original executable, same v0.3.29 boot-file location and translated data.', flush=True)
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
    require(disc.read(EXE) == native_exe, 'Native executable readback mismatch')
    require(disc.entries[EXE]['lba'] == base.entries[EXE]['lba'], 'Boot file moved')
    require(all(disc.entries[n] == e for n, e in base.entries.items() if n != EXE), 'Unrelated directory change')
    require(disc.read('SYSTEM.CNF') == base.read('SYSTEM.CNF'), 'Boot configuration changed')
    require(disc.read('VMAP.DAT') == base.read('VMAP.DAT'), 'Runtime file map changed')
    xdelta = str(ROOT.parent / 'SRW Z/xdelta3.exe')
    print('Creating v0.3.29-to-v0.3.30 diagnostic patch...', flush=True)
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
    receipt = dict(version='0.3.30', purpose='Boot isolation only; not for gameplay or saving',
        base_version='0.3.29', source_sha256=BASE_SHA, target_sha256=expected_sha,
        target_bytes=base.size, native_exe_sha256=NATIVE_EXE_SHA,
        boot_lba_unchanged=base.entries[EXE]['lba'], translated_data_unchanged=True,
        allowed_changes=[dict(offset=o, bytes=len(d)) for o, d in writes],
        whole_image_readback_verified=True, roundtrip_verified=True,
        patch=patch.name, patch_bytes=patch.stat().st_size, patch_sha256=file_sha(patch),
        hardware_test='pending')
    target.with_suffix('.json').write_text(json.dumps(receipt, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(receipt, indent=2), flush=True)


if __name__ == '__main__':
    main()
