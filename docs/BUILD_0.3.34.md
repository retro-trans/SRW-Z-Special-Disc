# v0.3.34 — archive-table boot diagnostic

Date: 2026-12-01. Startup isolation only; the tester confirms it reaches the title menu. Later modes remain unverified.

Published as [diagnostic-v0.3.34](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/tag/diagnostic-v0.3.34), with all four uploaded asset sizes and SHA-256 digests verified. Shared in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7302015078). The asset-only prerelease tag points to published baseline commit `b2bf43001456ee1c11b6f66b077cd0b9b83b239b`; local diagnostic source changes were not committed or published as a reconstruction kit.

## Evidence

Subsequent result: [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7304893794) reports that the original-disc-to-v0.3.34 patch loads and reaches the title menu without a black screen. The retained archive-table group permits startup in this diagnostic configuration. This is not evidence that gameplay, Library or story-menu selection works. See `BUILD_0.3.35.md` for the next split of the excluded data.

[Issue #1's follow-up](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7301540495) reports that original-to-v0.3.33 stays black at load, while the original-to-v0.3.31 control boots on the same setup and then freezes on story-menu selection. Do not conflate that later freeze with the initial startup failure or claim its cause has been established.

The pinned executables differ in exactly 18,550 32-bit words, all between file offsets `0x354330` and `0x3C5074`. Their main-code region, ELF headers, added English segment and heap reservation match. The next test divides the main-data differences into archive-binding tables and everything else.

## Exact construction

Use the v0.3.31 executable as the template and copy only these table ranges from v0.3.33:

| Table | File offset | Bytes |
|---|---:|---:|
| Map archive offsets, including terminal | `0x3542F0` | 808 |
| Reference archive offsets, including terminal | `0x384A00` | 32 |
| Character Library decoded sizes | `0x385F30` | 1652 |
| Character Library offsets, including terminal | `0x3865B0` | 1656 |
| Robot Library decoded sizes | `0x386C30` | 1320 |
| Robot Library offsets, including terminal | `0x387160` | 1324 |
| Glossary decoded sizes | `0x387690` | 208 |
| Glossary offsets, including terminal | `0x387770` | 212 |
| Narration decoded sizes | `0x387850` | 40 |
| Narration offsets, including terminal | `0x387880` | 44 |

Exactly 1,797 words differ from v0.3.31, and exactly 16,753 words are restored from v0.3.33. Every byte outside these table ranges matches the v0.3.31 executable. UI text/pointers, compact labels, UI geometry and post-save scripts/text are restored together; the extra segment remains loaded but no additional hooks are enabled.

A separate byte-by-byte comparison counts 3,972 individual changed bytes relative to the v0.3.31 executable, all contained in the table ranges above. Its hash-only/numeric inventory is saved under `work/analysis/archive-table-diagnostic-0334.json`.

Write this executable into a copy of the v0.3.33 disc. Preserve its executable extent, directory entries, SYSTEM.CNF, VMAP.DAT and all external files. This is an archive-table group test, not an individual-table fix or a restoration of the entire original Japanese game.

## Checks

`python -B tools/build_archive_tables_diagnostic.py` checks the plan; `--write` creates the ISO and xdelta routes from the original Japanese disc and v0.3.33.

Inputs are hash-pinned. Guards enforce the two exact word counts, disjoint retained/restored groups, table bounds, unchanged executable metadata, exact v0.3.31 bytes outside the tables and unchanged disc maps. The existing loader model passes at five buffer sizes; this is not physical-console emulation.

Strict decoding validates all 795 Library records, seven reference records and ten narration records, including narration size tables and nested containers. The reference archive retains a zero-filled tail beyond its last record; that is checked rather than treated as a record. All 201 map extents and compressed headers are checked, and the map table/archive pairing is unchanged from v0.3.33; a new full map decode audit is not claimed.

Writing additionally verifies the complete v0.3.33 input, complete output readback and complete reconstruction from both xdelta routes. Artifact identities are added after generation.

Completed: plan guards, archive checks, output readback and both complete patch reconstructions passed. Image size remains 3,791,781,888 bytes.

- ISO SHA-256: `8cfac974cc1ad9298cc0c7b01fa9b70e7fad018f2eddb5a6cf34dc5fa04809a2`.
- Executable SHA-256: `add315e0031ca143fcb61b7c745fae0372045ba7e15137463461bbab5903b59b`.
- Original-disc patch: 45,597,947 bytes; SHA-256 `7932704fd29b7a9f6a05be55daa524a7c5aa8fb103511b35d8c82a46544b0e0e`.
- v0.3.33 upgrade patch: 44,153 bytes; SHA-256 `287ed57dbcb13a6a0df4ae9d4f75deba3163c8fa3cc2c5905aae362f456272d9`.

## Hardware test and interpretation

Apply the matching original-disc or v0.3.33 upgrade patch to a separate output. Boot fresh with the same loader/storage/settings used for the successful v0.3.31 control and failing v0.3.33 test. Report black screen, logo, or title/menu; **stop at the title/menu**. Do not select story, enter Library, start gameplay or save. Missing text is expected to remain possible.

- If v0.3.34 boots, restoring the non-archive data group changes the outcome. Investigate UI/text pointers, inline strings, layout data and post-save data, including their interactions with retained archive bindings.
- If it remains black, the retained archive-table group is sufficient to change the outcome relative to v0.3.31 on that setup. Subdivide those tables next; this does not by itself identify a corrupt archive or a specific table.
