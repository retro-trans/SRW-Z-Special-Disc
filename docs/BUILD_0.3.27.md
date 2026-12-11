# v0.3.27 — Library header alignment

Local test candidate based on v0.3.26. No public release is created.

The shared library heading renderer measured byte counts against a reference title and multiplied by the Japanese fixed glyph size. With English labels, this placed Robot Library against the left tip of the title bar. The replacement measures actual English advances from the installed font map and preserves the native center at screen x=114 on the 640-pixel canvas.

| Heading | Width | New left edge |
| --- | ---: | ---: |
| Robot Library | 129 | 49 |
| Characters | 98 | 65 |
| Glossary | 78 | 75 |

The 72-byte calculation at executable VA `0x21717C..0x2171C4` is replaced in place, without a new code cave or global font hook. Heading identities, format data and width-map hashes are guarded. The original font size, vertical position, palette and alpha handling remain. No artwork, dialogue or encyclopedia descriptions change.

`tools/test_library_header_layout.py` executes the replacement and native format accessor for all three headings with opacity values 64, 128 and 255. It checks positions, renderer inputs, untouched registers and memory, idempotence and preimage rejection.

Build: `python tools/build_library_header_layout.py --write --patch` in the project's Python environment. The builder checks the base ISO hash, ISO/runtime member agreement, whole-disc changes and clean-disc patch reconstruction. Output hashes are recorded in `work/output/SRW Z Special Disc English v0.3.27.json`.

In-game visual verification remains pending. Reapply `library_header_layout.apply` after English menu strings and the font runtime when rebuilding from earlier components.

Completed verification: machine-code tests, whole-disc comparison and clean-disc patch reconstruction passed.

- ISO SHA-256: `27da8a8a83e0cf62f44f03d3246808f1874f908205d84f5d4d9a191cf00a2773`
- Patch SHA-256: `e73228866627a309d02379aa5a8e0de02d19b03edaf678dd3a48171b229906e7`
