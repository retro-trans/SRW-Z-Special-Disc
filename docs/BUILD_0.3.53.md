# v0.3.53 — no-memory-card message boot diagnostic

Date: 2026-12-10. Hardware follow-up: black screen at boot. Startup isolation only.

[Issue #1 reports v0.3.52 black-screens at boot](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7571760474). Its four-field group reproduces the failure without the checking-card message, which booted alone in v0.3.51.

v0.3.53 tests only the no-memory-card message at file offset `0x3AD220`, selected as a startup UI candidate. Sword Silhouette, Blast Silhouette and Shiranui return to their complete native allocations. All earlier exclusions stay native. This selection is a hypothesis, not a confirmed cause.

| Group | File allocations (end exclusive) | Changed words | Changed bytes |
|---|---|---:|---:|
| Retained no-card message | `0x3AD220–0x3AD2D0` | 44 | 174 |
| Restored equipment names | `0x3AD1A0–0x3AD1B4`, `0x3AD1C0–0x3AD1D4`, `0x3AD1D8–0x3AD1E4` | 11 | 42 |

The retained allocation is 176 bytes including its terminator and padding. Only this allocation differs from booting v0.3.34. Code, ELF metadata, heap reservation, added English pool, post-save data, archive tables, boot extent and external assets remain unchanged.

`tools/build_ui_no_card_diagnostic.py` pins the v0.3.52/v0.3.34 executable hashes. It verifies all four source bindings, capacities, terminators, non-overlapping allocations, exact field inventory and changed word/byte counts. Combining selected and excluded fields must reproduce v0.3.52 byte-for-byte; removing the selected field must reproduce v0.3.34 exactly.

Strict decoding covers 795 Library, seven reference and ten narration records; 201 map records receive extent/header checks. Writing verifies the entire source image, output readback, boot configuration, runtime map and archive structure. Both original-disc and v0.3.52 upgrade patches are fully decoded and hashed before completion is recorded.

Boot fresh with the same loader/storage/settings and memory-card configuration. Report black screen, logo or title/menu, then stop. Do not select story, enter Library, start gameplay or save. Earlier freezes remain unresolved.

If this field alone fails, inspect its startup rendering path and test a minimal correction before restoring broader translation groups. If it boots, test the three equipment fields and possible interactions. Neither result establishes a playable translation.

## Verification

Complete image readback and both patch reconstructions passed. Hardware startup remains pending.

Output image: 3,791,781,888 bytes; SHA-256 `785820a374b66794e6aa4c62e047bf065464e8a77c8cc0c18786695ea5866a73`.

Executable SHA-256: `adc2fd58cde1a077f35d6a22f8cf1aef1c21f9fcf5a313da7e6c2d2e4ed57daa`.

- `SRWZ-SP-Diagnostic-v0.3.52-to-v0.3.53.xdelta`: 13,228 bytes; SHA-256 `7e8364715f9a335b9ea9362a6dd7ae50750369aa26e6d53d724643257b9fbf7a`.
- `SRWZ-SP-Diagnostic-v0.3.53-from-original.xdelta`: 45,598,013 bytes; SHA-256 `afd62b1c2eae42d1b726b9221824530ad9bb47a551dfa80d2136f46f0a6f9286`.

Manual diagnostic routes only; no Automatic catalog update. The README community invite was checked and reports expired; issue #1 remains the feedback channel.

## Publication

Published [diagnostic-v0.3.53](https://github.com/retro-trans/SRW-Z-Special-Disc/releases/tag/diagnostic-v0.3.53), verified all four uploaded asset sizes and SHA-256 digests, and downloaded all four published assets to confirm their hashes. Shared both routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7576503353). The prerelease tag points to published baseline commit `b2bf43001456ee1c11b6f66b077cd0b9b83b239b`; local diagnostic source remains uncommitted. v0.3.20 remains the latest regular release. Awaiting hardware result.

## Hardware follow-up

[The tester reports v0.3.53 also black-screens](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7617033133) and can test only one further build. This makes the translated no-card field sufficient to reproduce the failure on their setup. v0.3.54 traces the native startup substitutions and repairs their required search tokens.
