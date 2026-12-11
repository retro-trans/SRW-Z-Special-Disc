"""Exercise actual Retro Trans Automatic routes for v0.9.0, staged or live."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
TARGET = "d6f89d23a7956b56aac16464eb77b8f07bf2475c4f315b7f63c0535758544244"
REPO = "retro-trans/SRW-Z-Special-Disc"

def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda: f.read(8 << 20), b''): h.update(b)
    return h.hexdigest()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--retro-trans', type=Path, required=True)
    parser.add_argument('--public', action='store_true')
    args = parser.parse_args()
    sys.path.insert(0, str(args.retro_trans.resolve()))
    from retro_trans.catalog import Catalog, recognize, apply_plan, assert_immutable, CATALOG_URL
    from retro_trans.core import GitHubClient
    from retro_trans.release import validate_directory
    folder = ROOT / 'work/output/release-v0.9.0'
    manifest = validate_directory(folder)
    with urllib.request.urlopen(CATALOG_URL, timeout=60) as response:
        data = json.load(response)
    if not args.public:
        base = Catalog(data)
        assert not any(r['repo'] == REPO and r['tag'] == 'v0.9.0' for r in data['releases'])
        data['releases'].append(dict(repo=REPO, tag='v0.9.0', manifest=manifest,
            assets={p['patch']: f"https://github.com/{REPO}/releases/download/v0.9.0/"+p['patch'] for p in manifest['patches']}))
        catalog = Catalog(data)
        assert_immutable(base, catalog)
    else:
        live = next((r for r in data['releases'] if r['repo'] == REPO and r['tag'] == 'v0.9.0'), None)
        assert live and live['manifest'] == manifest, 'Live catalog differs from validated package'
        catalog = Catalog(data)
    class StagedClient(GitHubClient):
        def download(self, asset, cache, cancel=None, progress=None):
            local = folder / asset.name
            if local.is_file():
                assert local.stat().st_size == asset.size and digest(local) == asset.sha256
                return local
            return super().download(asset, cache, cancel, progress)
    mode = 'public' if args.public else 'staged'
    cases = [('original-iso', ROOT/'work/source/special-disc.bin', 'original'),
             ('upgrade-iso', ROOT/'work/cache/hardware-compatibility/public-0.3.20.iso', '0.3.20'),
             ('original-chd', ROOT/'Super Robot Taisen Z - Special Disc (Japan).chd', 'original')]
    if args.public:
        staged = json.loads((ROOT/'work/cache/publication/automatic-0.9.0-staged.json').read_text(encoding='utf-8'))
        assert any(c['case'] == 'original-chd' and c['applied'] and c['target_sha256'] == TARGET for c in staged['cases'])
        # Container conversion was exercised before publication. Both binary routes
        # are rerun with live downloads; exact manifest equality preserves its mapping.
        cases = cases[:2]
    results = []
    receipt = ROOT/f'work/cache/publication/automatic-0.9.0-{mode}.json'
    cache = ROOT/f'work/cache/publication/automatic-0.9.0-{mode}'
    for name, source, version in cases:
        print(f'{mode}: recognizing {name}', flush=True)
        nodes = [n for n in recognize(source, catalog) if n.id[0] == 'srw-z-special-disc' and n.version == version]
        assert len(nodes) == 1, nodes
        plan = catalog.plan(nodes[0])
        assert plan.target.version == '0.9.0' and len(plan.edges) == 1
        assert plan.target.hashes['sha256'] == TARGET
        expected = next(p for p in manifest['patches'] if p['source_version'] == version)
        assert plan.edges[0].asset.name == expected['patch']
        output = ROOT/f'work/output/automatic-0.9.0-{mode}-{name}.iso'
        assert not output.exists(), 'Never overwrite prior verification outputs'
        print(f'{mode}: applying {name}', flush=True)
        apply_plan(source, output, plan, catalog, client=GitHubClient() if args.public else StagedClient(), cache=cache)
        # apply_plan returns only after hashing and matching the target identity.
        assert output.stat().st_size == 3791781888
        results.append(dict(case=name, source_version=version, recognized=True, selected_patch=expected['patch'],
            applied=True, target_sha256=TARGET, target_bytes=output.stat().st_size))
        receipt.write_text(json.dumps(dict(mode=mode, cases=results), indent=2)+'\n', encoding='utf-8')
        # This exact generated verification output is disposable; inputs are read-only.
        assert output.parent.resolve() == (ROOT/'work/output').resolve()
        output.unlink()
        print(f'{mode}: verified {name}', flush=True)
    print(f'{mode}: all {len(cases)} Automatic cases passed', flush=True)

if __name__ == '__main__': main()
