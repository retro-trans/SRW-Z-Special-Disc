# v0.3.46 diagnostic — PS2 boot test only

v0.3.45 reached the title/menu. This test checks the other 65 complete UI fields from failing v0.3.44, restoring v0.3.45's first 65 fields to their original values. No field is split.

**This is a startup diagnostic, not a playable release or a confirmed hardware fix.**

Choose one patch matching your input:

- **Unmodified Japanese Special Disc (SLPS-25920):** `SRWZ-SP-Diagnostic-v0.3.46-from-original.xdelta`.
- **Diagnostic v0.3.45:** `SRWZ-SP-Diagnostic-v0.3.45-to-v0.3.46.xdelta`.

Use an xdelta3-compatible patcher and create a separate output ISO. These patches are not for v0.3.44, another English version, a CHD, or the main SRW Z game. Both routes produce the same v0.3.46 image.

Boot fresh with the same loader/storage/settings as the previous comparison. Confirm the loader launches the new copy. Report black screen, logo or title/menu.

**Stop at the title/menu. Do not select story, enter Library, start gameplay, or save.** Text may be missing or malformed. Earlier freezes remain unresolved.

Local checks verify source bindings, complete field boundaries, the exact complementary split, protected data and archive structure. These checks do not establish hardware compatibility.

Original Japanese input SHA-256:
`c3bd8c1af4e411e5ab2ae2d4be877170b6ab1ea9b51fa62bc0b91a51ba1a2952`

v0.3.45 input SHA-256:
`e77570c2b7cab417f77d0f4a9ecf318e33cbc9c6690b8458da0bb0a8994e08a4`

Input/output image size: 3,791,781,888 bytes. Patch hashes are in the attached checksums.

This is an asset-only diagnostic prerelease. Its tag points to the published source baseline, not a complete source snapshot of the local diagnostic build. No disc images are included. The latest regular release remains v0.3.20.

Expected v0.3.46 output SHA-256:
`2fbcbb4d569e8fb20713fbcd2297fb7d831302dfdbdb5fab2362c24dd4b102a6`

Complete image readback and reconstruction from both patches passed with this hash. Hardware testing is pending.
