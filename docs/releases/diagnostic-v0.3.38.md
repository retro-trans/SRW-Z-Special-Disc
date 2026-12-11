# v0.3.38 diagnostic — PS2 boot test only

v0.3.37 black-screened on boot. This test reduces its 10,310-word UI data group to 169 changed words by restoring 2,078 translated text fields. The remaining group contains compact labels, layout data and other UI edits. This narrows the test further; the exact cause remains unconfirmed.

**This is a startup diagnostic, not a playable release or a confirmed hardware fix.**

Choose one patch matching your input:

- **Unmodified Japanese Special Disc (SLPS-25920):** `SRWZ-SP-Diagnostic-v0.3.38-from-original.xdelta`.
- **Diagnostic v0.3.37:** `SRWZ-SP-Diagnostic-v0.3.37-to-v0.3.38.xdelta`.

Use an xdelta3-compatible patcher and create a separate output ISO. Do not apply these patches to v0.3.36, another English version, a CHD, or the main SRW Z game. Both routes produce the same v0.3.38 image.

Boot fresh with the same loader/storage/settings as the previous comparison. Confirm the loader launches the new copy. Report whether it stays black, shows a logo, or reaches the title/menu.

**Stop at the title/menu. Do not select story, enter Library, start gameplay, or save.** Missing or malformed text remains possible. The earlier freezes are not claimed fixed.

Local checks verify text-field source bindings, the exact data split, unchanged protected data and archive structure. These checks do not establish hardware compatibility.

Original Japanese input SHA-256:
`c3bd8c1af4e411e5ab2ae2d4be877170b6ab1ea9b51fa62bc0b91a51ba1a2952`

v0.3.37 input SHA-256:
`8f5f53a849357b92049f1feb438907ed24e8bddba969b12c0d15f7bb5ef450c1`

Input and output image size: 3,791,781,888 bytes. Patch-file hashes are in the attached checksums.

This is an asset-only diagnostic prerelease. Its tag points to the published source baseline, not a complete source snapshot of the local diagnostic build. No disc images are included. The latest regular release remains v0.3.20.

Expected v0.3.38 output SHA-256:
`5013bc0ea6eae3a0e5737df59ecbd0904efe824b9ccb79c793c75397918753cd`

Complete image readback and reconstruction from both patches passed with this hash. Hardware testing is pending.
