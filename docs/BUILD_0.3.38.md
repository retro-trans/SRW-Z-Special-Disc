# v0.3.38 — non-inline-field UI data boot diagnostic

Date: 2026-12-02. Hardware result: reaches title/menu. Startup isolation only.

[Issue #1 reports v0.3.37 black-screens on boot](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7338790082). v0.3.34 and v0.3.36 reached the title/menu. The complementary UI data group is sufficient to change startup in that configuration, without the 277 relocated UI references.

The failing 10,310-word group divides into two disjoint groups:

| Group | Changed bytes | Changed words | v0.3.38 |
|---|---:|---:|---|
| 2,078 translated inline fields identified by source-bound UI metadata | 37,659 | 10,141 | Restore v0.3.34 |
| Remaining UI edits outside those fields | 449 | 169 | Retain v0.3.37 |

The small retained group includes compact glyph cells, setup marquee layout records and other UI edits not covered by those inline-field bindings. It is not exclusively layout data or exclusively non-text data. The shared Soul name/abbreviation private glyph from v0.3.37 remains included. No specific change is yet established as the cause.

`tools/build_ui_noninline_diagnostic.py` reads hash-pinned v0.3.37 and v0.3.34 executables. For each changed inline field, it verifies the native source hash, aligned capacity, translated terminator and absence of overlaps or post-save fields, then restores the entire allocation. Guards check 2,078 fields, exact byte/word counts and disjoint groups. Combining both groups must reproduce v0.3.37 byte-for-byte; removing the retained group must reproduce v0.3.34 byte-for-byte.

Code, ELF metadata, the added English pool, archive tables, post-save scripts/text, boot extent, directory entries and external assets remain unchanged. Strict decoding covers 795 Library, seven reference and ten narration records; 201 map records receive extent/header checks, not a new full-map decode audit.

Run `python -B tools/build_ui_noninline_diagnostic.py` for the plan checks, or add `--write` to generate the image and original-disc/v0.3.37 upgrade patches. Writing hashes the complete source and output, checks complete output readback, and reconstructs the output independently from both patches.

Boot a separate output fresh on the same loader/storage/settings as the prior tests. Report black screen, logo or title/menu, then stop. Do not select story, enter Library, start gameplay or save. Earlier freezes remain unresolved.

If this 169-word group fails where v0.3.34 boots, subdivide it next. If it boots, test the inline-field group and possible interactions. Startup results alone do not establish a playable translation.

## Completed verification

Complete image readback and both patch reconstructions passed. Target: 3791781888 bytes.

- ISO SHA-256: `5013bc0ea6eae3a0e5737df59ecbd0904efe824b9ccb79c793c75397918753cd`.
- Executable SHA-256: `0fc86135a6d537f7b50a387258f3e1fd0417c8aa827f9bcd0ab85c8b1441418d`.
- `SRWZ-SP-Diagnostic-v0.3.37-to-v0.3.38.xdelta`: 31456 bytes; SHA-256 `10948a179ce0f3711ca876a8669f22a1612041c4d6069b3da5fcc431a5ca997d`.
- `SRWZ-SP-Diagnostic-v0.3.38-from-original.xdelta`: 45597998 bytes; SHA-256 `398a6fca1b6a30d0feb7ef26356db882d3aac0849dd3ba0b9ced747a48f94786`.

## Publication

Published [diagnostic-v0.3.38](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/tag/diagnostic-v0.3.38), verified all four uploaded asset sizes and SHA-256 digests, and shared both routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7339900157). The prerelease tag points to published baseline commit `b2bf43001456ee1c11b6f66b077cd0b9b83b239b`; local diagnostic source remains uncommitted. v0.3.20 remains the latest regular release. The subsequent hardware report confirms title/menu startup; see below.

## Hardware follow-up — 2026-12-02

[Issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7343841945) confirms the original-disc-to-v0.3.38 patch boots to the title/menu. The 169-word group alone does not reproduce the failure. Test the 2,078 inline fields separately in v0.3.39; interactions remain possible. Later modes remain unverified.
