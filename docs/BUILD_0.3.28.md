# v0.3.28 — Jie spelling

Local test candidate based on v0.3.27. No public release is created.

Corrects Jee to Jie in PT/406/DSC2, PT/407/DSC2 and PT/408/DSC2. All three references were verified against the native character identity. The separate Ji Eder name and unrelated wording remain unchanged.

Both English translation sources and the native-gated local spelling glossary carry the correction forward. The public `jie_library.json` stores English replacements and source/preimage hashes, without original descriptions. The existing pixel-width wrapper checks the final layout.

Build: `python tools/build_jie_library.py --write --patch` in the project's Python environment. The shared archive builder preserves unchanged fields and compressed records, verifies all 795 records including terminal offsets, and guards executable table changes. The build checks the exact base image, ISO/runtime agreement, whole-disc changes and clean-disc patch reconstruction.

Outputs: `work/output/SRW Z Special Disc English v0.3.28.*`. Final hashes and verification results are recorded in the JSON receipt. In-game visual verification remains pending.

Completed verification: all 795 records, whole-disc comparison and clean-disc patch reconstruction passed.

- ISO SHA-256: `f21bf9d510d9454ab3e3204deb2ad3834acc6d6b2e7c7476711e2835017f4572`
- Patch SHA-256: `342454541b4fd3b090c0aeda5263b911d169624cb06b00adbce0d907198c9ac7`
