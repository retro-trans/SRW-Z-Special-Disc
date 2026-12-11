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

Publish only after source audit, both patch round trips, local Automatic cases, exact draft asset verification and working community link. After publication, require the live manifest to exactly match the validated package and rerun both binary patch routes with live downloads. The already verified CHD conversion maps to the same original-image route; record that coverage separately rather than repeat unchanged container conversion. Runtime receipts remain under ignored `work/cache/publication/`; release artifacts under `work/output/release-v0.9.0/`.

The confirmed community invite from v0.3.20, https://discord.gg/nZBZfTDfCP, was verified through Discord's invite API on 2026-12-11. It identifies the Retro translation community. The outdated README invite was replaced.

## Completed package verification

Official Retro Trans tooling at commit `280b7c488ea8598f7f2665b3631787dc3d6bb925` encoded and fully reconstructed both routes. Source/target hashes, post-build input hashes, canonical metadata and checksums passed.

- `SRWZ-SP-English-v0.9.0.xdelta`: 46622612 bytes, SHA-256 `46ed1170cc069b0756b469d0d4d664b5d620a3a169aa8a4f69fcd7a24b498976`.
- `SRWZ-SP-English-v0.3.20-to-v0.9.0.xdelta`: 24007254 bytes, SHA-256 `59c33ef658ad523120967f2814f6ae09b0ddfd4d7cfa90fc7dafc76a9d26e35c`.

Both outputs match the hardware-tested SHA-256 above. Target SHA-1 alias: `bfdbd7effa95bbc56781882be121e4e20bef92a6`. The original and v0.3.20 SHA-1 aliases agree with their previously published identities.

## Automatic prepublication results

All three staged cases passed through the actual Automatic backend: original logical ISO/BIN, exact public v0.3.20 ISO, and the clean single MODE1/2048-track CHD. Each was recognized, selected the expected direct patch, applied and verified the target SHA-256/size. Historical catalog identities were preserved. Receipt: `work/cache/publication/automatic-0.9.0-staged.json`. The CHD case exercised extraction as well as patching.

## Published verification

Published [v0.9.0](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/tag/v0.9.0) as the latest non-prerelease. Annotated tag and manifest pin source commit `e8020c4fefae96cc4de8798954f09864aeb4ae6f`. All seven uploaded asset sizes/digests and streamed public downloads matched the staged bytes; release notes and tag target matched. Receipt: `work/cache/publication/public-verification-0.9.0.json`.

[Scoped catalog refresh](https://github.com/retro-trans/retro-trans-tools/actions/runs/48822311599) succeeded. The live catalog manifest exactly equals the validated package. Both published routes then passed actual Automatic recognition, selection, download, application and output verification: original ISO/BIN and public v0.3.20 ISO. Receipt: `work/cache/publication/automatic-0.9.0-public.json`. The clean CHD conversion/application had already passed the staged test and maps to the identical original-image route.

The first live attempt found a missing HTTPS dependency in the local system-Python test environment before patch application. An isolated Python 3.11 environment with the checkout's pinned dependencies resolved it; both live cases passed afterward with normal TLS verification. No game bytes, release patches or catalog routes changed for this harness repair.

The original diagnostic v0.3.54 release is preserved. Its image is byte-identical to v0.9.0, so those users need no further patch. Full playthrough/editorial limitations remain as documented in the release notes.
