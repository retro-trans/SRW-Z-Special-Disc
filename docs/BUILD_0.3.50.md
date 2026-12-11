# v0.3.50 — 5-field inline UI text boot diagnostic

Date: 2026-12-08. Hardware result: black screen at boot. Startup isolation only.

[Issue #1 reports v0.3.49 still black-screens](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7508596603). Split its failing 9-field group at complete field boundaries.

v0.3.50 retains the first 5 changed fields sorted by original file offset, on the booting v0.3.34 control. The other 4 fields from v0.3.49 return to their complete original allocations. Previously restored fields stay original. This is an address-order partition, not a semantic grouping.

| Group | Field envelope (file offsets, end exclusive) | Changed words | Changed bytes |
|---|---|---:|---:|
| Retained first 5 | `0x3AD1A0` through `0x3AD2D0` | 67 | 262 |
| Restored other 4 | `0x3AD2D0` through `0x3AD3F0` | 66 | 259 |

The envelopes contain gaps; only source-bound field allocations are selected. No field is cut. Other UI words and relocated pointer sites remain at v0.3.34 values. Code, ELF metadata, added English pool, post-save data, archive tables, boot extent and external assets remain unchanged.

`tools/build_ui_inline_5_diagnostic.py` hash-pins both executable inputs and verifies all 9 source hashes, capacities, terminators and non-overlapping allocations outside protected post-save spans. Combining both groups must reproduce v0.3.49 byte-for-byte; removing the selected group must reproduce v0.3.34 exactly. Guards check split boundaries and exact word/byte counts.

Strict decoding covers 795 Library, seven reference and ten narration records; 201 map records receive extent/header checks, not a new full-map decode audit. Run the script without arguments for a dry run or with `--write` to build original-disc/v0.3.49 upgrade routes. Writing hashes the full input/output, verifies readback and reconstructs the complete image from each patch.

Boot a separate output fresh on the same loader/storage/settings as previous tests. Report black screen, logo or title/menu, then stop. Do not select story, enter Library, start gameplay or save. Earlier freezes remain unresolved.

If this group fails where v0.3.34 boots, subdivide it further. If it boots, test the other 4 fields before attributing a cause; interactions remain possible. Neither outcome establishes a playable translation.

## String inventory observation

The retained five fields contain three equipment names, the checking-memory-card message at file offset `0x3AD1F0`, and the no-card message at `0x3AD220`. The restored four contain format/swap status messages. These are display strings, not module filenames. The startup memory-card UI remains a lead, not a confirmed cause. Keep the same memory-card configuration for comparison.

## Completed verification

Complete image readback and both patch reconstructions passed. Target: 3791781888 bytes.

- ISO SHA-256: `41abf2b7c55688903f434c43a4c4063c9e0526f8bb33618fe5123ab1da986882`.
- Executable SHA-256: `4d6f23de1929ec86c66e290337772858cff07e4158126118868b839d544ce7e2`.
- `SRWZ-SP-Diagnostic-v0.3.49-to-v0.3.50.xdelta`: 13275 bytes; SHA-256 `638f5c797c6e78a11d77c07a4cf39b7990017e051d1b97a001cf9e92e12a17b4`.
- `SRWZ-SP-Diagnostic-v0.3.50-from-original.xdelta`: 45598036 bytes; SHA-256 `04eb8f27fda80a0ece6820dfed052fbac7103bed672ae1b4c7278d882c3e8604`.

## Publication

Published [diagnostic-v0.3.50](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/tag/diagnostic-v0.3.50), verified all four uploaded asset sizes and SHA-256 digests, and shared both routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7508842025). The prerelease tag points to published baseline commit `b2bf43001456ee1c11b6f66b077cd0b9b83b239b`; local diagnostic source remains uncommitted. v0.3.20 remains the latest regular release. The subsequent hardware report confirms a black screen at boot.

## Hardware follow-up

[Tester report](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7524761038): original Japanese disc to v0.3.50 still black-screens. Continue with the checking-memory-card field alone in v0.3.51, restoring the other four fields. The specific cause remains unconfirmed.
