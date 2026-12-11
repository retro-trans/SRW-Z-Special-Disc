# v0.3.44 diagnostic — PS2 boot test only

v0.3.43 reached the title/menu. This test checks the other 130 complete UI fields from failing v0.3.42, restoring v0.3.43's first 130 fields to their original values. No field is split.

**This is a startup diagnostic, not a playable release or a confirmed hardware fix.**

Choose one patch matching your input:

- **Unmodified Japanese Special Disc (SLPS-25920):** `SRWZ-SP-Diagnostic-v0.3.44-from-original.xdelta`.
- **Diagnostic v0.3.43:** `SRWZ-SP-Diagnostic-v0.3.43-to-v0.3.44.xdelta`.

Use an xdelta3-compatible patcher and create a separate output ISO. These patches are not for v0.3.42, another English version, a CHD, or the main SRW Z game. Both routes produce the same v0.3.44 image.

Boot fresh with the same loader/storage/settings as the previous comparison. Confirm the loader launches the new copy. Report black screen, logo or title/menu.

**Stop at the title/menu. Do not select story, enter Library, start gameplay, or save.** Text may be missing or malformed. Earlier freezes remain unresolved.

Local checks verify source bindings, complete field boundaries, the exact complementary split, protected data and archive structure. These checks do not establish hardware compatibility.

Original Japanese input SHA-256:
`c3bd8c1af4e411e5ab2ae2d4be877170b6ab1ea9b51fa62bc0b91a51ba1a2952`

v0.3.43 input SHA-256:
`56abaa004982917246af728b5360113a39272c93dcbcb0bfda34443ff151544d`

Input/output image size: 3,791,781,888 bytes. Patch hashes are in the attached checksums.

This is an asset-only diagnostic prerelease. Its tag points to the published source baseline, not a complete source snapshot of the local diagnostic build. No disc images are included. The latest regular release remains v0.3.20.

Expected v0.3.44 output SHA-256:
`3dc674c2b0ed1b2ab60f7b8fd8ddc903f5b21e4d8397792050b045db992c55d4`

Complete image readback and reconstruction from both patches passed with this hash. Hardware testing is pending.
