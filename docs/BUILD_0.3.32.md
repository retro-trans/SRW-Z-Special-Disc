# v0.3.32 — native-font boot diagnostic

Date: 2026-11-29. Diagnostic only, not a regular release or a confirmed playable build. Original-disc distribution prepared on 2026-11-30 for issue #1.

Published as [diagnostic-v0.3.32](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/tag/diagnostic-v0.3.32), with uploaded asset hashes and sizes verified. Shared in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7270505260). The prerelease tag points to published baseline commit `b2bf43001456ee1c11b6f66b077cd0b9b83b239b`; local diagnostic source changes were not committed or published as a reconstruction kit.

## Reason for this test

Hardware result, 2026-12-01: [issue #1 follow-up](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7297936317) reports a black screen before loading with OPL 1.2.0, Neutrino 1.8.0 and Riptopl 1.0, using USB and exFAT HDD. The unpatched Japanese game runs. This does not reproduce the earlier v0.3.31 control on the same confirmed setup. Reverting only the shared font routines is insufficient there. See `BUILD_0.3.33.md` for the next isolation step.

The tester confirmed v0.3.31 boots on OPL/internal drive and then freezes in Library. v0.3.31 retains native main code plus the English load segment and heap reservation, but deliberately lacks translated Library indexes and English hooks. The installed-table audit reproduces incorrect reads with those native indexes, including tentative entry FAITH (KW/22). The same archives pass structural checks with v0.3.29's matching indexes.

This next variant returns to the full v0.3.29 executable/data pairing and reverses only the English changes within the shared font routines. It tests whether that group of changes affects the black-screen outcome while preserving the translated indexes.

## Exact change

Restore the native 32-bit word at these 16 virtual addresses:

`0x13A618`, `0x13A61C`, `0x13AB34`, `0x13AD00`, `0x13AD04`, `0x13B240`, `0x13B508`, `0x13B50C`, `0x13B580`, `0x13B584`, `0x13B5C8`, `0x13B608`, `0x13B60C`, `0x13B61C`, `0x13B8FC`, `0x13BDA4`.

These are all differing words in the established shared font region `0x13A5A0..0x13C270`. They include hooks and related font allocation/geometry/width changes; this is a grouped diagnostic, not an isolated repair of a single instruction. The rest of the executable, added segment, heap reservation, translated Library tables, external data, boot configuration and file locations remain identical to v0.3.29. Other English hooks outside this font region remain active.

The builder verifies all 795 Library records using the preserved offset, terminal-boundary and size tables. This establishes structural consistency, not runtime rendering safety or full hardware compatibility.

## Test instructions

For an unmodified Japanese Special Disc image (SLPS-25920), use `SRWZ-SP-Diagnostic-v0.3.32-from-original.xdelta`. It produces the same v0.3.32 target as the upgrade routes below.

Apply `SRWZ-SP-Diagnostic-v0.3.29-to-v0.3.32.xdelta` to **v0.3.29**, not v0.3.30 or v0.3.31. Create a separate output, install it separately, and ensure OPL launches that installation with the same settings as the previous tests.

Alternatively, apply `SRWZ-SP-Diagnostic-v0.3.31-to-v0.3.32.xdelta` directly to **v0.3.31**. Both routes produce the identical v0.3.32 image. Use only the patch matching your input version.

Boot fresh and report whether it stays black, shows a logo, or reaches the title/menu. Stop at the title/menu. Do not enter Library, start gameplay or save with this diagnostic. The native font routines are incompatible with some English rendering paths, so missing or malformed text remains possible even though the Library indexes are restored.

- If it boots, reverting this font group changes the outcome; investigate these hooks and their dependencies next.
- If it remains black, a different change or interaction remains sufficient to cause the failure. This does not prove the font changes are safe.

## Build checks

Builder: `python tools/build_native_font_diagnostic.py --write`; omit `--write` for a plan check. Both executable inputs and the complete v0.3.29 source image are hash-pinned. Guards verify exactly 16 changed words, a native font region, unchanged executable bytes elsewhere, preserved file maps, strict Library decoding, full-image readback and complete xdelta reconstruction. Hardware follow-up reports a black screen; see the result above.

Completed: all 330 robot, 413 character and 52 glossary records passed structural checks; full-image readback and patch reconstruction passed. Image size remains 3,791,781,888 bytes. These local checks did not predict the subsequently reported black screen.

- ISO SHA-256: `3c11d2aa5a46452f99e6189f2d522b04f42d73c9251c5244ed381bff6d960e00`.
- Patch size: 13,305 bytes.
- Patch SHA-256: `86b0176391f81b7a6ef267b91f1579f4eb460b373af8fb10f81ad32bdfaf9c47`.

Direct v0.3.31 upgrade, built with `tools/build_upgrade_0331_0332.py`:

- Source SHA-256: `94f7a63cd80b33ab96239e5d3b9eaf9b76af348d5cecd643802c794328c0b49d`.
- Patch size: 46,930 bytes.
- Patch SHA-256: `82e22c6425f7d073ca161d797d49c1c71202c2412990fc1fbcb85c01da51ffb1`.
- Complete reconstruction verified against the same target size and SHA-256 above.

Original-disc route, built with `tools/build_original_0332.py`:

- Source SHA-256: `c3bd8c1af4e411e5ab2ae2d4be877170b6ab1ea9b51fa62bc0b91a51ba1a2952`.
- Patch size: 45,596,395 bytes.
- Patch SHA-256: `2cce277cb7eb061f176f745d2a1a712453e7de3ff0a34ff268258a02514f5051`.
- Complete reconstruction verified against the same target size and SHA-256 above.
