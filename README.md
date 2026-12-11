# Super Robot Wars Z Special Disc — English Translation

An unofficial English translation patch for **Super Robot Taisen Z Special Disc** on PlayStation 2. This is the Japanese **SLPS-25920** Special Disc, a separate game from [Super Robot Wars Z](https://github.com/retro-trans/SRW-Z).

**Latest: v0.9.0 — PS2 hardware compatibility and cumulative fixes.** The exact image tested as v0.3.54 now boots on real PS2 hardware, with Library, Theater, Battle Viewer, story/Extra Stage, Link Data, save/load and battle animations reported working. Includes all prior English translation content. A complete playthrough and broader human editing remain outstanding.

[Download the release](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/latest) · [Changelog](CHANGELOG.md) · [Report an issue](https://github.com/retro-trans/SRW-Z-Special-Disc/issues) · [Community Discord](https://discord.gg/nZBZfTDfCP)

## Play / apply the patch

### Retro Trans Automatic

Use the [Retro Trans patching app](https://github.com/retro-trans/retro-trans-tools/releases/latest). Refresh the catalog, select your clean Japanese Special Disc or exact public v0.3.20 image, choose **0.9.0 / Latest**, and patch to a new output ISO. Automatic verifies the source and output hashes. The release supports logical ISO/BIN input and the tested standalone single MODE1/2048-track CHD container; a CHD is extracted and its logical image verified before patching.

### Manual patching

Apply the matching xdelta using [Delta Patcher](https://github.com/marco-calautti/DeltaPatcher) or xdelta3. Extract CHD containers before manual patching.

| Your image | Patch |
| --- | --- |
| Original Japanese Special Disc, SLPS-25920 | `SRWZ-SP-English-v0.9.0.xdelta` |
| Exact public English v0.3.20 | `SRWZ-SP-English-v0.3.20-to-v0.9.0.xdelta` |
| Diagnostic v0.3.54 | Already identical to v0.9.0; no patch needed |

```sh
xdelta3 -d -s "Special Disc (Japan).iso" "SRWZ-SP-English-v0.9.0.xdelta" "SRW Z Special Disc English v0.9.0.iso"
```

For an upgrade, substitute the exact v0.3.20 ISO and its matching upgrade patch. Both routes produce the same output. Earlier public releases can first use their existing upgrade to v0.3.20; no new direct patch from those versions is included here.

| Image | Identity |
| --- | --- |
| Edition | Japan, SLPS-25920 / executable SLPS_259.20 |
| Logical source/output size | 3,791,781,888 bytes (2048-byte sectors) |
| Original SHA-256 | `c3bd8c1af4e411e5ab2ae2d4be877170b6ab1ea9b51fa62bc0b91a51ba1a2952` |
| v0.3.20 source SHA-256 | `414c0228a9bf23caeeb697aacda6cf69a9bfc95d2fb88dc6ab0a2b31309053f6` |
| v0.9.0 output SHA-256 | `d6f89d23a7956b56aac16464eb77b8f07bf2475c4f315b7f63c0535758544244` |

The output is byte-identical to diagnostic v0.3.54. Keep your original image. These patches are for Special Disc, not the main SRW Z. No game image, BIOS or original script dump is distributed.

The release includes `BUILD-MANIFEST.json`, `VALIDATION.json`, `SHA256SUMS.txt`, both patches, and versioned README/changelog files. Cold boot the new image; emulator save states may retain older code and text. Hardware save/load and Link Data were reported working; this does not certify every historical save or emulator state.

## Translation coverage

| Area | Included in v0.9.0 |
| --- | --- |
| Story | All 45 story chunks: 7,511 dialogue rows, 71 scene captions, and the chunk-66 demo scene |
| Library | 330 robots, 413 characters and 52 glossary entries; 4,995 translated fields |
| Menu and names | Thousands of pilot, mech, weapon, menu and executable UI fields, with the additional label/name fixes listed below |
| Strategy Q&A | 102 pages and 264 chapter/keyword fields |
| Scenario Chart | 131 titles and summaries, 128 episode labels and five control hints |
| Mission conditions | 60 distinct victory, defeat and Challenge texts at 114 occurrences across 39 modules |
| Graphics | Front-end and Library buttons, 13 globe locations, 21 episode titles, intermission/Bazaar artwork and squad confirmation tiles |
| Battle captions | All 25,521 player-facing indexed identities at 58,880 occurrences; 4,297 Battle Theater speaker-name cells |
| Post-save dialogue | All 57 scenes: 296 unique messages at 379 references |
| Other text | Data Link, episode introductions, Challenge briefings, ten narration/journal entries, and 65 of 66 save summaries |

Since v0.3.20, this release fixes startup save-size placeholders and ELF packaging, Shurouga/Library record boundaries, Back Log scrolling, Bazaar purchase popup overlap, duplicate Special Disc subtitle lettering and Library heading alignment. It adds Supreme, Combo, Ignore Size/Pierce, Noir 7 and Arid labels, restores the original large Japanese Bazaar heading above the English subtitle, and corrects Buran Blutarch, Schlan, Lowen, Jie and Lancerow Darwell. Garrod's reported dialogue and phase-end prompts receive layout fixes.

## Known limitations and testing

- **Tested on real PS2 hardware:** [the final report](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7624752241) covers boot, Library, Theater, Battle Viewer, Extra Stage/story mode, Link Data, save/load and battle animations. A full playthrough is still pending. Cold boot the new ISO rather than restoring an old emulator state, which can retain old executable code and text.
- Remaining work includes one save summary, unbound battle/archive text, remaining artwork, and broader editorial review. The indexed battle-caption set is complete; 382 internal production-note records are deliberately suppressed by the game.
- Most newly added battle English reuses exact source-matched SRW-Z translations; it has not received a fresh line-by-line proofreading pass. The same editorial limitation applies to inherited Library prose.
- 334 internal story labels that may serve as lookup keys and hidden `???` condition identities remain native deliberately.
- Binary reconstruction verifies bytes, not playability. Please report the build, mode/episode, steps and a screenshot for translation, clipping or crash issues.

See [v0.9.0 release evidence](docs/BUILD_0.9.0.md), [startup repair evidence](docs/BUILD_0.3.54.md), [battle coverage](docs/BUILD_0.3.15.md), [post-save scenes](docs/BUILD_0.3.6.md), [story implementation](docs/STORY_BUILD.md), [non-story base](docs/BUILD_0.2.24.md) and the [scope ledger](docs/TRANSLATION_SCOPE.md). Older build notes describe their own versions. Story translation was added in v0.3.0 and is retained in this cumulative update.

## Source and contributions

The repository contains translation tools, research, and [English-only review exports](work/translation/en/public). Original dialogue, encyclopedia and battle-caption source corpora, extracted archives, local caches, screenshots and disc images are excluded. Public exports retain stable IDs and selected source hashes without original text.

This is **not a turnkey rebuild kit**: historical builders require privately generated extraction inventories, reviewed inputs and donor assets from a matching local main-game workspace. Read [tools/README.md](tools/README.md) and [publication instructions](docs/PUBLISHING.md) before using them. Release patches are the supported way to play.

Translation corrections and reproducible bug reports are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Please do not attach game images or original script dumps to issues or pull requests.

## Credits

- [retro-trans/SRW-Z](https://github.com/retro-trans/SRW-Z): English terminology, font/runtime work, reusable menu artwork and format libraries.
- [dyzz/srwz-zh](https://github.com/dyzz/srwz-zh): Special Disc archive and text-format research.
- [retro-trans/retro-trans-tools](https://github.com/retro-trans/retro-trans-tools): patch packaging, validation and automatic patch selection.

See [third-party notices](THIRD_PARTY_NOTICES.md). This is a fan project, unaffiliated with the game's publishers or rights holders. Game content remains the property of its respective owners.
