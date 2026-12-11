# v0.3.30 — original-executable boot diagnostic

Date: 2026-11-16. Local diagnostic, not a public release or a playable translation.

## Reported hardware result

The tester reports that v0.3.30 boots on OPL/internal drive. Their photos show a battle animation with blank dialogue and the glossary screen with missing text; they report a Library freeze. Restoring the original executable at the same boot-file LBA changed the startup outcome. This narrows the black-screen investigation to executable changes and their interactions; relocation to that LBA alone is not sufficient to explain the failure.

The missing text and Library failure are consistent with this deliberately mixed diagnostic: the original executable lacks the English font/conversion support, translated pointer pool and rebuilt Library offset tables. They are not treated as newly discovered regressions in the complete English build. The exact Library freeze was not independently traced.

Next test: v0.3.31 restores the v0.3.29 ELF layout, added English segment and its heap reservation while retaining the native main payload except the three heap-related words. It does not restore English hooks or translated Library tables.

## Confirmed report

The tester uses OPL with an internal drive. The original Japanese Special Disc boots on this setup. The English image gives a black screen at startup, including after the v0.3.20-to-v0.3.29 upgrade. The OPL version and console model are not yet known.

## Controlled change

Starting from the exact verified v0.3.29 image, replace `SLPS_259.20` with the byte-identical Japanese executable (SHA-256 `9c345c4a19e7abd791b00af707fe1f44086da6b1b21b8a4344a5872b307c5101`). Keep the boot file at v0.3.29's LBA 1,836,550; update its directory byte size and zero the unused tail of that existing extent. Do not move the executable back to its original disc location.

All translated data, the boot configuration, runtime file map and other directory entries remain identical to v0.3.29. This tests the executable replacement at the same disc location. It deliberately restores native code, font behavior, heap initialization, pointers, index tables and ELF layout together; it does not isolate any one of those changes.

## Test instructions

1. Apply `SRWZ-SP-Diagnostic-v0.3.29-to-v0.3.30.xdelta` to the exact **v0.3.29 English ISO**, creating a separate output image. Source SHA-256: `0b0efcdb5783f2b2f53c146324d3fd6b1aafd03cbb51fb646b8824911dd99cec`.
2. Install the diagnostic separately on the internal drive, ensuring OPL launches that image rather than the previous installation. Use the same settings as the working Japanese game and failed English build.
3. Boot fresh. Report whether it stays black, shows a logo, or reaches the title/menu. Stop there; do not load gameplay or save using this diagnostic.

Japanese or malformed text is expected: the original executable lacks the English font/runtime and pointer pool. A later crash may be caused by translated-data dependencies on the removed executable changes.

## How to interpret the result

- **Reaches the title/menu:** replacing the executable changed the startup outcome at the same boot-file location. Next isolate executable changes and their interaction with translated assets. This does not identify a specific instruction or prove all translated data is safe.
- **Still black:** does not by itself prove a data-only fault. The restored native executable can be incompatible with translated pointers/indexes, and installation or relocated-file handling remains a possibility. Next compare a clean Japanese control with only its executable relocated, or add an early-entry diagnostic.

## Build and verification

`python tools/build_native_boot_diagnostic.py --write` produces the diagnostic ISO and the v0.3.29 upgrade patch under `work/output`. Without `--write`, it checks the plan without generating outputs.

The builder pins the Japanese executable and complete v0.3.29 input hashes. It hashes the exact planned output while copying, verifies full-image readback, reads back the native executable, checks the preserved directory entries and boot/runtime maps, and applies the xdelta again to verify the complete reconstructed output hash and size. Verification results are recorded beside the ISO. The subsequent console result is recorded above: startup succeeds, with missing text and a reported Library freeze.

Completed checks: full-image readback and patch reconstruction passed. Output remains 3,791,781,888 bytes.

- Diagnostic ISO SHA-256: `3c9b8f15bc74645910f72cbcc27fe2237874de9b26c19b1ed71ee788da986870`.
- Upgrade patch size: 48,813 bytes.
- Upgrade patch SHA-256: `9e605f2b886ad58b4b6411b5ff11c12b2d6d1aa9be385e0e2d246a1461ebfaf2`.
