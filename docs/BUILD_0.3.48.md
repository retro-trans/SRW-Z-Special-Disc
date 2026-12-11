# v0.3.48 — 17-field inline UI text boot diagnostic

Date: 2026-12-07. Hardware result: black screen at boot. Startup isolation only.

[Issue #1 reports v0.3.47 still black-screens](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7469928691). Split its failing 33-field group at complete field boundaries.

v0.3.48 retains the first 17 changed fields sorted by original file offset, on the booting v0.3.34 control. The other 16 fields from v0.3.47 return to their complete original allocations. Previously restored fields stay original. This is an address-order partition, not a semantic grouping.

| Group | Field envelope (file offsets, end exclusive) | Changed words | Changed bytes |
|---|---|---:|---:|
| Retained first 17 | `0x3AD1A0` through `0x3AD5D0` | 235 | 916 |
| Restored other 16 | `0x3AD5D0` through `0x3ADEDC` | 268 | 1,050 |

The envelopes contain gaps; only source-bound field allocations are selected. No field is cut. Other UI words and relocated pointer sites remain at v0.3.34 values. Code, ELF metadata, added English pool, post-save data, archive tables, boot extent and external assets remain unchanged.

`tools/build_ui_inline_17_diagnostic.py` hash-pins both executable inputs and verifies all 33 source hashes, capacities, terminators and non-overlapping allocations outside protected post-save spans. Combining both groups must reproduce v0.3.47 byte-for-byte; removing the selected group must reproduce v0.3.34 exactly. Guards check split boundaries and exact word/byte counts.

Strict decoding covers 795 Library, seven reference and ten narration records; 201 map records receive extent/header checks, not a new full-map decode audit. Run the script without arguments for a dry run or with `--write` to build original-disc/v0.3.47 upgrade routes. Writing hashes the full input/output, verifies readback and reconstructs the complete image from each patch.

Boot a separate output fresh on the same loader/storage/settings as previous tests. Report black screen, logo or title/menu, then stop. Do not select story, enter Library, start gameplay or save. Earlier freezes remain unresolved.

If this group fails where v0.3.34 boots, subdivide it further. If it boots, test the other 16 fields before attributing a cause; interactions remain possible. Neither outcome establishes a playable translation.

## Completed verification

Complete image readback and both patch reconstructions passed. Target: 3791781888 bytes.

- ISO SHA-256: `c9d59f9a8e22871372ee4baf2776f37dd1b37f1b71c1ca29b3746976f2712ec3`.
- Executable SHA-256: `f0514831b7aecec99803bf08a93b07ed9417b490b3b5271095047d6606b062e2`.
- `SRWZ-SP-Diagnostic-v0.3.47-to-v0.3.48.xdelta`: 13581 bytes; SHA-256 `5d8c8a7ae183b61a0905e628b0d87645eace0b335e04361c8c7323139b2d49f9`.
- `SRWZ-SP-Diagnostic-v0.3.48-from-original.xdelta`: 45598089 bytes; SHA-256 `457b57a68c871c5c2e96b163378859ee143cdab7f7f15927ee2b00c73af0d787`.

## Publication

Published [diagnostic-v0.3.48](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/tag/diagnostic-v0.3.48), verified all four uploaded asset sizes and SHA-256 digests, and shared both routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7470135311). The prerelease tag points to published baseline commit `b2bf43001456ee1c11b6f66b077cd0b9b83b239b`; local diagnostic source remains uncommitted. v0.3.20 remains the latest regular release. The subsequent hardware report confirms a black screen at boot.

## Hardware follow-up

[Tester report](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7483816934): original Japanese disc to v0.3.48 also black-screens. Its 17-field group reproduces the startup failure. Continue with the first nine fields in v0.3.49; interactions within the remaining group are still possible.
