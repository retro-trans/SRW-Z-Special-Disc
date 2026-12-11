# v0.3.49 — 9-field inline UI text boot diagnostic

Date: 2026-12-07. Hardware result: black screen at boot. Startup isolation only.

[Issue #1 reports v0.3.48 still black-screens](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7483816934). Split its failing 17-field group at complete field boundaries.

v0.3.49 retains the first 9 changed fields sorted by original file offset, on the booting v0.3.34 control. The other 8 fields from v0.3.48 return to their complete original allocations. Previously restored fields stay original. This is an address-order partition, not a semantic grouping.

| Group | Field envelope (file offsets, end exclusive) | Changed words | Changed bytes |
|---|---|---:|---:|
| Retained first 9 | `0x3AD1A0` through `0x3AD3F0` | 133 | 521 |
| Restored other 8 | `0x3AD3F0` through `0x3AD5D0` | 102 | 395 |

The envelopes contain gaps; only source-bound field allocations are selected. No field is cut. Other UI words and relocated pointer sites remain at v0.3.34 values. Code, ELF metadata, added English pool, post-save data, archive tables, boot extent and external assets remain unchanged.

`tools/build_ui_inline_9_diagnostic.py` hash-pins both executable inputs and verifies all 17 source hashes, capacities, terminators and non-overlapping allocations outside protected post-save spans. Combining both groups must reproduce v0.3.48 byte-for-byte; removing the selected group must reproduce v0.3.34 exactly. Guards check split boundaries and exact word/byte counts.

Strict decoding covers 795 Library, seven reference and ten narration records; 201 map records receive extent/header checks, not a new full-map decode audit. Run the script without arguments for a dry run or with `--write` to build original-disc/v0.3.48 upgrade routes. Writing hashes the full input/output, verifies readback and reconstructs the complete image from each patch.

Boot a separate output fresh on the same loader/storage/settings as previous tests. Report black screen, logo or title/menu, then stop. Do not select story, enter Library, start gameplay or save. Earlier freezes remain unresolved.

If this group fails where v0.3.34 boots, subdivide it further. If it boots, test the other 8 fields before attributing a cause; interactions remain possible. Neither outcome establishes a playable translation.

## String inventory observation

The retained nine fields contain three equipment names followed by six memory-card status/prompt messages, including the checking-card message at file offset `0x3AD1F0`. The restored eight fields contain system-file and save/load messages. These are display strings, not module filenames. Their presence makes the startup memory-card UI a useful area to investigate, but it does not establish which field or rendering behavior causes the failure. Keep the same test configuration for this partition comparison.

## Completed verification

Complete image readback and both patch reconstructions passed. Target: 3791781888 bytes.

- ISO SHA-256: `6f080512eb13a31d38e9baad5eef6ca1fa9a2751ebf1b590e31f8179a16668c6`.
- Executable SHA-256: `02c970f0a4a4eaccdaa21b28bcde7f44338c1e42ffe12f3f2a125d2d86afb8ba`.
- `SRWZ-SP-Diagnostic-v0.3.48-to-v0.3.49.xdelta`: 13356 bytes; SHA-256 `fecd1fabaa303619d396154870953f7937b5d4f6e587ae8c65e7217ccaf49429`.
- `SRWZ-SP-Diagnostic-v0.3.49-from-original.xdelta`: 45598070 bytes; SHA-256 `8f80ac4a3b9067ecddd0c311de5f7b0eb18aee6e73b8442138bda043a493176f`.

## Publication

Published [diagnostic-v0.3.49](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/tag/diagnostic-v0.3.49), verified all four uploaded asset sizes and SHA-256 digests, and shared both routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7484004384). The prerelease tag points to published baseline commit `b2bf43001456ee1c11b6f66b077cd0b9b83b239b`; local diagnostic source remains uncommitted. v0.3.20 remains the latest regular release. The subsequent hardware report confirms a black screen at boot.

## Hardware follow-up

[Tester report](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7508596603): original Japanese disc to v0.3.49 also black-screens. Its nine-field group reproduces the startup failure. Continue with the first five fields in v0.3.50; interactions within the remaining group are still possible.
