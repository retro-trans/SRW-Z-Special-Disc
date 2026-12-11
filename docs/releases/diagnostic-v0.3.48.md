# v0.3.48 diagnostic — PS2 boot test only

v0.3.47 still black-screened. This test narrows its 33-field group: the first 17 complete fields remain translated, and the other 16 return to their original values. No text field is split.

**This is a startup diagnostic, not a playable release or a confirmed hardware fix.**

Choose one patch matching your input:

- **Unmodified Japanese Special Disc (SLPS-25920):** `SRWZ-SP-Diagnostic-v0.3.48-from-original.xdelta`.
- **Diagnostic v0.3.47:** `SRWZ-SP-Diagnostic-v0.3.47-to-v0.3.48.xdelta`.

Use an xdelta3-compatible patcher and create a separate output ISO. Do not apply these patches to v0.3.46, another English version, a CHD, or the main SRW Z game. Both routes produce the same v0.3.48 image.

Boot fresh with the same loader/storage/settings as the previous comparison. Confirm the loader launches the new copy. Report black screen, logo or title/menu.

**Stop at the title/menu. Do not select story, enter Library, start gameplay, or save.** Text may be missing or malformed. Earlier freezes remain unresolved.

Local checks verify source bindings, complete field boundaries, the exact data split, protected data and archive structure. These checks do not establish hardware compatibility.

Original Japanese input SHA-256:
`c3bd8c1af4e411e5ab2ae2d4be877170b6ab1ea9b51fa62bc0b91a51ba1a2952`

v0.3.47 input SHA-256:
`8a9e0b47a4adb928480b07a8f6d42dd35fc5492d3ae30ee152780b06e5b0b54e`

Input/output image size: 3,791,781,888 bytes. Patch hashes are in the attached checksums.

This is an asset-only diagnostic prerelease. Its tag points to the published source baseline, not a complete source snapshot of the local diagnostic build. No disc images are included. The latest regular release remains v0.3.20.

Expected v0.3.48 output SHA-256:
`c9d59f9a8e22871372ee4baf2776f37dd1b37f1b71c1ca29b3746976f2712ec3`

Complete image readback and reconstruction from both patches passed with this hash. Hardware testing is pending.
