# v0.3.33 diagnostic — PS2 boot test only

This follows the reported v0.3.32 black screen in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7297936317). **This is a diagnostic, not a playable release or a confirmed hardware fix.**

## First test: v0.3.33

Choose exactly one route:

- **From the unmodified Japanese Special Disc (SLPS-25920):** use `SRWZ-SP-Diagnostic-v0.3.33-from-original.xdelta`.
- **From diagnostic v0.3.32:** use `SRWZ-SP-Diagnostic-v0.3.32-to-v0.3.33.xdelta`.

Apply with an xdelta3-compatible patcher to a disc image, creating a separate output ISO. Do not patch a CHD, the main SRW Z game, or another English version. Both routes produce the same v0.3.33 image.

Boot fresh using the same loader/settings and storage as the failed v0.3.32 test. Confirm the loader launches the new installation. Report whether it stays black, shows a logo, or reaches the title/menu.

**Stop at the title/menu. Do not enter Library, start gameplay, or save.** Text may be missing or malformed.

This variant restores the remaining 134 instruction words in the main-code scan region while retaining the heap reservation and translated data tables. All 795 Library records pass structural checks, but that does not establish runtime safety.

## Control test if v0.3.33 stays black

Apply `SRWZ-SP-Diagnostic-v0.3.31-from-original.xdelta` to the **unmodified Japanese disc image**, creating a separate v0.3.31 output. This is not an upgrade for v0.3.32 or v0.3.33.

Use the same setup and boot-only procedure. v0.3.31 previously booted on another reported OPL/internal-drive setup, but we need a same-setup comparison here. Its Library indexes deliberately do not match the translated archives, and a Library freeze has been reported. **Do not open Library or use it for gameplay/saving.**

Please report each version's result separately. If v0.3.33 boots, the control test is unnecessary.

## Source checks

v0.3.33 output SHA-256 (verified by full-image readback and reconstruction from both patches):
`009dedbaaa8c1d805721ff17d2865cbbaea9bbaf9e6a69f71bf8df20382acb22`

Original Japanese image SHA-256:
`c3bd8c1af4e411e5ab2ae2d4be877170b6ab1ea9b51fa62bc0b91a51ba1a2952`

v0.3.32 input image SHA-256:
`3c11d2aa5a46452f99e6189f2d522b04f42d73c9251c5244ed381bff6d960e00`

v0.3.31 control output SHA-256:
`94f7a63cd80b33ab96239e5d3b9eaf9b76af348d5cecd643802c794328c0b49d`

Each input/output image is 3,791,781,888 bytes. See the attached checksums for patch-file hashes.

All three patches passed complete reconstruction against their respective target image hashes. The v0.3.31 control is unchanged from the earlier diagnostic.

This is an asset-only diagnostic prerelease. Its tag points to the published source baseline, not a complete source snapshot of the local diagnostic build. No disc images are included. The latest regular release remains v0.3.20.
