# v0.3.46 — complementary 65-field UI boot diagnostic

Date: 2026-12-06. Hardware result: black screen at boot. Startup isolation only.

[Issue #1 confirms v0.3.45 reaches the title/menu](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7449956768). Its first 65 fields alone did not reproduce v0.3.44's startup failure in the tester's configuration. This does not establish gameplay compatibility or exclude interactions.

v0.3.46 tests the other 65 complete fields from failing v0.3.44 on the booting v0.3.34 control. The first 65 fields return to native values. All earlier exclusions remain native.

| Group | Field envelope (file offsets, end exclusive) | Changed words | Changed bytes |
|---|---|---:|---:|
| Retained last 65 | `0x3AD1A0` through `0x3AF738` | 1,118 | 4,363 |
| Restored first 65 | `0x3A99F8` through `0x3AD194` | 402 | 1,519 |

These envelopes contain gaps. Only whole source-bound allocations are selected. Code, ELF metadata, heap reservation, added English pool, post-save data, archive tables, boot extent and external assets remain unchanged.

`tools/build_ui_inline_other65_diagnostic.py` pins v0.3.44/v0.3.34/v0.3.45 executable hashes. It checks all 130 source hashes, capacities, terminators, disjoint allocations, split boundaries and exact changed word/byte counts. The selected group and booting v0.3.45 group must be disjoint and reconstruct v0.3.44 byte-for-byte; removing the selected group must reproduce v0.3.34 exactly.

Strict decoding covers 795 Library, seven reference and ten narration records; 201 map records receive extent/header checks. The writer verifies the entire source image, output readback, boot configuration, runtime map and archive structure. Both original-disc and v0.3.45 upgrade patches are fully decoded and hashed before completion is recorded.

Boot fresh on the same loader/storage/settings and report black screen, logo or title/menu. Stop at the menu; do not select story, enter Library, start gameplay or save. Earlier freezes remain unresolved.

If v0.3.46 fails, subdivide this complementary group. If it boots, investigate interactions between the two groups rather than attributing the failure to one field. No playable fix is claimed.

## Completed verification

Complete image readback and both patch reconstructions passed. Target: 3791781888 bytes.

- ISO SHA-256: `2fbcbb4d569e8fb20713fbcd2297fb7d831302dfdbdb5fab2362c24dd4b102a6`.
- Executable SHA-256: `05dcd31281f9509b4ee18c746b09b6813da5694b3516bbaced3cf3ab02024e7a`.
- `SRWZ-SP-Diagnostic-v0.3.45-to-v0.3.46.xdelta`: 15916 bytes; SHA-256 `dee432924fc58ec93e14b2f80c3146603f248d47eab5a8a00f8c39e51e67acc1`.
- `SRWZ-SP-Diagnostic-v0.3.46-from-original.xdelta`: 45598169 bytes; SHA-256 `1b8d86b07d51cb288a7fb2b9513cfd324b475c34c0786b175764888348b5fad5`.

## Publication

Published [diagnostic-v0.3.46](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/tag/diagnostic-v0.3.46), verified all four uploaded asset sizes and SHA-256 digests, and shared both routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7450109600). The prerelease tag points to published baseline commit `b2bf43001456ee1c11b6f66b077cd0b9b83b239b`; local diagnostic source remains uncommitted. v0.3.20 remains the latest regular release. The subsequent hardware report confirms a black screen at boot.

## Hardware follow-up

[Tester report](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7456629536): original Japanese disc to v0.3.46 black-screens at boot. Its complementary 65-field group reproduces the startup failure independently of the group tested in v0.3.45. Continue with the first 33 fields in v0.3.47; interactions within the remaining group are still possible.
