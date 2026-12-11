# Build 0.3.22

Local test candidate based on v0.3.21. Keeps that build's Buran Blutarch, squad-preset and End Phase fixes.

## Bazaar

The user prefers the original large Japanese heading because the artwork already includes an English `-Bazaar-` subtitle. Restore its two native indexed texture fragments on KVMDATA page 5: `[0,0,142,64]` and `[142,28,198,38]`. This also restores the shared heading on purchase/sale screens. Preserve the subtitle, Buy/Sell buttons, palettes, geometry, and all pixels outside those rectangles. The second fragment's first two rows had been cleared by the adjacent EP tile.

Translate 32 remaining scrolling-banner fields across 32 stage chunks (11 distinct short UI messages). The reported advertisement becomes “The same selection, wherever you go. The supplies you need, guaranteed.” Use Luck and Morale consistently with the existing UI. The three already translated willpower banners remain untouched. Each change stays inside a pinned 128-byte slot; preceding shop settings and following data remain identical. English-only field specifications are in `work/translation/en/public/bazaar_backlog.json`.

## Purchase popup

SRW Z's `tools/patch_measure_ascii.py` fixes the same Apogee Motor overlap by enabling per-glyph measurement only for append and popup layout calls. Special Disc already had the relocated font-loop code and width table, but neither popup call reached its wrapper, and the unused wrapper still held donor addresses.

Relocate the five affected wrapper words at `0x81EC80` to use flag `0x81ECF8` and measure `0x13A5A0`. Redirect calls `0x37D97C` and `0x37EEAC` to that wrapper. The wrapper clears the flag on return; other measurement callers retain their existing behavior. No new allocation, heap movement or text-field shortening is required.

## Back Log

The v0.3.20 screenshot still breaks after “Aww...” and moves the remainder of that line after the next speaker. The earlier patch covered the default message display (`0x20E080 -> 0x226090`), but the scrolling text widget uses another path: `0x212B48 -> 0x225F10 -> 0x225B90`.

Redirect the scrolling row copy at `0x225FD0` to the same installed converter (`0x81E3F0`) and remove the old source-length terminator at `0x226004`. Source offsets and row counts remain in original bytes; only the drawing buffer is converted. That buffer starts at `0x62EC60`, with the next scratch buffer at `0x62EE90`. The tests exercise a 255-byte ASCII row expanding to 510 bytes plus NUL, within this 560-byte span. Converted input passes through unchanged.

The standard `backlog_runtime.apply` also includes these two words so future story builds retain the correction. The earlier v0.3.17 documentation records its historical six-word patch; rebuilding now installs eight words from an unpatched input.

The local translation inventory contains 7,670 translated story entries. Its longest source row is 145 bytes, below the 255-byte ASCII case exercised by the conversion test; even worst-case doubling fits the scrolling buffer.

## Verification

- `python -m unittest discover -s tools -p test_bazaar_backlog.py`: execute the actual width routine/wrapper and scrolling-copy caller with MIPS branch delay slots; verify punctuation, source/converted lengths, buffer canaries, width sums, flag cleanup, saved registers, idempotence and preimage guards.
- `python -m unittest discover -s tools -p test_backlog_runtime.py`: all printable ASCII, mixed Japanese/private glyphs, idempotence and guards.
- `python tools/build_bazaar_backlog.py --write --patch`: verify the base hash, every stage chunk, untouched compressed chunks, native slot capacities, protected pixels/bytes, ISO/runtime member reads, whole-disc changes and exact clean-disc xdelta reconstruction.

This is a locally built candidate, not a new published release. Emulator visual verification remains pending. Cold boot v0.3.22 and load a memory-card save to check the Bazaar heading, scrolling ads, purchase/sale confirmations, and Back Log around Jie/Edel. Scroll forward and backward, including rows with punctuation and digits. An emulator save state can retain the previous executable in memory.

Verified output (2026-10-11): ISO 3,791,781,888 bytes, SHA-256 `0114ac423251fcd2c164a067de61b1b49080482c16afe8be4f14fd4f629e0ecb`. Clean-disc patch 19,457,963 bytes, SHA-256 `9c20d9a76e91e2aef03c01f66e211b445fad459015b89b245d6128d34cf6b6ed`. All nine regression tests, full-disc preservation, ISO/runtime readback and exact patch reconstruction passed. UI evidence and the restored atlas preview are under `work/ui/bazaar-backlog/`.
