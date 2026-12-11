# v0.3.39 diagnostic — PS2 boot test only

v0.3.38 reached the title/menu when testing the small group of compact labels, layout data and other UI edits. This test checks the other side: 2,078 translated text fields, while keeping those 169 other changed words at their original values. It will help distinguish a problem within the text fields from an interaction between the two groups.

**This is a startup diagnostic, not a playable release or a confirmed hardware fix.**

Choose one patch matching your input:

- **Unmodified Japanese Special Disc (SLPS-25920):** `SRWZ-SP-Diagnostic-v0.3.39-from-original.xdelta`.
- **Diagnostic v0.3.38:** `SRWZ-SP-Diagnostic-v0.3.38-to-v0.3.39.xdelta`.

Use an xdelta3-compatible patcher and create a separate output ISO. Do not apply these patches to v0.3.37, another English version, a CHD, or the main SRW Z game. Both routes produce the same v0.3.39 image.

Boot fresh with the same loader/storage/settings as the previous comparison. Confirm the loader launches the new copy. Report whether it stays black, shows a logo, or reaches the title/menu.

**Stop at the title/menu. Do not select story, enter Library, start gameplay, or save.** Missing or malformed text remains possible. The earlier freezes are not claimed fixed.

Local checks verify text-field source bindings, the exact data split, unchanged protected data and archive structure. These checks do not establish hardware compatibility.

Original Japanese input SHA-256:
`c3bd8c1af4e411e5ab2ae2d4be877170b6ab1ea9b51fa62bc0b91a51ba1a2952`

v0.3.38 input SHA-256:
`5013bc0ea6eae3a0e5737df59ecbd0904efe824b9ccb79c793c75397918753cd`

Input and output image size: 3,791,781,888 bytes. Patch-file hashes are in the attached checksums.

This is an asset-only diagnostic prerelease. Its tag points to the published source baseline, not a complete source snapshot of the local diagnostic build. No disc images are included. The latest regular release remains v0.3.20.

Expected v0.3.39 output SHA-256:
`1e3dbe77b3670b5b30cca6ecddac8afadcc83073a163554a8bff3a3ed9748e6d`

Complete image readback and reconstruction from both patches passed with this hash. Hardware testing is pending.
