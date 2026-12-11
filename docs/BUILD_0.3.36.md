# v0.3.36 — relocated UI pointer boot diagnostic

Date: 2026-12-01. Hardware result: reaches title/menu. Startup isolation only.

Issue #1 confirms [v0.3.35 fails to boot](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7309989661), while v0.3.34 reaches the title menu. The 10,587-word non-post-save data group restored in v0.3.35 is therefore sufficient to change startup in this configuration. This does not identify a specific bad string or prove an alignment fault.

v0.3.36 starts from the booting v0.3.34 executable and copies only 277 relocated UI data pointers from v0.3.35. The other 10,310 UI-group words remain at v0.3.34 values. Code, inline strings, layout, archive tables, post-save scripts/text, the added English pool and ELF metadata match v0.3.34. Disc construction copies v0.3.35 and replaces only its existing executable extent; all external assets remain unchanged.

The 277 sites comprise 274 references bound to the original UI text offsets in the translation metadata and three compact spirit-name references (Soul, Love, Bond). Both old and new addresses must resolve to terminated strings within unique file-backed ELF load segments. Selection is based on changed data words pointing into the relocated UI pool, followed by ownership checks; it does not modify embedded code references.

`python -B tools/build_ui_pointers_diagnostic.py` checks the plan; `--write` creates the image and both patches. Executable inputs are hash-pinned. Guards verify exact counts, unchanged protected groups, matching archive tables and a byte-level reversal back to v0.3.34. Strict decoding covers 795 Library, seven reference and ten narration records; 201 map records receive extent/header checks. No new full-map decode audit is claimed.

Build verification hashes the complete input and output image, checks output readback, and reconstructs the complete output separately from each xdelta route. Artifact identities are recorded after generation.

Apply either the original-disc patch to the unmodified Japanese SLPS-25920 image or the upgrade to diagnostic v0.3.35. Boot a separate output image fresh with the same loader/storage/settings used for v0.3.34 and v0.3.35. Report black screen, logo, or title/menu; stop at the title/menu. Do not select story, enter Library, start gameplay or save.

If this build fails while v0.3.34 boots, the selected pointer group is sufficient to change startup in this configuration. If it boots, test the complementary UI group and possible interactions next. Neither result alone establishes a playable fix or resolves the story-menu freeze.

## Completed verification

Complete image readback and both patch reconstructions passed. Target: 3791781888 bytes.

- ISO SHA-256: `b79a8dba574b1e9ba6d790fcf85962f9db5407733340484692ac947c73c22ee3`.
- Executable SHA-256: `406e5632cf362057133ed8d9ff823d794d1190e5a790da37a20cb56d7040c723`.
- `SRWZ-SP-Diagnostic-v0.3.35-to-v0.3.36.xdelta`: 31732 bytes; SHA-256 `3ef8ac92a3bd257d1142a157d1b313363db7aefab2721d8aa28518906ed924b9`.
- `SRWZ-SP-Diagnostic-v0.3.36-from-original.xdelta`: 45598136 bytes; SHA-256 `429499d9402d2693aa31de66e5bd96a1be84f1490145a82f37cb11e1e1a3c779`.

## Publication

Published [diagnostic-v0.3.36](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/tag/diagnostic-v0.3.36), verified all four uploaded asset sizes and SHA-256 digests, and shared both routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7310562896). The prerelease tag points to published baseline commit `b2bf43001456ee1c11b6f66b077cd0b9b83b239b`; local diagnostic source remains uncommitted. v0.3.20 remains the latest regular release. The subsequent tester report confirms title/menu startup; see below.

## Hardware follow-up recorded 2026-12-02

[The tester reports](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7315036235) that the original-disc-to-v0.3.36 patch boots and reaches the title/menu. The 277 relocated UI pointers alone therefore do not reproduce the startup failure in this configuration. The remaining 10,310 UI-group words, or their interaction with these pointers, remain candidates. Test that complementary group next. Gameplay and the previously reported story/Library freezes remain unverified.
