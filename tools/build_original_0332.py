"""Build and verify the original Japanese disc -> diagnostic v0.3.32 patch."""
import hashlib
import json
import subprocess

from sp_disc import ROOT, file_sha, require


def main():
    old_sha = 'c3bd8c1af4e411e5ab2ae2d4be877170b6ab1ea9b51fa62bc0b91a51ba1a2952'
    new_sha = '3c11d2aa5a46452f99e6189f2d522b04f42d73c9251c5244ed381bff6d960e00'
    old = ROOT / 'work/source/special-disc.bin'
    target = ROOT / 'work/output/SRW Z Special Disc Diagnostic v0.3.32.iso'
    patch = ROOT / 'work/output/SRWZ-SP-Diagnostic-v0.3.32-from-original.xdelta'
    xdelta = str(ROOT.parent / 'SRW Z/xdelta3.exe')
    require(not patch.exists(), 'Upgrade patch already exists')
    print('Checking diagnostic source and target hashes...', flush=True)
    require(file_sha(old) == old_sha, 'Original Japanese source hash mismatch')
    require(file_sha(target) == new_sha, 'v0.3.32 target hash mismatch')
    print('Creating upgrade patch...', flush=True)
    subprocess.run([xdelta, '-e', '-9', '-A', '-s', str(old), str(target), str(patch)], check=True)
    print('Reconstructing and checking every output byte...', flush=True)
    h = hashlib.sha256()
    size = 0
    with subprocess.Popen([xdelta, '-d', '-c', '-s', str(old), str(patch)], stdout=subprocess.PIPE) as process:
        while block := process.stdout.read(8 << 20):
            h.update(block)
            size += len(block)
        require(process.wait() == 0, 'Upgrade decode failed')
    require(h.hexdigest() == new_sha and size == target.stat().st_size, 'Upgrade reconstruction mismatch')
    receipt = dict(source_version='original Japanese SLPS-25920', target_version='0.3.32', source_sha256=old_sha,
        target_sha256=new_sha, target_bytes=size, patch=patch.name,
        patch_bytes=patch.stat().st_size, patch_sha256=file_sha(patch), roundtrip_verified=True)
    patch.with_suffix('.json').write_text(json.dumps(receipt, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(receipt, indent=2), flush=True)


if __name__ == '__main__':
    main()
