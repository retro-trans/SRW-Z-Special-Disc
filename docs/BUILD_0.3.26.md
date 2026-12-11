# v0.3.26 — Lowen encyclopedia corrections

Local test candidate based on v0.3.25. No public release is created.

The reported Chaos Leo owner now reads **Captain Lowen General**. Six fields were corrected: RT/319 and RT/320 DSCR/DSC2, and PT/410 DSCR/DSC2. References to his fighting spirit, combat data and friendship with Schlan also use Lowen. The unrelated Gravion character Raven is preserved.

The English source files and native-gated local spelling glossary carry the corrections forward. The public `lowen_library.json` contains English replacements and source/preimage hashes, without original descriptions. Text is wrapped using the existing encyclopedia pixel widths.

Build with `python tools/build_lowen_library.py --write --patch` in the project's Python environment. The builder requires the exact v0.3.25 input and checks archive field identities, compression roundtrips, all 795 record boundaries, executable changes, ISO/runtime member agreement, whole-disc changes, and clean-disc xdelta reconstruction. All earlier fixes are retained.

Outputs are under `work/output/SRW Z Special Disc English v0.3.26.*`; the JSON receipt records final hashes and verification results. In-game visual verification remains pending.

Completed checks: all 795 records passed, whole-disc changes matched the planned writes, and the clean-disc patch reconstructed an identical ISO.

- ISO SHA-256: `2f901130b1dbc254f7a62a8632e2cc5c50de1aa28d97f3076345884ed52a374f`
- Patch SHA-256: `896d1cd2ffdb7e26a0876aa906398886b679e793b52bbcbde683adba1311a99b`
