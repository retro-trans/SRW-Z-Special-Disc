# v0.3.44 — complementary 130-field UI boot diagnostic

Date: 2026-12-05. Hardware result: black screen at boot. Startup isolation only.

[Issue #1 confirms v0.3.43 reaches the title/menu](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7431975000). Its first 130 fields alone did not reproduce v0.3.42's startup failure in the tester's configuration. This does not establish gameplay compatibility or exclude interactions.

v0.3.44 tests the other 130 complete fields from failing v0.3.42 on the booting v0.3.34 control. The first 130 fields return to native values. All earlier exclusions remain native.

| Group | Field envelope (file offsets, end exclusive) | Changed words | Changed bytes |
|---|---|---:|---:|
| Retained last 130 | `0x3A99F8` through `0x3AF738` | 1,520 | 5,882 |
| Restored first 130 | `0x375CB0` through `0x3A99F4` | 1,072 | 4,125 |

These envelopes contain gaps. Only whole source-bound allocations are selected. Code, ELF metadata, heap reservation, added English pool, post-save data, archive tables, boot extent and external assets remain unchanged.

`tools/build_ui_inline_other130_diagnostic.py` pins v0.3.42/v0.3.34/v0.3.43 executable hashes. It checks all 260 source hashes, capacities, terminators, disjoint allocations, split boundaries and exact changed word/byte counts. The selected group and booting v0.3.43 group must be disjoint and reconstruct v0.3.42 byte-for-byte; removing the selected group must reproduce v0.3.34 exactly.

Strict decoding covers 795 Library, seven reference and ten narration records; 201 map records receive extent/header checks. The writer verifies the entire source image, output readback, boot configuration, runtime map and archive structure. Both original-disc and v0.3.43 upgrade patches are fully decoded and hashed before completion is recorded.

Boot fresh on the same loader/storage/settings and report black screen, logo or title/menu. Stop at the menu; do not select story, enter Library, start gameplay or save. Earlier freezes remain unresolved.

If v0.3.44 fails, subdivide this complementary group. If it boots, investigate interactions between the two groups rather than attributing the failure to one field. No playable fix is claimed.

## Completed verification

Complete image readback and both patch reconstructions passed. Target: 3791781888 bytes.

- ISO SHA-256: `3dc674c2b0ed1b2ab60f7b8fd8ddc903f5b21e4d8397792050b045db992c55d4`.
- Executable SHA-256: `2596b20adb646dd3c8cd30282ba571f06b9789dd518b838900f941e55538b9a0`.
- `SRWZ-SP-Diagnostic-v0.3.43-to-v0.3.44.xdelta`: 18095 bytes; SHA-256 `1791786737c1e222d4530824b555ee35b5885db52ddfa47c13febe0308be609a`.
- `SRWZ-SP-Diagnostic-v0.3.44-from-original.xdelta`: 45598381 bytes; SHA-256 `886789af30ae80d45299cae295965b58182f48ed7edbc210ef8b5932871619eb`.

## Publication

Published [diagnostic-v0.3.44](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/tag/diagnostic-v0.3.44), verified all four uploaded asset sizes and SHA-256 digests, and shared both routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7433953314). The prerelease tag points to published baseline commit `b2bf43001456ee1c11b6f66b077cd0b9b83b239b`; local diagnostic source remains uncommitted. v0.3.20 remains the latest regular release. The subsequent hardware report confirms a black screen at boot.

## Hardware follow-up

[Tester report](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7443039139): original Japanese disc to v0.3.44 black-screens at boot. Its complementary 130-field group reproduces the startup failure independently of the first group. Continue by testing 65 of these fields in v0.3.45; interactions within the remaining group are still possible.
