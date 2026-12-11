# v0.3.33 — native-code boot diagnostic

Date: 2026-12-01. Startup isolation only; not a playable release or confirmed hardware fix.

Published as [diagnostic-v0.3.33](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/tag/diagnostic-v0.3.33) and shared in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7298396632). All five uploaded assets passed size and SHA-256 verification. The asset-only prerelease tag points to published baseline commit `b2bf43001456ee1c11b6f66b077cd0b9b83b239b`; local diagnostic source changes were not committed or published as a reconstruction kit.

## Evidence and question

Subsequent result: [the tester's comparison](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7301540495) reports v0.3.33 still black at load, but v0.3.31 loads and then freezes on story-menu selection. This supplies the previously missing same-setup startup control. The 18,550 changed main-data words are the next isolation target; see `BUILD_0.3.34.md`. This result does not establish a cause for the later story-menu freeze.

[Issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7297936317) reports that v0.3.32 remains black at startup using OPL 1.2.0, Neutrino 1.8.0 and Riptopl 1.0 with USB/exFAT HDD, while the unpatched Japanese game runs. Restoring the shared font routines alone did not resolve startup.

Before this test, an earlier report had v0.3.31 booting on OPL/internal drive, but there was no confirmed control on the issue reporter's same console and loader settings. The subsequent comparison above now provides that missing evidence.

This test separates the remaining main-code edits from the translated executable data tables. Compared with v0.3.32, it restores 134 words in file-offset window `0x980..0x34E000`, the established conservative instruction-scan window used by `reuse_system_text.py`. The actual restored words span `0xD6A2C..0x33D5F8`; no bytes in the gap from `0x33D5FC` to `0x34E000` differ. Both heap setup instructions remain English, along with the kernel break word at `0x34F0B4`.

The resulting scan window matches v0.3.31 byte for byte. ELF metadata, all bytes at/after `0x34E000`, the translated Library indexes, the added English segment and its heap reservation remain identical to v0.3.32. Only the executable payload changes on disc; file locations, directories, SYSTEM.CNF, VMAP.DAT and external data remain unchanged. This restores UI pointer-construction and layout edits as well as hooks; it is not a single-instruction fix or a guarantee that every English function is unreachable through retained data.

All 330 robot, 413 character and 52 glossary records pass strict decoding using the preserved English tables. The native runtime may still mishandle English text, so this does not establish Library or gameplay safety.

## Test

Use either the original-Japanese-disc patch on a clean SLPS-25920 image, or the v0.3.32-to-v0.3.33 upgrade on the exact diagnostic v0.3.32 image. Create a separate output and verify its hash. Boot fresh on the same setup that failed with v0.3.32.

Report whether it stays black, shows a logo or reaches the title/menu. **Stop at the title/menu; do not enter Library, start gameplay or save.** Text can be missing or malformed.

- If v0.3.33 boots where v0.3.32 fails, this restoration group changes the outcome. Subdivide the 134 restored words next; it does not prove one specific hook is responsible.
- If it remains black, check v0.3.31 on this same setup before attributing the failure to translated tables. If that control boots, the retained main-payload data becomes the next isolation target. If it fails too, the earlier boot evidence does not transfer to this setup.

## Verification

Builder: `python -B tools/build_native_code_diagnostic.py`; add `--write` to generate the image plus original-disc and v0.3.32 upgrade xdelta routes. The plan pins all three executable inputs, checks the exact 134-word inventory and v0.3.31 code equality, preserves ELF metadata and translated data, validates the Library records and runs the existing loader model at five buffer sizes. These checks do not emulate a physical console.

Writing also verifies the complete source image, target readback and exact reconstruction from each xdelta. Artifact identities and completed results are recorded below. The subsequent hardware test still failed at startup, as recorded above.

Completed: full-image readback, all 795 Library checks, unchanged file maps and both xdelta reconstruction routes passed. The target is 3,791,781,888 bytes.

- v0.3.33 ISO SHA-256: `009dedbaaa8c1d805721ff17d2865cbbaea9bbaf9e6a69f71bf8df20382acb22`.
- Executable SHA-256: `b53271e71d3ef87074afc9f06b7f08689fc3ad3296dac218dac095e298300e6e`.
- Original-disc patch: 45,596,290 bytes; SHA-256 `37f52763e2ac2ce222daddc82675a92b0728de30441952098f6049b0b5c9b34e`.
- v0.3.32 upgrade patch: 14,014 bytes; SHA-256 `c45858b2cc9a2e41366100aef2fc14a65dc59bf2855217efd2a87109b325bfd1`.

`tools/build_original_0331.py` packages the unchanged v0.3.31 image as an original-disc control route. If v0.3.33 remains black, that control establishes whether the earlier startup result transfers to this tester's setup. It deliberately retains the known incompatible Library indexes and must only be used for the startup test.

The control route passed full reconstruction against the pinned v0.3.31 SHA-256 `94f7a63cd80b33ab96239e5d3b9eaf9b76af348d5cecd643802c794328c0b49d`. Its patch is 45,597,942 bytes, SHA-256 `c2c4aa6f4886d19f973531a8d464586905ec60ac2625cbaeba204a63fba870e9`.
