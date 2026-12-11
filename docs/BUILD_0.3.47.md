# v0.3.47 — 33-field inline UI text boot diagnostic

Date: 2026-12-06. Hardware result: black screen at boot. Startup isolation only.

[Issue #1 reports v0.3.46 still black-screens](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7456629536). Split its failing 65-field group at complete field boundaries.

v0.3.47 retains the first 33 changed fields sorted by original file offset, on the booting v0.3.34 control. The other 32 fields from v0.3.46 return to their complete original allocations. Previously restored fields stay original. This is an address-order partition, not a semantic grouping.

| Group | Field envelope (file offsets, end exclusive) | Changed words | Changed bytes |
|---|---|---:|---:|
| Retained first 33 | `0x3AD1A0` through `0x3ADEDC` | 503 | 1,966 |
| Restored other 32 | `0x3ADEE0` through `0x3AF738` | 615 | 2,397 |

The envelopes contain gaps; only source-bound field allocations are selected. No field is cut. Other UI words and relocated pointer sites remain at v0.3.34 values. Code, ELF metadata, added English pool, post-save data, archive tables, boot extent and external assets remain unchanged.

`tools/build_ui_inline_33_diagnostic.py` hash-pins both executable inputs and verifies all 65 source hashes, capacities, terminators and non-overlapping allocations outside protected post-save spans. Combining both groups must reproduce v0.3.46 byte-for-byte; removing the selected group must reproduce v0.3.34 exactly. Guards check split boundaries and exact word/byte counts.

Strict decoding covers 795 Library, seven reference and ten narration records; 201 map records receive extent/header checks, not a new full-map decode audit. Run the script without arguments for a dry run or with `--write` to build original-disc/v0.3.46 upgrade routes. Writing hashes the full input/output, verifies readback and reconstructs the complete image from each patch.

Boot a separate output fresh on the same loader/storage/settings as previous tests. Report black screen, logo or title/menu, then stop. Do not select story, enter Library, start gameplay or save. Earlier freezes remain unresolved.

If this group fails where v0.3.34 boots, subdivide it further. If it boots, test the other 32 fields before attributing a cause; interactions remain possible. Neither outcome establishes a playable translation.

## Completed verification

Complete image readback and both patch reconstructions passed. Target: 3791781888 bytes.

- ISO SHA-256: `8a9e0b47a4adb928480b07a8f6d42dd35fc5492d3ae30ee152780b06e5b0b54e`.
- Executable SHA-256: `d764982188b06070a4f8b0c6ed53a3cc7293ded6f0e6508afda52191914ca88f`.
- `SRWZ-SP-Diagnostic-v0.3.46-to-v0.3.47.xdelta`: 14686 bytes; SHA-256 `011ec7f6e21408cd166637bda5b4a9b35df8986985649f28fcb877042e13bf45`.
- `SRWZ-SP-Diagnostic-v0.3.47-from-original.xdelta`: 45598106 bytes; SHA-256 `d089dd9a5df4439b7ec21d0261e0780e7bf1617326b552fcca48236a6912b0ca`.

## Publication

Published [diagnostic-v0.3.47](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/tag/diagnostic-v0.3.47), verified all four uploaded asset sizes and SHA-256 digests, and shared both routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7456775531). The prerelease tag points to published baseline commit `b2bf43001456ee1c11b6f66b077cd0b9b83b239b`; local diagnostic source remains uncommitted. v0.3.20 remains the latest regular release. The subsequent hardware report confirms a black screen at boot.

## Hardware follow-up

[Tester report](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7469928691): original Japanese disc to v0.3.47 still black-screens at boot. Its 33-field group reproduces the startup failure. Continue with the first 17 fields in v0.3.48; interactions within the remaining group are still possible.
