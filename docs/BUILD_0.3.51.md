# v0.3.51 — checking-memory-card message boot diagnostic

Date: 2026-12-09. Hardware result: reaches title/menu. Startup isolation only.

[Issue #1 reports v0.3.50 still black-screens](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7524761038). Its five changed fields are three equipment names, the checking-memory-card message, and the no-card message.

v0.3.51 tests only the checking-memory-card field, selected because it is a startup status message. The other four fields return to their complete native allocations. All earlier exclusions stay native. This selection is a hypothesis, not a confirmed cause.

| Group | File offsets (end exclusive) | Changed words | Changed bytes |
|---|---|---:|---:|
| Retained checking-card field | `0x3AD1F0` through `0x3AD220` | 12 | 46 |
| Restored four fields | Three equipment-name allocations and `0x3AD220` through `0x3AD2D0` | 55 | 216 |

The retained allocation is 48 bytes, including its terminator and padding. Its translated text is `Checking the memory card (PS2).` Only this allocation differs from booting v0.3.34. Code, ELF metadata, heap reservation, added English pool, post-save data, archive tables, boot extent and external assets remain unchanged.

`tools/build_ui_card_check_diagnostic.py` pins the v0.3.50/v0.3.34 executable hashes. It checks all five source hashes, capacities, terminators, non-overlapping allocations, the exact field inventory and changed word/byte counts. Combining selected and excluded fields must reproduce v0.3.50 byte-for-byte; removing the selected field must reproduce v0.3.34 exactly.

Strict decoding covers 795 Library, seven reference and ten narration records; 201 map records receive extent/header checks. Writing verifies the entire source image, output readback, boot configuration, runtime map and archive structure. Both original-disc and v0.3.50 upgrade patches are fully decoded and hashed before completion is recorded.

Boot fresh on the same loader/storage/settings and memory-card configuration. Report black screen, logo or title/menu, then stop. Do not select story, enter Library, start gameplay or save. Earlier freezes remain unresolved.

If this field alone fails, inspect its startup rendering path and test a minimal correction before restoring broader translation groups. If it boots, test the other four fields and possible interactions. Neither result establishes a playable translation.

## Completed verification

Complete image readback and both patch reconstructions passed. Target: 3791781888 bytes.

- ISO SHA-256: `bc6c2f4c96de3ebea069d35ea572ec015fa356721c3a6bd994ec5d60efe4ac79`.
- Executable SHA-256: `ad1ced6cf5b7e857be89b52b2417c77f7f88e2ee35395ecb25fac39ebb7274b8`.
- `SRWZ-SP-Diagnostic-v0.3.50-to-v0.3.51.xdelta`: 13254 bytes; SHA-256 `36d3d23b82d04fce0256c8f5c68320004bb5b93a7a783b55d2793fb6c659666c`.
- `SRWZ-SP-Diagnostic-v0.3.51-from-original.xdelta`: 45597970 bytes; SHA-256 `3927f98b8f24ec73828aef8b09318e90b311fcd2789610eb2820e8bce9007a34`.

## Publication

Published [diagnostic-v0.3.51](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/tag/diagnostic-v0.3.51), verified all four uploaded asset sizes and SHA-256 digests, and shared both routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7525065029). The prerelease tag points to published baseline commit `b2bf43001456ee1c11b6f66b077cd0b9b83b239b`; local diagnostic source remains uncommitted. v0.3.20 remains the latest regular release. The subsequent hardware report confirms title/menu startup only.

## Hardware follow-up

[Tester report](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7540664243): original Japanese disc to v0.3.51 reaches the title/menu. The checking-card field alone does not reproduce the failure in this setup. Test the other four fields separately in v0.3.52; later modes remain unverified.
