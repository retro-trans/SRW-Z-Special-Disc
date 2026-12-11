# v0.9.0 public release

Date: 2026-12-11. User-requested release number. PS2 Japanese Special Disc SLPS-25920 only; no DLC or alternate platform.

## Game identity and hardware acceptance

Promote the exact diagnostic v0.3.54 image without changing any game bytes. Target: 3,791,781,888 bytes, SHA-256 `d6f89d23a7956b56aac16464eb77b8f07bf2475c4f315b7f63c0535758544244`. [Startup repair details](BUILD_0.3.54.md).

[riohcx's final report](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7624752241) confirms real-PS2 boot, title/menu, Library, Theater, Battle Viewer, Extra Stage/story, Link Data, save/load and battle animations. Earlier reports identify OPL/internal drive. Feature-level acceptance does not imply a complete playthrough or all translation surfaces are correct.

## Release routes

- Original logical disc SHA-256 `c3bd8c1af4e411e5ab2ae2d4be877170b6ab1ea9b51fa62bc0b91a51ba1a2952` to v0.9.0.
- Exact public v0.3.20 SHA-256 `414c0228a9bf23caeeb697aacda6cf69a9bfc95d2fb88dc6ab0a2b31309053f6` to v0.9.0.
- Diagnostic v0.3.54 is already identical. Older public versions retain existing routes through v0.3.20.

`tools/prepare_release_0_9_0.py` pins both inputs and the target, uses the official Retro Trans release builder, reconstructs each patch, adds SHA-1 aliases for container recognition and validates the canonical manifest/checksums. Source commit is captured after the publication audit. Only canonical patch metadata and versioned documentation are staged for upload.

`tools/verify_release_0_9_0.py` runs the actual Automatic backend: recognize, plan, apply and verify output. Local staged assets are used before publication; public mode uses the live catalog and downloads. Required cases are clean logical image, v0.3.20 logical image and the available standalone single MODE1/2048-track CHD. Outputs are ISO; CHD output and other CHD layouts are outside this release's explicit validation coverage.

## Publication gates

Publish only after source audit, both patch round trips, local Automatic cases, exact draft asset verification and working community link. After publication, verify public assets and all three cases through the live catalog. Runtime receipts remain under ignored `work/cache/publication/`; release artifacts under `work/output/release-v0.9.0/`.

The confirmed community invite from v0.3.20, https://discord.gg/nZBZfTDfCP, was verified through Discord's invite API on 2026-12-11. It identifies the Retro translation community. The outdated README invite was replaced.
