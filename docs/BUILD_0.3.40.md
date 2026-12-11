# v0.3.40 — first-half inline UI text boot diagnostic

Date: 2026-12-02. Hardware result: black screen at boot. Startup isolation only.

[Issue #1 reports v0.3.39 black-screens and fails to boot](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7349750527). The 2,078 translated inline fields alone reproduce the failure in the reported configuration. Split this group at complete field boundaries.

v0.3.40 retains the first 1,039 changed fields sorted by original file offset, using v0.3.34 as the booting control. The other 1,039 fields are restored to their complete original allocations. No field is cut. This is an address-order partition, not a semantic grouping.

| Group | Field envelope (file offsets, end exclusive) | Changed words | Changed bytes |
|---|---|---:|---:|
| Retained first half | `0x375CB0` through `0x3B7784` | 6,302 | 23,740 |
| Restored second half | `0x3B7788` through `0x3C5078` | 3,839 | 13,919 |

The envelopes contain gaps; only source-bound field allocations are selected. The 169 other UI words and 277 relocated UI pointer sites remain at v0.3.34 values. Code, ELF metadata, the added English pool, post-save data, archive tables, boot extent and external assets remain unchanged.

`tools/build_ui_inline_half_diagnostic.py` hash-pins both executable inputs. It verifies all 2,078 source hashes, aligned capacities, translated terminators and non-overlapping allocations outside the protected post-save spans. Restoring both halves must reproduce v0.3.39 byte-for-byte; removing the selected half must reproduce v0.3.34 exactly. Guards also check the split boundary, word/byte counts and archive tables.

Strict decoding covers 795 Library, seven reference and ten narration records; 201 map records receive extent/header checks, not a new full-map decode audit. Run `python -B tools/build_ui_inline_half_diagnostic.py` for the plan, or add `--write` to build the image and original-disc/v0.3.39 upgrade routes. Writing hashes the full input/output, reads back the output and reconstructs the full image from each patch.

Boot a separate output fresh with the same loader/storage/settings as previous tests. Report black screen, logo or title/menu, then stop. Do not select story, enter Library, start gameplay or save. Earlier freezes remain unresolved.

If this half fails where v0.3.34 boots, split the retained fields further. If it boots, test the second half rather than assuming it is faulty: interactions between fields remain possible. Neither result establishes a playable translation.

## Completed verification

Complete image readback and both patch reconstructions passed. Target: 3791781888 bytes.

- ISO SHA-256: `a88d5906560b1f0b39b4b70dc6151fac501d19935700a491b702b850bacfc65e`.
- Executable SHA-256: `c7f13dd34f6510c205b404d97442e47c6ffe5f04bb4a0040e844c1f2ecba0653`.
- `SRWZ-SP-Diagnostic-v0.3.39-to-v0.3.40.xdelta`: 20905 bytes; SHA-256 `1809df4632c4c325b7053a5b0bac3dc1e034018d939040d85e42d6db848d0f29`.
- `SRWZ-SP-Diagnostic-v0.3.40-from-original.xdelta`: 45597694 bytes; SHA-256 `6b0f7bb37a5f6f814ac15c173a1520e71b11c2d6d39da3d6d68ceadec5c41f75`.

## Publication

Published [diagnostic-v0.3.40](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/tag/diagnostic-v0.3.40), verified all four uploaded asset sizes and SHA-256 digests, and shared both routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7350466665). The prerelease tag points to published baseline commit `b2bf43001456ee1c11b6f66b077cd0b9b83b239b`; local diagnostic source remains uncommitted. v0.3.20 remains the latest regular release. The subsequent hardware report confirms a black screen at boot; see below.

## Hardware follow-up — 2026-12-03

[Issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7367651571) reports the original-disc-to-v0.3.40 patch still fails to boot with a black screen. Its 1,039 fields reproduce the failure. v0.3.41 tests the first 520 complete fields from that group.
