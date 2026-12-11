# v0.3.52 diagnostic — PS2 boot test only

v0.3.51 reached the title/menu. This test checks the other four fields from failing v0.3.50: three equipment names and the no-memory-card message. The checking-memory-card message returns to its original text. No field is split.

**This is a startup diagnostic, not a playable release or a confirmed hardware fix.**

Choose one patch matching your input:

- **Unmodified Japanese Special Disc (SLPS-25920):** `SRWZ-SP-Diagnostic-v0.3.52-from-original.xdelta`.
- **Diagnostic v0.3.51:** `SRWZ-SP-Diagnostic-v0.3.51-to-v0.3.52.xdelta`.

Use an xdelta3-compatible patcher and create a separate output ISO. These patches are not for v0.3.50, another English version, a CHD, or the main SRW Z game. Both routes produce the same v0.3.52 image.

Boot fresh with the same loader/storage/settings and memory-card configuration. Confirm the loader launches the new copy. Report black screen, logo or title/menu.

**Stop at the title/menu. Do not select story, enter Library, start gameplay, or save.** Text may be missing or malformed. Earlier freezes remain unresolved.

Local checks verify source bindings, complete field boundaries, the exact complementary selection, protected data and archive structure. These checks do not establish hardware compatibility.

Original Japanese input SHA-256:
`c3bd8c1af4e411e5ab2ae2d4be877170b6ab1ea9b51fa62bc0b91a51ba1a2952`

v0.3.51 input SHA-256:
`bc6c2f4c96de3ebea069d35ea572ec015fa356721c3a6bd994ec5d60efe4ac79`

Input/output image size: 3,791,781,888 bytes. Patch hashes are in the attached checksums.

This is an asset-only diagnostic prerelease. Its tag points to the published source baseline, not a complete source snapshot of the local diagnostic build. No disc images are included. The latest regular release remains v0.3.20.

Expected v0.3.52 output SHA-256:
`d6bc52f8c31424847ad8e288915a718ff7943c2373b646c01ced33d908044545`

Complete image readback and reconstruction from both patches passed with this hash. Hardware testing is pending.
