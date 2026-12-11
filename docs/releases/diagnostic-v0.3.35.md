# v0.3.35 diagnostic — PS2 boot test only

v0.3.34 was confirmed to reach the title menu without a black screen. This next test adds back UI-related executable data while keeping the post-save text and its script pointers at the booting v0.3.34 values. It tests 10,587 of the remaining 16,753 data-word differences.

**This is a startup diagnostic, not a playable release or a confirmed hardware fix.**

Choose one patch matching your input:

- **Unmodified Japanese Special Disc (SLPS-25920):** `SRWZ-SP-Diagnostic-v0.3.35-from-original.xdelta`.
- **Diagnostic v0.3.34:** `SRWZ-SP-Diagnostic-v0.3.34-to-v0.3.35.xdelta`.

Use an xdelta3-compatible patcher and create a separate output ISO. Do not apply these patches to v0.3.33, another English version, a CHD, or the main SRW Z game. Both routes produce the same v0.3.35 image.

Boot fresh with the same loader/storage/settings as the successful v0.3.34 test. Confirm the loader launches the new copy. Report whether it stays black, shows a logo, or reaches the title/menu.

**Stop at the title/menu. Do not select story, enter Library, start gameplay, or save.** Missing or malformed text remains possible. The earlier story-menu freeze is not claimed fixed.

Local checks preserve the complete post-save text/script group and its pointer bindings. Archive checks cover 795 Library, seven reference and ten narration records by strict decoding, plus map extents/headers. These checks do not establish hardware compatibility.

Original Japanese input SHA-256:
`c3bd8c1af4e411e5ab2ae2d4be877170b6ab1ea9b51fa62bc0b91a51ba1a2952`

v0.3.34 input SHA-256:
`8cfac974cc1ad9298cc0c7b01fa9b70e7fad018f2eddb5a6cf34dc5fa04809a2`

Input and output image size: 3,791,781,888 bytes. Patch-file hashes are in the attached checksums.

Expected v0.3.35 output SHA-256:
`4b2922455235e96bb7eefd1c1ffcd61194238f72db9af52d04788aaa7ac5b45e`

Complete image readback and reconstruction from both patches passed with this hash. Hardware testing is pending.

This is an asset-only diagnostic prerelease. Its tag points to the published source baseline, not a complete source snapshot of the local diagnostic build. No disc images are included. The latest regular release remains v0.3.20.
