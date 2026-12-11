# v0.3.43 — 130-field inline UI text boot diagnostic

Date: 2026-12-04. Hardware result: reaches title/menu. Startup isolation only.

[Issue #1 reports v0.3.42 still black-screens](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7408073247). Split its failing 260-field group at complete field boundaries.

v0.3.43 retains the first 130 changed fields sorted by original file offset, on the booting v0.3.34 control. The other 130 fields from v0.3.42 return to their complete original allocations. Previously restored fields stay original. This is an address-order partition, not a semantic grouping.

| Group | Field envelope (file offsets, end exclusive) | Changed words | Changed bytes |
|---|---|---:|---:|
| Retained first 130 | `0x375CB0` through `0x3A99F4` | 1,072 | 4,125 |
| Restored other 130 | `0x3A99F8` through `0x3AF738` | 1,520 | 5,882 |

The envelopes contain gaps; only source-bound field allocations are selected. No field is cut. Other UI words and relocated pointer sites remain at v0.3.34 values. Code, ELF metadata, added English pool, post-save data, archive tables, boot extent and external assets remain unchanged.

`tools/build_ui_inline_130_diagnostic.py` hash-pins both executable inputs and verifies all 260 source hashes, capacities, terminators and non-overlapping allocations outside protected post-save spans. Combining both groups must reproduce v0.3.42 byte-for-byte; removing the selected group must reproduce v0.3.34 exactly. Guards check split boundaries and exact word/byte counts.

Strict decoding covers 795 Library, seven reference and ten narration records; 201 map records receive extent/header checks, not a new full-map decode audit. Run the script without arguments for a dry run or with `--write` to build original-disc/v0.3.42 upgrade routes. Writing hashes the full input/output, verifies readback and reconstructs the complete image from each patch.

Boot a separate output fresh on the same loader/storage/settings as previous tests. Report black screen, logo or title/menu, then stop. Do not select story, enter Library, start gameplay or save. Earlier freezes remain unresolved.

If this group fails where v0.3.34 boots, subdivide it further. If it boots, test the other 130 fields before attributing a cause; interactions remain possible. Neither outcome establishes a playable translation.

## Completed verification

Complete image readback and both patch reconstructions passed. Target: 3791781888 bytes.

- ISO SHA-256: `56abaa004982917246af728b5360113a39272c93dcbcb0bfda34443ff151544d`.
- Executable SHA-256: `1743058fd14bf9aa5cef215d9303becd3185c771cf1b06aac29a8be6c5a74f52`.
- `SRWZ-SP-Diagnostic-v0.3.42-to-v0.3.43.xdelta`: 15972 bytes; SHA-256 `fbf69e786d912a52d976dcaf79478a90329217acab040a41590d3795fe861a45`.
- `SRWZ-SP-Diagnostic-v0.3.43-from-original.xdelta`: 45597913 bytes; SHA-256 `d141ad13a2df65891bcf2bae6f01d446c0d7125906f4d87a927f38987e2fc055`.

## Publication

Published [diagnostic-v0.3.43](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/tag/diagnostic-v0.3.43), verified all four uploaded asset sizes and SHA-256 digests, and shared both routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7408669014). The prerelease tag points to published baseline commit `b2bf43001456ee1c11b6f66b077cd0b9b83b239b`; local diagnostic source remains uncommitted. v0.3.20 remains the latest regular release. The subsequent hardware report confirms title/menu startup only.

## Hardware follow-up

[Tester report](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7431975000): original Japanese disc to v0.3.43 reaches the title/menu. Test the other 130 fields separately in v0.3.44 to distinguish an independently failing group from an interaction. Later modes remain unverified.
