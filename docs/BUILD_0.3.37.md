# v0.3.37 — complementary UI data boot diagnostic

Date: 2026-12-02. Hardware result: black screen at boot. Startup isolation only.

[Issue #1 confirms v0.3.36 reaches the title/menu](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7315036235). v0.3.34 also boots, while v0.3.35 fails at startup. v0.3.36 adds only 277 relocated UI data pointers to v0.3.34. That group alone does not reproduce the failure on the reported setup.

v0.3.37 tests the exact complementary group: the other 10,310 changed UI data words from v0.3.35, with all 277 pointer words restored to v0.3.34. This includes inline UI text, compact glyph cells, layout and related fields. Code, archive tables, post-save scripts/text, the added English pool and ELF metadata remain unchanged. Disc construction copies v0.3.36 and replaces only the existing executable extent; external assets remain unchanged.

The two groups are disjoint and compose byte-for-byte to the failing v0.3.35 executable. The builder recreates the source-bound v0.3.36 pointer partition from hash-pinned v0.3.34/v0.3.35 executables, compares it with the actual v0.3.36 executable, and verifies the complementary inventory exactly. Reversing the complementary words must reproduce v0.3.34 byte-for-byte.

## Shared text cell

All restored pointer targets retain their original text except the shared Soul name/abbreviation cell at file offset `0x3A9A40` (runtime `0x4A90C0`, pointer site `0x355660`). The compact-label patch changes its two-byte native character to private glyph `0x85CB`, followed by NUL. This is explicitly validated and deliberately retained in the complementary group; silently restoring it would no longer test the exact complement. The generic CP932 text decoder does not recognize this private glyph. This observation is not proof of a hardware fault. Rendering remains intentionally incomplete in this boot diagnostic.

## Verification and test

`python -B tools/build_ui_complement_diagnostic.py` checks the plan; `--write` creates the image and original-disc/v0.3.36 upgrade patches. Guards cover exact word counts, source bindings, unchanged protected groups, ELF metadata and archive tables. Strict decoding covers 795 Library, seven reference and ten narration records; 201 map records receive extent/header checks, not a new full-map decode audit.

Writing hashes the entire source and target, checks complete output readback, and verifies both xdelta routes reconstruct the same complete image. Artifact identities are recorded after generation.

Boot a separate output fresh with the same loader/storage/settings used for the previous comparisons. Report black screen, logo or title/menu. Stop at the title/menu; do not select story, enter Library, start gameplay or save. The previously reported story/Library freezes remain unresolved.

If v0.3.37 fails while v0.3.34 and v0.3.36 boot, the complementary group is sufficient to change startup in this configuration; subdivide it next. If it boots, investigate interaction between the two groups and reconfirm the combined v0.3.35 result before attributing a cause. Neither result establishes a playable translation.

## Completed verification

Complete image readback and both patch reconstructions passed. Target: 3791781888 bytes.

- ISO SHA-256: `8f5f53a849357b92049f1feb438907ed24e8bddba969b12c0d15f7bb5ef450c1`.
- Executable SHA-256: `e6fd104fda1ee0fc4c8de3ba27135d47097902023f2e970c9085d40051919892`.
- `SRWZ-SP-Diagnostic-v0.3.36-to-v0.3.37.xdelta`: 31299 bytes; SHA-256 `e2a32f40f8813e87b15bf66253097ecfff15620ffe6379854c8d91a39f77f057`.
- `SRWZ-SP-Diagnostic-v0.3.37-from-original.xdelta`: 45597121 bytes; SHA-256 `f7de126647d42e90dcdcc3c6cba62abd2504e77ec39ef7c9e369d8f04fa7fee0`.

## Publication

Published [diagnostic-v0.3.37](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/tag/diagnostic-v0.3.37), verified all four uploaded asset sizes and SHA-256 digests, and shared both routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7333218995). The prerelease tag points to published baseline commit `b2bf43001456ee1c11b6f66b077cd0b9b83b239b`; local diagnostic source remains uncommitted. v0.3.20 remains the latest regular release. The subsequent hardware report confirms a black screen at boot; see below.

## Hardware follow-up — 2026-12-02

[Issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7338790082) reports the original-disc-to-v0.3.37 patch black-screens on boot. The complementary group reproduces the failure without the 277 relocated UI pointers. Continue with v0.3.38 to split translated inline fields from the remaining UI data.
