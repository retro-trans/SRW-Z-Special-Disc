# v0.3.52 — four-field complement boot diagnostic

Date: 2026-12-09. Hardware result: black screen at boot. Startup isolation only.

[Issue #1 confirms v0.3.51 reaches the title/menu](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7540664243). The checking-memory-card message alone does not reproduce the startup failure in the tester's configuration.

v0.3.52 tests the other four complete fields from failing v0.3.50 on booting v0.3.34: Sword Silhouette, Blast Silhouette, Shiranui, and the no-memory-card message. The checking-memory-card field returns to its native allocation. All earlier exclusions stay native.

| Group | File allocations (end exclusive) | Changed words | Changed bytes |
|---|---|---:|---:|
| Retained four fields | `0x3AD1A0–0x3AD1B4`, `0x3AD1C0–0x3AD1D4`, `0x3AD1D8–0x3AD1E4`, `0x3AD220–0x3AD2D0` | 55 | 216 |
| Restored checking-card field | `0x3AD1F0–0x3AD220` | 12 | 46 |

Only the four retained allocations differ from booting v0.3.34. Code, ELF metadata, heap reservation, added English pool, post-save data, archive tables, boot extent and external assets remain unchanged.

`tools/build_ui_card_complement_diagnostic.py` pins v0.3.50/v0.3.34/v0.3.51 executable hashes. It verifies all five source bindings, capacities, terminators, disjoint allocations, the exact field inventory and changed word/byte counts. The retained group and booting v0.3.51 group must be disjoint and reconstruct v0.3.50 byte-for-byte; removing the retained group must reproduce v0.3.34 exactly.

Strict decoding covers 795 Library, seven reference and ten narration records; 201 map records receive extent/header checks. Writing verifies the entire source image, output readback, boot configuration, runtime map and archive structure. Both original-disc and v0.3.51 upgrade patches are fully decoded and hashed before completion is recorded.

Boot fresh with the same loader/storage/settings and memory-card configuration. Report black screen, logo or title/menu, then stop. Do not select story, enter Library, start gameplay or save. Earlier freezes remain unresolved.

If this group fails, isolate its fields further. If it boots, investigate interactions with the checking-card message before attributing a cause. Neither outcome establishes a playable translation.

## Completed verification

Complete image readback and both patch reconstructions passed. Target: 3791781888 bytes.

- ISO SHA-256: `d6bc52f8c31424847ad8e288915a718ff7943c2373b646c01ced33d908044545`.
- Executable SHA-256: `e6435cf664ced606d98df2b1c69657fbd504e1851c63d1e603de786816e39629`.
- `SRWZ-SP-Diagnostic-v0.3.51-to-v0.3.52.xdelta`: 13345 bytes; SHA-256 `bf1e16364c14205ab994c699842ef269b62c763f13a2b51cf3bddec71d64e35c`.
- `SRWZ-SP-Diagnostic-v0.3.52-from-original.xdelta`: 45598012 bytes; SHA-256 `3bf4cd25f69114c4eef0e0dd931ae8d987a733752c367ddad0fd55e0c935d084`.

## Publication

Published [diagnostic-v0.3.52](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/tag/diagnostic-v0.3.52), verified all four uploaded asset sizes and SHA-256 digests, and shared both routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7541280388). The prerelease tag points to published baseline commit `b2bf43001456ee1c11b6f66b077cd0b9b83b239b`; local diagnostic source remains uncommitted. v0.3.20 remains the latest regular release. The subsequent hardware report confirms a black screen at boot.

## Hardware follow-up

[Tester report](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7571760474): original Japanese disc to v0.3.52 black-screens at boot. The four-field group reproduces the failure independently of the checking-card message. Test the no-card message alone in v0.3.53. The specific cause remains unconfirmed.
