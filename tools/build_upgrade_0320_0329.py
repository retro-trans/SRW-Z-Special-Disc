"""Build and verify only the public v0.3.20 -> v0.3.29 upgrade patch."""
import hashlib
import json
import subprocess

from sp_disc import ROOT, SOURCE, file_sha, require


def main():
    old_sha = '414c0228a9bf23caeeb697aacda6cf69a9bfc95d2fb88dc6ab0a2b31309053f6'
    new_sha = '0b0efcdb5783f2b2f53c146324d3fd6b1aafd03cbb51fb646b8824911dd99cec'
    cache = ROOT / 'work/cache/hardware-compatibility'
    cache.mkdir(parents=True, exist_ok=True)
    old = cache / 'public-0.3.20.iso'
    target = ROOT / 'work/output/SRW Z Special Disc English v0.3.29.iso'
    patch = ROOT / 'work/output/SRWZ-SP-English-v0.3.20-to-v0.3.29.xdelta'
    xdelta = str(ROOT.parent / 'SRW Z/xdelta3.exe')
    require(not patch.exists(), 'Upgrade patch already exists')
    if not old.exists():
        print('Reconstructing the exact public v0.3.20 image...', flush=True)
        subprocess.run([xdelta, '-d', '-s', str(SOURCE),
            str(ROOT / 'work/output/SRW Z Special Disc English v0.3.20.xdelta'), str(old)], check=True)
    print('Checking public source and target hashes...', flush=True)
    require(file_sha(old) == old_sha, 'Public v0.3.20 hash mismatch')
    require(file_sha(target) == new_sha, 'v0.3.29 target hash mismatch')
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
    receipt = dict(source_version='0.3.20', target_version='0.3.29', source_sha256=old_sha,
        target_sha256=new_sha, target_bytes=size, patch=patch.name,
        patch_bytes=patch.stat().st_size, patch_sha256=file_sha(patch), roundtrip_verified=True)
    patch.with_suffix('.json').write_text(json.dumps(receipt, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(receipt, indent=2), flush=True)


if __name__ == '__main__':
    main()
