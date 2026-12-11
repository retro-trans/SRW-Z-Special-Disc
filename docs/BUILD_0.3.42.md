# v0.3.42 — 260-field inline UI text boot diagnostic

Date: 2026-12-04. Hardware result: black screen at boot. Startup isolation only.

[Issue #1 reports v0.3.41 still black-screens](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7399107557). Split its failing 520-field group at complete field boundaries.

v0.3.42 retains the first 260 changed fields sorted by original file offset, on the booting v0.3.34 control. The other 260 fields from v0.3.41 return to their complete original allocations. Previously restored fields stay original. This is an address-order partition, not a semantic grouping.

| Group | Field envelope (file offsets, end exclusive) | Changed words | Changed bytes |
|---|---|---:|---:|
| Retained first 260 | `0x375CB0` through `0x3AF738` | 2,592 | 10,007 |
| Restored other 260 | `0x3AF740` through `0x3B2A88` | 1,704 | 6,385 |

The envelopes contain gaps; only source-bound field allocations are selected. No field is cut. Other UI words and relocated pointer sites remain at v0.3.34 values. Code, ELF metadata, added English pool, post-save data, archive tables, boot extent and external assets remain unchanged.

`tools/build_ui_inline_260_diagnostic.py` hash-pins both executable inputs and verifies all 520 source hashes, capacities, terminators and non-overlapping allocations outside protected post-save spans. Combining both groups must reproduce v0.3.41 byte-for-byte; removing the selected group must reproduce v0.3.34 exactly. Guards check split boundaries and exact word/byte counts.

Strict decoding covers 795 Library, seven reference and ten narration records; 201 map records receive extent/header checks, not a new full-map decode audit. Run the script without arguments for a dry run or with `--write` to build original-disc/v0.3.41 upgrade routes. Writing hashes the full input/output, verifies readback and reconstructs the complete image from each patch.

Boot a separate output fresh on the same loader/storage/settings as previous tests. Report black screen, logo or title/menu, then stop. Do not select story, enter Library, start gameplay or save. Earlier freezes remain unresolved.

If this group fails where v0.3.34 boots, subdivide it further. If it boots, test the other 260 fields before attributing a cause; interactions remain possible. Neither outcome establishes a playable translation.

## Completed verification

Complete image readback and both patch reconstructions passed. Target: 3791781888 bytes.

- ISO SHA-256: `edfa43d36cc61212743c9c9ce7d417cfbcfd06c8ef003c1ba327295ff27a7b26`.
- Executable SHA-256: `81ce92cd6bd731dcfa6e57e10f3efc73136706cfb5450b5b9700965393aa8ae4`.
- `SRWZ-SP-Diagnostic-v0.3.41-to-v0.3.42.xdelta`: 17173 bytes; SHA-256 `44f987c53b724d645c04ec6aabf4dd803150eb272901b56ff7c9caf9f27b549e`.
- `SRWZ-SP-Diagnostic-v0.3.42-from-original.xdelta`: 45598138 bytes; SHA-256 `ed325f15fc0f0b542e9457bfc2298fd4189d908f52e9c708e41cb34fbbc6bd2f`.

## Publication

Published [diagnostic-v0.3.42](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/tag/diagnostic-v0.3.42), verified all four uploaded asset sizes and SHA-256 digests, and shared both routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7399328744). The prerelease tag points to published baseline commit `b2bf43001456ee1c11b6f66b077cd0b9b83b239b`; local diagnostic source remains uncommitted. v0.3.20 remains the latest regular release. The subsequent hardware report confirms a black screen at boot.

## Hardware follow-up

[Tester report](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7408073247): original Japanese disc to v0.3.42 also black-screens at launch. Continue with v0.3.43, splitting the 260-field group into two complete 130-field groups.
