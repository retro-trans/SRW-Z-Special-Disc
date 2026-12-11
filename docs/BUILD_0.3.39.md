# v0.3.39 — inline UI text boot diagnostic

Date: 2026-12-02. Hardware result: black screen at boot. Startup isolation only.

[Issue #1 confirms v0.3.38 reaches the title/menu](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7343841945). Its 169-word group alone does not reproduce v0.3.37's startup failure. Test the complementary inline-text group next; interactions remain possible.

v0.3.39 adds only the 2,078 translated inline fields to the booting v0.3.34 executable: 10,141 changed words / 37,659 changed bytes. The other 169 UI words retain v0.3.34 values, including the shared Soul private-glyph cell. The 277 relocated UI data pointers also remain at v0.3.34 values. Code, ELF metadata, the added English pool, post-save scripts/text, archive tables, boot extent, directory entries and external assets remain unchanged.

`tools/build_ui_inline_diagnostic.py` reuses the source-bound partition checks from the v0.3.38 builder, including all 2,078 source hashes, capacities, terminators and non-overlap checks. It requires the reproduced non-inline executable to match the actual hash-pinned v0.3.38 executable. The v0.3.37/v0.3.34 inputs are independently hash-pinned by that partition checker.

The two groups must be disjoint and compose byte-for-byte to failing v0.3.37. Removing the retained inline group must reproduce v0.3.34 exactly. Strict decoding covers 795 Library, seven reference and ten narration records; 201 map records receive extent/header checks, not a new full-map decode audit.

Run `python -B tools/build_ui_inline_diagnostic.py` for plan checks, or add `--write` to generate the image and original-disc/v0.3.38 upgrade patches. Writing hashes the complete input and output, checks output readback and reconstructs the full output independently from each patch.

Boot a separate output fresh with the same loader/storage/settings as the earlier tests. Report black screen, logo or title/menu, then stop. Do not select story, enter Library, start gameplay or save. Earlier freezes remain unresolved.

If this build fails where v0.3.34 boots, subdivide the inline fields at complete field boundaries. If it boots, investigate interactions and reconfirm the combined v0.3.37 result before attributing a cause. Neither result alone establishes a playable translation.

## Completed verification

Complete image readback and both patch reconstructions passed. Target: 3791781888 bytes.

- ISO SHA-256: `1e3dbe77b3670b5b30cca6ecddac8afadcc83073a163554a8bff3a3ed9748e6d`.
- Executable SHA-256: `c6a374ee0902b5daafae8a888ff1f3cd78d5726da0800d202a555456420b7ab9`.
- `SRWZ-SP-Diagnostic-v0.3.38-to-v0.3.39.xdelta`: 30779 bytes; SHA-256 `bbf32dd014fc581ac29563987fc6b7957732cf83c763c54653430cff8d6e0f08`.
- `SRWZ-SP-Diagnostic-v0.3.39-from-original.xdelta`: 45597149 bytes; SHA-256 `67eef598e1a3f48592f1e052fe588ab0c229abbe986b6789dc1fd57e68ba82dc`.

## Publication

Published [diagnostic-v0.3.39](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/tag/diagnostic-v0.3.39), verified all four uploaded asset sizes and SHA-256 digests, and shared both routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7344114832). The prerelease tag points to published baseline commit `b2bf43001456ee1c11b6f66b077cd0b9b83b239b`; local diagnostic source remains uncommitted. v0.3.20 remains the latest regular release. The subsequent hardware report confirms a black screen at boot; see below.

## Hardware follow-up — 2026-12-02

[Issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7349750527) reports the original-disc-to-v0.3.39 patch black-screens and fails to boot. The 2,078 inline fields alone reproduce the startup failure. Test half of these complete fields in v0.3.40.
