# v0.3.54 hardware test — startup placeholder repair

Super Robot Wars Z Special Disc (PS2, Japanese SLPS-25920), English hardware-test candidate. This build repairs a concrete startup fault and restores the full English build for the final console test. Hardware acceptance is pending.

## Apply

Use manual xdelta patching for this prerelease; it is not an Automatic catalog update. Choose one route:

| Platform | Edition | Required input | Patch |
| --- | --- | --- | --- |
| PS2 | Japanese Special Disc SLPS-25920 | Original unmodified logical DVD image | `SRWZ-SP-Diagnostic-v0.3.54-from-original.xdelta` |
| PS2 | Special Disc diagnostic | Exact v0.3.53 ISO | `SRWZ-SP-Diagnostic-v0.3.53-to-v0.3.54.xdelta` |

Create a separate output ISO with an xdelta3-compatible patcher. Do not apply these patches to another English version, a CHD container, or the main SRW Z game. Both routes produce the same image.

```sh
xdelta3 -d -s "Special Disc (Japan).iso" "SRWZ-SP-Diagnostic-v0.3.54-from-original.xdelta" "SRW Z Special Disc Hardware Test v0.3.54.iso"
```

Original Japanese input SHA-256:
`c3bd8c1af4e411e5ab2ae2d4be877170b6ab1ea9b51fa62bc0b91a51ba1a2952`

v0.3.53 input SHA-256:
`785820a374b66794e6aa4c62e047bf065464e8a77c8cc0c18786695ea5866a73`

v0.3.54 output SHA-256:
`d6f89d23a7956b56aac16464eb77b8f07bf2475c4f315b7f63c0535758544244`

Input/output size: 3,791,781,888 bytes. Patch hashes are in `SHA256SUMS.txt`.

## What changed since v0.3.53

The game searches four memory-card messages for native full-width-nine placeholders and replaces them with the required save sizes. Translation had changed those bytes into display glyphs. The search then returned null, and the unchanged startup routine tried to write there.

v0.3.54 preserves all four native placeholder sequences. Only 20 executable bytes differ from full-English v0.3.29. This candidate includes its complete translation support, font hooks, matching Library tables, cumulative UI fixes and corrected ELF packaging. It replaces the intentionally stripped isolation build used in v0.3.53.

The translation builder also preserves these tokens in future builds and rejects missing or ambiguous placeholders.

## Validation and testing status

Four regression tests pass. Execution of the actual MIPS formatter/search/copy instructions reproduces the null-destination failure in v0.3.53 and v0.3.29; the repaired build completes all four substitutions and changes only the intended message spans. Fixing only the first message still fails at the next message, so all four are repaired.

All 795 Library records, seven reference records and ten narration records pass strict decode checks. The 201 map records pass extent/header checks; five ELF loader models pass. These checks do not certify PS2 hardware compatibility or a complete playthrough.

Both xdelta routes were applied to their exact source images and reconstructed the same target SHA-256 and size. A PCSX2 v1.7.4005 cold boot with both memory cards disabled reached the English no-card prompt and displayed the correct **276 KB** capacity. Menu navigation and Library entry/exit were not verified in that emulator session.

For the final hardware test, cold boot the new ISO with the same loader/storage/settings and memory-card configuration. Confirm the loader launches the new copy. Report whether it reaches the title/menu. If it does and you have time, try the previously freezing Library/glossary entry and backing out; no further testing commitment is expected. Other translation, rendering or gameplay issues may remain.

This remains a prerelease. The latest regular release stays v0.3.20. The tag points to the published source baseline, not a complete snapshot of the local diagnostic source.

## Translation and acknowledgements

Thank you to riohcx for the hardware reports that isolated this bug, and to the SRW-Z, srwz-zh and Retro Trans tools projects credited in the repository. Translation uses AI assistance and still needs human editing/playtesting. Only patches are distributed; no game image or original script dump is included.

Please report the final result in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1). The repository’s [Community Discord invite](https://discord.gg/MssepShjmB) previously reported expired; the issue remains available for feedback.
