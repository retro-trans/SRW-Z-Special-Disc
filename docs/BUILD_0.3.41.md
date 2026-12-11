# v0.3.41 — 520-field inline UI text boot diagnostic

Date: 2026-12-03. Hardware result: black screen at boot. Startup isolation only.

[Issue #1 reports v0.3.40 still fails to boot with a black screen](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7367651571). Its first 1,039 inline fields reproduce the failure. Divide that failing group again at complete field boundaries.

v0.3.41 retains the first 520 changed fields sorted by original file offset, using v0.3.34 as the booting control. The other 519 fields from v0.3.40 return to their complete original allocations. Fields already restored in v0.3.40 stay original. No field is cut; this is an address-order partition, not a semantic grouping.

| Group | Field envelope (file offsets, end exclusive) | Changed words | Changed bytes |
|---|---|---:|---:|
| Retained first 520 | `0x375CB0` through `0x3B2A88` | 4,296 | 16,392 |
| Restored other 519 | `0x3B2A90` through `0x3B7784` | 2,006 | 7,348 |

The envelopes contain gaps; only source-bound field allocations are selected. The other UI words and relocated pointer sites remain at v0.3.34 values. Code, ELF metadata, the added English pool, post-save data, archive tables, boot extent and external assets remain unchanged.

`tools/build_ui_inline_quarter_diagnostic.py` hash-pins both executable inputs. It verifies all 1,039 source hashes, aligned capacities, translated terminators and non-overlapping allocations outside protected post-save spans. Combining the two groups must reproduce v0.3.40 byte-for-byte; removing the selected group must reproduce v0.3.34 exactly. Guards check split boundaries, exact word/byte counts and archive tables.

Strict decoding covers 795 Library, seven reference and ten narration records; 201 map records receive extent/header checks, not a new full-map decode audit. Run `python -B tools/build_ui_inline_quarter_diagnostic.py` for the plan, or add `--write` to build the image and original-disc/v0.3.40 upgrade routes. Writing hashes the full input/output, reads back the output and reconstructs the full image from each patch.

Boot a separate output fresh with the same loader/storage/settings as previous tests. Report black screen, logo or title/menu, then stop. Do not select story, enter Library, start gameplay or save. Earlier freezes remain unresolved.

If the retained group fails where v0.3.34 boots, split it further. If it boots, test the other 519 fields before attributing a cause; interactions remain possible. Neither result establishes a playable translation.

## Completed verification

Complete image readback and both patch reconstructions passed. Target: 3791781888 bytes.

- ISO SHA-256: `599317debffe03a9354f9af765d58c7eae334b710c77073df09b6cd24ce2275c`.
- Executable SHA-256: `f06124c451e06c87591fa4e358b4efea9da8c02ea177513af1a5ee1abe8be093`.
- `SRWZ-SP-Diagnostic-v0.3.40-to-v0.3.41.xdelta`: 16235 bytes; SHA-256 `aaf48f3bd1c64d08449b05d42a8c94857349607c2be6adc539bd9479d82f4aff`.
- `SRWZ-SP-Diagnostic-v0.3.41-from-original.xdelta`: 45597896 bytes; SHA-256 `406286c2ab8f863f32e47c4b7ed47b25269df47a55601a998e90df9f20942ad9`.

## Publication

Published [diagnostic-v0.3.41](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/tag/diagnostic-v0.3.41), verified all four uploaded asset sizes and SHA-256 digests, and shared both routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7368149968). The prerelease tag points to published baseline commit `b2bf43001456ee1c11b6f66b077cd0b9b83b239b`; local diagnostic source remains uncommitted. v0.3.20 remains the latest regular release. The subsequent hardware report confirms a black screen at boot; see below.

## Hardware follow-up — 2026-12-04

[Issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7399107557) reports the original-disc-to-v0.3.41 patch still black-screens. Its 520 fields reproduce the failure. v0.3.42 tests the first 260 complete fields from that group.
