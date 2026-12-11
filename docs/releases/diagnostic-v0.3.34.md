# v0.3.34 diagnostic — PS2 boot test only

The tester confirmed that v0.3.33 stays black while the v0.3.31 control boots on the same setup. This next test starts with the control executable and restores only the tables needed to locate the translated archives. It reduces the executable differences from the control to 1,797 data words.

**This is a startup diagnostic, not a playable release or a confirmed hardware fix.**

Choose one patch matching your input:

- **Unmodified Japanese Special Disc (SLPS-25920):** `SRWZ-SP-Diagnostic-v0.3.34-from-original.xdelta`.
- **Diagnostic v0.3.33:** `SRWZ-SP-Diagnostic-v0.3.33-to-v0.3.34.xdelta`.

Use an xdelta3-compatible patcher and create a separate output ISO. Do not apply either patch to v0.3.31, another English version, a CHD, or the main SRW Z game. Both routes produce the same v0.3.34 image.

Boot fresh with the same loader/storage/settings used for the v0.3.31/v0.3.33 comparison. Confirm the loader launches the new copy. Report whether it stays black, shows a logo, or reaches the title/menu.

**Stop at the title/menu. Do not select story, enter Library, start gameplay, or save.** The reported story-menu freeze in v0.3.31 is not claimed fixed. Missing or malformed text remains possible.

Local checks cover all 795 Library records, seven reference records and ten narration records by strict decoding, plus map record extents/headers. These checks do not establish hardware compatibility.

Original Japanese input SHA-256:
`c3bd8c1af4e411e5ab2ae2d4be877170b6ab1ea9b51fa62bc0b91a51ba1a2952`

v0.3.33 input SHA-256:
`009dedbaaa8c1d805721ff17d2865cbbaea9bbaf9e6a69f71bf8df20382acb22`

Input and output image size: 3,791,781,888 bytes. Patch-file hashes are in the attached checksums.

Expected v0.3.34 output SHA-256:
`8cfac974cc1ad9298cc0c7b01fa9b70e7fad018f2eddb5a6cf34dc5fa04809a2`

Full-image readback and complete reconstruction from both patches passed with this target hash. Hardware testing is pending.

This is an asset-only diagnostic prerelease. Its tag points to the published source baseline, not a complete source snapshot of the local diagnostic build. No disc images are included. The latest regular release remains v0.3.20.
