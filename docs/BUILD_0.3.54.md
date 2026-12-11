# v0.3.54 — native save-size placeholder repair

Date: 2026-12-11. Full-English hardware test candidate; physical-console success reported on 2026-12-11.

## Evidence and root cause

[Issue #1 reports v0.3.53 black-screens](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7617033133). The tester has offered one final test.

The no-memory-card message contains a runtime placeholder, not a literal required capacity. The unchanged startup initializer at VA `0x1998E0` formats 276, 87 and 21 into full-width digit buffers. At `0x19993C`, `0x199964`, `0x19998C` and `0x1999B4` it calls the substring-search function at `0x1A5800` with the full-width nine pattern at `0x4AD538` (`82 58 00`). It then unconditionally calls the bounded string-copy routine at `0x1A5640`, using the returned address and lengths 6, 6, 4 and 4.

The menu encoder converted every displayed nine to the private glyph `85 50`. Consequently the search returns zero and the copy uses a null destination. This is a concrete fault in the translated startup data. A bounded execution of the actual MIPS formatter, search and copy instructions reproduces it in v0.3.53 and in full-English v0.3.29. The native v0.3.34 control completes the same routine.

| Message | File offset | Pointer slot VA | Native placeholder | Runtime value |
| --- | --- | --- | --- | --- |
| No memory card | `0x3AD220` | `0x4728F4` | 999 | 276 |
| Insufficient space, game | `0x3AD5F0` | `0x472930` | 999 | 276 |
| Insufficient space, stage | `0x3AD670` | `0x472934` | 99 | 87 |
| Insufficient space, Battle Viewer | `0x3AD870` | `0x472954` | 99 | 21 |

Fixing only the first message still produces a null destination at the second. Tests progressively repair zero through all four messages and verify each next failure, then successful completion of all four.

## Candidate

Use the complete v0.3.29 English image, including the later translation/UI fixes through v0.3.28 and its corrected ELF packaging. Preserve the native full-width placeholder bytes in all four translated messages. Exactly 20 executable bytes differ from v0.3.29; field sizes, pointers, code, ELF layout, font hooks, heap, added English pool, archive tables and external assets remain unchanged.

This restores full translation support compared with the deliberately stripped diagnostic builds. It does not assert that all remaining Library, rendering or gameplay issues are resolved.

`tools/system_runtime_tokens.py` applies this field-specific rule during future executable translation builds through `reuse_system_text.py`. Missing/ambiguous placeholders fail rather than silently producing unsafe data. Ordinary menu digits retain their existing encoding.

## Validation

`python -B tools/test_save_size_runtime.py` passes four regression tests. `verify_save_size_runtime.py` runs actual MIPS instructions with Unicorn, skipping only the unrelated memory-card driver initialization before the formatting/substitution block. Zero remains unmapped. The repaired code writes the expected numeric values and preserves every other message byte; every recorded write lies within expected buffers, flags or placeholder spans. This is a bounded CPU test, not BIOS/IOP emulation or hardware certification.

`build_save_size_fix.py` pins v0.3.29, checks all four original field hashes and English preimages, locks the startup/formatter/search/copy code hashes, and rejects any change beyond the 20 expected data bytes. Strict decoding covers 795 Library records, seven reference records and ten narrations. The 201 map records receive extent/header checks. All five LOADFILE buffer-size models pass.

Both advertised patches were fully reconstructed and hashed successfully: original Japanese disc to v0.3.54, and diagnostic v0.3.53 to v0.3.54. No original script dump or game image is distributed.

## Completed artifacts and smoke check

Target ISO: 3791781888 bytes; SHA-256 `d6f89d23a7956b56aac16464eb77b8f07bf2475c4f315b7f63c0535758544244`. Executable SHA-256: `7da44f4b9edfc673dce16647e9d92bc61e0247daa933211f47cc65a92935da97`. Full image readback passed.

- `SRWZ-SP-Diagnostic-v0.3.53-to-v0.3.54.xdelta`: 43245 bytes; SHA-256 `896f45888867c636648364b7d4029f9a6052e8fdaa7a28c8e175d55027de618e`; full reconstruction passed.
- `SRWZ-SP-Diagnostic-v0.3.54-from-original.xdelta`: 45596409 bytes; SHA-256 `e05316792a991a52a59396757618af4f3a9a15fa209382fc93fd21d885458663`; full reconstruction passed.

PCSX2 v1.7.4005 cold boot, both memory cards disabled, reached the English no-memory-card prompt displaying 276 KB. Native screenshot: `work/ui/runtime/_SLPS-25920_20261211173732.png`. Navigation beyond that prompt and Library entry/exit were not verified in this session; no console-compatibility claim follows from this smoke check.

## Publication

Published [diagnostic-v0.3.54](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/tag/diagnostic-v0.3.54) as a prerelease. All four staged asset names, sizes and GitHub SHA-256 digests matched before publication; streaming the four public downloads reproduced the same hashes afterward. The latest regular release remains v0.3.20. Receipts are in `work/output/diagnostic-v0.3.54-public-verification.json`.

[Tester reply](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7617858542) was posted and read back successfully, with both xdelta routes and the pending physical-console/Library limitations.

## Final hardware report

[riohcx reports](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7624752241) that the original-disc patch boots on real PS2 hardware and reaches the title/menu; Library, Theater, Battle Viewer, Extra Stage/story mode, Link Data, saving/loading and battle animations work. This is feature-level testing, not a complete playthrough. The identical image is promoted under public version 0.9.0.
