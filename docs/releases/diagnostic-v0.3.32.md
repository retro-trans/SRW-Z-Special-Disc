# v0.3.32 diagnostic — PS2 boot test only

This is an experimental startup test for the PS2 black-screen report in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1). It is **not a playable release or a confirmed hardware fix**. The latest regular release remains v0.3.20.

Apply `SRWZ-SP-Diagnostic-v0.3.32-from-original.xdelta` directly to your **unmodified Japanese Special Disc image (SLPS-25920)** using an xdelta3-compatible patcher. Choose a separate output ISO. Do not apply this patch to an English-patched image, CHD, or the main SRW Z game.

1. Install the output separately and confirm OPL or Neutrino launches that copy.
2. Boot fresh using the same settings as the failed test.
3. Report whether it stays black, shows a logo, or reaches the title/menu, and which loader/version and storage method you used.
4. **Stop at the title/menu. Do not enter Library, start gameplay, or save.** Missing or malformed text is possible.

This variant restores the original shared font routines while retaining the other English changes and matching Library indexes. It helps narrow down the startup failure; hardware testing is still pending.

Source image size: **3,791,781,888 bytes**.

Source SHA-256:
`c3bd8c1af4e411e5ab2ae2d4be877170b6ab1ea9b51fa62bc0b91a51ba1a2952`

Expected output SHA-256:
`3c11d2aa5a46452f99e6189f2d522b04f42d73c9251c5244ed381bff6d960e00`

The attached patch contains changes only; no disc image is included. This is an asset-only diagnostic distribution. Its tag points to the published source baseline, not a complete source snapshot of the local diagnostic build.

Verification: the patch reconstructed the complete 3,791,781,888-byte output with the expected SHA-256. All 795 Library records passed structural checks, which does not establish runtime or hardware safety.

Patch size: **45,596,395 bytes**. Patch SHA-256:
`2cce277cb7eb061f176f745d2a1a712453e7de3ff0a34ff268258a02514f5051`
