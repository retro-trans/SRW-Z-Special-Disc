# v0.3.36 diagnostic — PS2 boot test only

v0.3.34 reached the title menu, but adding back the UI data group in v0.3.35 brought back the black screen. This test starts from the booting v0.3.34 executable and adds only 277 relocated UI text references. It leaves the other 10,310 UI-group words at their v0.3.34 values to narrow down the failure.

**This is a startup diagnostic, not a playable release or a confirmed hardware fix.**

Choose one patch matching your input:

- **Unmodified Japanese Special Disc (SLPS-25920):** `SRWZ-SP-Diagnostic-v0.3.36-from-original.xdelta`.
- **Diagnostic v0.3.35:** `SRWZ-SP-Diagnostic-v0.3.35-to-v0.3.36.xdelta`.

Use an xdelta3-compatible patcher and create a separate output ISO. Do not apply these patches to v0.3.34, another English version, a CHD, or the main SRW Z game. Both routes produce the same v0.3.36 image.

Boot fresh with the same loader/storage/settings used for the v0.3.34 and v0.3.35 comparison. Confirm the loader launches the new copy. Report whether it stays black, shows a logo, or reaches the title/menu.

**Stop at the title/menu. Do not select story, enter Library, start gameplay, or save.** Missing or malformed text remains possible. The earlier story-menu freeze is not claimed fixed.

Local checks validate every selected pointer's source binding and text target, unchanged protected data, and archive structure. These checks do not establish hardware compatibility.

Original Japanese input SHA-256:
`c3bd8c1af4e411e5ab2ae2d4be877170b6ab1ea9b51fa62bc0b91a51ba1a2952`

v0.3.35 input SHA-256:
`4b2922455235e96bb7eefd1c1ffcd61194238f72db9af52d04788aaa7ac5b45e`

Input and output image size: 3,791,781,888 bytes. Patch-file hashes are in the attached checksums.

This is an asset-only diagnostic prerelease. Its tag points to the published source baseline, not a complete source snapshot of the local diagnostic build. No disc images are included. The latest regular release remains v0.3.20.

Expected v0.3.36 output SHA-256:
`b79a8dba574b1e9ba6d790fcf85962f9db5407733340484692ac947c73c22ee3`

Complete image readback and reconstruction from both patches passed with this hash. Hardware testing is pending.
