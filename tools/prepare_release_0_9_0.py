"""Package v0.9.0 using a separate Retro Trans checkout. Dry run unless --write.

This helper builds local release assets only. It never pushes or changes visibility.
"""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
VERSION = "0.9.0"
EXPECTED_SOURCE = "c3bd8c1af4e411e5ab2ae2d4be877170b6ab1ea9b51fa62bc0b91a51ba1a2952"
EXPECTED_TARGET = "d6f89d23a7956b56aac16464eb77b8f07bf2475c4f315b7f63c0535758544244"
UPGRADES = {"0.3.20": "414c0228a9bf23caeeb697aacda6cf69a9bfc95d2fb88dc6ab0a2b31309053f6"}

def digest(path, algo):
    h = hashlib.new(algo)
    with path.open("rb") as f:
        for block in iter(lambda: f.read(8 * 1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--retro-trans", type=Path, required=True)
    parser.add_argument("--source", type=Path, default=ROOT / "work/source/special-disc.bin")
    parser.add_argument("--target", type=Path, default=ROOT / "work/output/SRW Z Special Disc Hardware Test v0.3.54.iso")
    parser.add_argument("--out", type=Path, default=ROOT / f"work/output/release-v{VERSION}")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    for path in (args.source, args.target, args.retro_trans / "retro_trans/release.py"):
        if not path.is_file():
            raise ValueError(f"Missing required local file: {path}")
    if args.out.exists():
        raise ValueError("Use a new release directory; never overwrite an existing package.")
    print(f"{'Building' if args.write else 'Dry run:'} v{VERSION}, clean Japanese Special Disc -> English ISO", flush=True)
    print("Assets: xdelta, manifest, validation, checksums, README and changelog", flush=True)
    if not args.write:
        return
    git = ["git", "-c", f"safe.directory={ROOT.as_posix()}"]
    if subprocess.check_output(git + ["status", "--porcelain"], cwd=ROOT).strip():
        raise ValueError("Commit the publication source before packaging.")
    commit = subprocess.check_output(git + ["rev-parse", "HEAD"], cwd=ROOT).decode().strip()
    sys.path.insert(0, str(args.retro_trans.resolve()))
    from retro_trans.release import build_release, validate_directory
    from retro_trans.catalog import atomic_json
    sources = [("original", args.source, EXPECTED_SOURCE)] + [
        (version, ROOT / "work/cache/hardware-compatibility/public-0.3.20.iso", expected)
        for version, expected in UPGRADES.items()]
    for path, expected in [(p, h) for _, p, h in sources] + [(args.target, EXPECTED_TARGET)]:
        if digest(path, "sha256") != expected:
            raise ValueError("Input does not match the verified release source/target identity")
    private = ROOT / "work/cache/publication"
    private.mkdir(parents=True, exist_ok=True)
    config = {"game_id": "srw-z-special-disc", "game_name": "Super Robot Taisen Z Special Disc",
              "platform": "PS2", "version": VERSION, "source_commit": commit,
              "package_ids": [{"platform": "PS2", "kind": "project", "id": "srw-z-special-disc"}], "patches": []}
    for version, source, _ in sources:
        prefix = "" if version == "original" else f"v{version}-to-"
        config["patches"].append(dict(patch=f"SRWZ-SP-English-{prefix}v{VERSION}.xdelta",
            edition="Japan (SLPS-25920)", language="en", source_version=version,
            source_format="iso", target_format="iso", source=str(source.resolve()), target=str(args.target.resolve())))
    config_path = private / "release-0.9.0-local.json"
    config_path.write_text(json.dumps(config, indent=2), encoding="utf-8")
    manifest = build_release(config_path, args.out, cache=private / "runtime")
    target_sha1 = digest(args.target, "sha1")
    for entry, (_, source, _) in zip(manifest["patches"], sources):
        entry["source_sha1"] = digest(source, "sha1")
        entry["target_sha1"] = target_sha1
    atomic_json(args.out / "BUILD-MANIFEST.json", manifest)
    validation = json.loads((args.out / "VALIDATION.json").read_text(encoding="utf-8"))
    validation["manifest_sha256"] = digest(args.out / "BUILD-MANIFEST.json", "sha256")
    atomic_json(args.out / "VALIDATION.json", validation)
    for original, name in (("README.md", f"README-v{VERSION}.txt"), ("CHANGELOG.md", f"CHANGELOG-v{VERSION}.txt")):
        (args.out / name).write_bytes((ROOT / original).read_bytes())
    # Catalog ingestion fetches only these core files before validation.
    core_names = {"BUILD-MANIFEST.json", "VALIDATION.json"} | {p["patch"] for p in manifest["patches"]}
    sums = [f"{digest(args.out / name, 'sha256')}  {name}" for name in sorted(core_names)]
    (args.out / "SHA256SUMS.txt").write_text("\n".join(sums) + "\n", encoding="utf-8")
    validate_directory(args.out)
    print("Official build, exact reconstruction and final package validation passed.", flush=True)
    print(json.dumps(manifest, indent=2), flush=True)

if __name__ == "__main__":
    main()
