# v0.3.37 diagnostic — PS2 boot test only

v0.3.36 reached the title/menu when testing only the 277 relocated UI text references. This test checks the other side: the remaining 10,310 UI data words, while keeping those 277 references at their original values. It will help distinguish a fault in that data from an interaction between the two groups.

**This is a startup diagnostic, not a playable release or a confirmed hardware fix.**

Choose one patch matching your input:

- **Unmodified Japanese Special Disc (SLPS-25920):** `SRWZ-SP-Diagnostic-v0.3.37-from-original.xdelta`.
- **Diagnostic v0.3.36:** `SRWZ-SP-Diagnostic-v0.3.36-to-v0.3.37.xdelta`.

Use an xdelta3-compatible patcher and create a separate output ISO. Do not apply these patches to v0.3.35, another English version, a CHD, or the main SRW Z game. Both routes produce the same v0.3.37 image.

Boot fresh with the same loader/storage/settings as the previous comparison. Confirm the loader launches the new copy. Report whether it stays black, shows a logo, or reaches the title/menu.

**Stop at the title/menu. Do not select story, enter Library, start gameplay, or save.** Missing or malformed text remains possible. The earlier freezes are not claimed fixed.

Local checks verify the exact split between the two groups, text-reference bindings, protected data and archive structure. These checks do not establish hardware compatibility.

Original Japanese input SHA-256:
`c3bd8c1af4e411e5ab2ae2d4be877170b6ab1ea9b51fa62bc0b91a51ba1a2952`

v0.3.36 input SHA-256:
`b79a8dba574b1e9ba6d790fcf85962f9db5407733340484692ac947c73c22ee3`

Input and output image size: 3,791,781,888 bytes. Patch-file hashes are in the attached checksums.

This is an asset-only diagnostic prerelease. Its tag points to the published source baseline, not a complete source snapshot of the local diagnostic build. No disc images are included. The latest regular release remains v0.3.20.

Expected v0.3.37 output SHA-256:
`8f5f53a849357b92049f1feb438907ed24e8bddba969b12c0d15f7bb5ef450c1`

Complete image readback and reconstruction from both patches passed with this hash. Hardware testing is pending.
