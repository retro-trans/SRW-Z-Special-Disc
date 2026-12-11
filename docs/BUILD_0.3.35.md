# v0.3.35 — UI-data boot diagnostic

Date: 2026-12-01. Startup isolation only; hardware test failed at boot.

Published as [diagnostic-v0.3.35](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/tag/diagnostic-v0.3.35), with all four uploaded asset hashes and sizes verified. Shared in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7306936960). The asset-only prerelease tag points to published baseline commit `b2bf43001456ee1c11b6f66b077cd0b9b83b239b`; local diagnostic source changes were not committed or published as a reconstruction kit.

## Evidence and partition

[The tester confirms](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7304893794) v0.3.34 reaches the title menu without a black screen. v0.3.33 failed at startup on that setup. Those builds differ in 16,753 executable data words; their archive tables, code, added segment and external disc assets match.

The next test splits those words into two coherent groups:

| Group | Changed words | v0.3.35 selection |
|---|---:|---|
| Remaining non-post-save data: UI strings, pointers, compact labels, layout data and related fields | 10,587 | v0.3.33 values |
| Post-save scripts and text | 6,166 | Booting v0.3.34 values |

The post-save group comprises file spans `[0x38CA90, 0x39AD10)` for scripts and `[0x3B8BE0, 0x3BE6F0)` for text. There are 378 changed script words and 5,788 changed text words. All 378 changed data pointers whose original values reference that text pool lie within the protected script span. Restore scripts and text together, preserving their scene table at `0x39AD10` as well.

Construction starts with the v0.3.33 executable and replaces only those two spans with v0.3.34 bytes. Equivalently it adds the remaining UI data group to v0.3.34. A byte-for-byte reconstruction check proves no other bytes differ from v0.3.33. Archive tables match both controls, and the main code, ELF metadata, heap reservation, added segment, executable LBA, SYSTEM.CNF, VMAP.DAT, directory entries and external files remain at the v0.3.34 values.

The group label does not prove that a UI string causes the fault. The experiment includes interactions with the retained native code and translated archives. A successful diagnostic startup still does not establish a playable translation or resolve the previously reported story-menu freeze.

## Verification

`python -B tools/build_ui_data_diagnostic.py` checks the plan; `--write` creates the ISO and xdelta routes from the original Japanese disc and v0.3.34.

Both executable inputs are hash-pinned. Guards check exact word counts, post-save pointer ownership, matching scene/archive tables, executable extent and a byte-level reconstruction of the failing comparison executable. Strict decoding checks 795 Library, seven reference and ten narration records; bounds/header checks cover 201 map records. The map payload is unchanged and no new full-map decode audit is claimed.

Writing verifies the complete v0.3.34 source, complete output readback, directory/runtime-map preservation and complete reconstruction from both patch routes. Artifact identities are recorded after generation. The subsequent physical-console test failed at boot.

Completed: plan guards, archive checks, complete image readback and both reconstruction routes passed. Target size is 3,791,781,888 bytes.

- ISO SHA-256: `4b2922455235e96bb7eefd1c1ffcd61194238f72db9af52d04788aaa7ac5b45e`.
- Executable SHA-256: `1e3a58c89d71be914b7ab9d6273f5fbb2d575625a15cde376248fd2aa1b55937`.
- Original-disc patch: 45,597,307 bytes; SHA-256 `91a6d22ba59f065df0e266008eca3f1644e6390397b19fbbea7a00a7c7959c10`.
- v0.3.34 upgrade patch: 31,340 bytes; SHA-256 `c03091d0bc6c189f2c8684d6dc4e7014bcc8d1a9f903eb7895922984862d0d0c`.

## Hardware test

Apply either the original-disc patch to an unmodified Japanese SLPS-25920 image or the v0.3.34 upgrade to the exact diagnostic v0.3.34 image. Create a separate output and boot fresh using the same loader/storage/settings as the successful v0.3.34 test.

Report black screen, logo, or title/menu. **Stop at the title/menu; do not select story, enter Library, start gameplay, or save.** Missing or malformed text remains possible.

- If v0.3.35 stays black where v0.3.34 boots, the restored non-post-save data group is sufficient to change startup in this configuration. Split its strings, pointers and layout data next.
- If v0.3.35 boots where v0.3.33 fails, restoring the native post-save group changes the outcome with the other data present. Investigate the post-save text/pointers and their interactions; this does not prove either group has a standalone fault.

## Hardware result — 2026-12-01

[Issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7309989661) reports the original-disc patch returns to a black screen and fails to boot. v0.3.34 reached the title menu on the same reported setup. Continue with v0.3.36 to isolate the 277 relocated UI data pointers from the other 10,310 UI-group words. The cause remains unproven.
