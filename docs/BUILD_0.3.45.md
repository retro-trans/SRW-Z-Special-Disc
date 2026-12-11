# v0.3.45 — 65-field inline UI text boot diagnostic

Date: 2026-12-06. Hardware result: reaches title/menu. Startup isolation only.

[Issue #1 reports v0.3.44 still black-screens](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7443039139). Split its failing 130-field group at complete field boundaries.

v0.3.45 retains the first 65 changed fields sorted by original file offset, on the booting v0.3.34 control. The other 65 fields from v0.3.44 return to their complete original allocations. Previously restored fields stay original. This is an address-order partition, not a semantic grouping.

| Group | Field envelope (file offsets, end exclusive) | Changed words | Changed bytes |
|---|---|---:|---:|
| Retained first 65 | `0x3A99F8` through `0x3AD194` | 402 | 1,519 |
| Restored other 65 | `0x3AD1A0` through `0x3AF738` | 1,118 | 4,363 |

The envelopes contain gaps; only source-bound field allocations are selected. No field is cut. Other UI words and relocated pointer sites remain at v0.3.34 values. Code, ELF metadata, added English pool, post-save data, archive tables, boot extent and external assets remain unchanged.

`tools/build_ui_inline_65_diagnostic.py` hash-pins both executable inputs and verifies all 130 source hashes, capacities, terminators and non-overlapping allocations outside protected post-save spans. Combining both groups must reproduce v0.3.44 byte-for-byte; removing the selected group must reproduce v0.3.34 exactly. Guards check split boundaries and exact word/byte counts.

Strict decoding covers 795 Library, seven reference and ten narration records; 201 map records receive extent/header checks, not a new full-map decode audit. Run the script without arguments for a dry run or with `--write` to build original-disc/v0.3.44 upgrade routes. Writing hashes the full input/output, verifies readback and reconstructs the complete image from each patch.

Boot a separate output fresh on the same loader/storage/settings as previous tests. Report black screen, logo or title/menu, then stop. Do not select story, enter Library, start gameplay or save. Earlier freezes remain unresolved.

If this group fails where v0.3.34 boots, subdivide it further. If it boots, test the other 65 fields before attributing a cause; interactions remain possible. Neither outcome establishes a playable translation.

## Completed verification

Complete image readback and both patch reconstructions passed. Target: 3791781888 bytes.

- ISO SHA-256: `e77570c2b7cab417f77d0f4a9ecf318e33cbc9c6690b8458da0bb0a8994e08a4`.
- Executable SHA-256: `91854fd1a481ccdfac7ed9b5b3a1e457c6b4bed80814844731448c9a9392c488`.
- `SRWZ-SP-Diagnostic-v0.3.44-to-v0.3.45.xdelta`: 15250 bytes; SHA-256 `ced6fe2527b95d626fbb34a4e8e6ddfe302287f549b75be60736c0f7d66b9a06`.
- `SRWZ-SP-Diagnostic-v0.3.45-from-original.xdelta`: 45598208 bytes; SHA-256 `ed1e246f19b41f42c33838af52cb88f5f6aecccf45dfe346d56a9a4717efd4ac`.

## Publication

Published [diagnostic-v0.3.45](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/tag/diagnostic-v0.3.45), verified all four uploaded asset sizes and SHA-256 digests, and shared both routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7443207209). The prerelease tag points to published baseline commit `b2bf43001456ee1c11b6f66b077cd0b9b83b239b`; local diagnostic source remains uncommitted. v0.3.20 remains the latest regular release. The subsequent hardware report confirms title/menu startup only.

## Hardware follow-up

[Tester report](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7449956768): original Japanese disc to v0.3.45 reaches the title/menu. Test the other 65 fields separately in v0.3.46 to distinguish an independently failing group from an interaction. Later modes remain unverified.
