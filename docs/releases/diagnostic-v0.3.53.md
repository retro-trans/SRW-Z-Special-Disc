# v0.3.53 diagnostic — PS2 boot test only

Super Robot Wars Z Special Disc (PS2, Japan SLPS-25920), English startup diagnostic.

v0.3.52 black-screened. This test retains only the translated no-memory-card message from its four-field group. The three equipment names return to their original values. No field is split.

**This is a startup diagnostic, not a playable release or a confirmed hardware fix.**

## Apply

This diagnostic uses manual xdelta patching and is not an Automatic catalog update. Choose one patch matching your input:

- **Unmodified Japanese Special Disc (SLPS-25920):** `SRWZ-SP-Diagnostic-v0.3.53-from-original.xdelta`.
- **Diagnostic v0.3.52:** `SRWZ-SP-Diagnostic-v0.3.52-to-v0.3.53.xdelta`.

Use an xdelta3-compatible patcher and create a separate output ISO. These patches are not for v0.3.51, another English version, a CHD, or the main SRW Z game. Both routes produce the same v0.3.53 image.

Original-disc example:

```sh
xdelta3 -d -s "Special Disc (Japan).iso" "SRWZ-SP-Diagnostic-v0.3.53-from-original.xdelta" "SRW Z Special Disc Diagnostic v0.3.53.iso"
```

## What changed since v0.3.52

Only the translated no-memory-card message remains from the failing four-field group. Sword Silhouette, Blast Silhouette and Shiranui use their original text. Only 174 bytes differ from the booting v0.3.34 control.

## Validation and testing status

Boot fresh with the same loader/storage/settings and memory-card configuration. Confirm the loader launches the new copy. Report black screen, logo or title/menu.

**Stop at the title/menu. Do not select story, enter Library, start gameplay, or save.** Text may be missing or malformed. Earlier freezes remain unresolved.

Both patches passed complete reconstruction and produce the identical 3,791,781,888-byte image. Output SHA-256:
`785820a374b66794e6aa4c62e047bf065464e8a77c8cc0c18786695ea5866a73`

Local checks verify source bindings, complete field boundaries, the exact data selection, protected data and archive structure. These checks do not establish hardware compatibility.

Original Japanese input SHA-256:
`c3bd8c1af4e411e5ab2ae2d4be877170b6ab1ea9b51fa62bc0b91a51ba1a2952`

v0.3.52 input SHA-256:
`d6bc52f8c31424847ad8e288915a718ff7943c2373b646c01ced33d908044545`

Input/output image size: 3,791,781,888 bytes. Patch hashes are in the attached checksums.

This is an asset-only diagnostic prerelease. Its tag points to the published source baseline, not a complete source snapshot of the local diagnostic build. No disc images are included. The latest regular release remains v0.3.20.

## Translation and acknowledgements

This project uses AI-assisted translation and review. Thanks to riohcx for the hardware reports, and to the SRW-Z, srwz-zh and Retro Trans tools projects credited in the repository. Patches only; no game image or original script dump is distributed.

Please report the startup result in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1). The project’s [Community Discord link](https://discord.gg/MssepShjmB) currently reports an expired invite; use the issue for feedback.
