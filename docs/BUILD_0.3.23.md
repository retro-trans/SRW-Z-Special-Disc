# Build 0.3.23

Local test candidate based on v0.3.22. Addresses the Japanese weapon-effect name in the Psycho Gundam weapon-selection screenshot.

| Meaning | Display label | Constructed bytes |
| --- | --- | --- |
| Barrier Pierce | Pierce | 12, including zero padding |
| Ignore Size | Ignore Size | 16, including zero padding |

These strings are assembled from MIPS LUI/ORI constants, so the regular string-pool extraction could not find them. Use the accepted compact wording from the main game's `tools/patch_effect_strings.py`; the full phrase “Barrier Pierce” cannot fit its existing 12-byte construction without changing the routine's stores.

Special Disc constructs Ignore Size at `0x3BB294`–`0x3BB2D4` and Pierce at `0x3BB2F8`–`0x3BB320`. The two display fields begin at object offsets `0x12E` and `0x14E`. Each uses paired unaligned SWR/SWL stores. Preserve those stores, effect-bit tests, destination calculation, flag writes and all other code. Replace only the twelve high/low immediate values. Both text widths fit the conservative 180-unit effect-label allowance.

## Verification

- `python -m unittest discover -s tools -p test_weapon_effect_labels.py` executes the actual selector and unaligned stores with delay slots for flags 0, 1, 2, 3 and the same combinations with unrelated high bits set. It checks each English label, both labels together, zero padding, adjacent bytes, idempotence and rejection of changed code.
- `python tools/build_weapon_effect_labels.py --write --patch` validates the v0.3.22 base hash, keeps the executable at its existing location/size, compares the entire output image against the planned byte edits, reads it through both ISO and runtime mappings, and reconstructs the exact candidate from the clean-disc patch.
- Public English-only binding data: `work/translation/en/public/weapon_effect_labels.json`. Screenshot evidence: `work/ui/weapon-effects/reported.png`.

The candidate retains the native Japanese Bazaar heading, English scrolling banners, popup spacing, Back Log scrolling fix and all prior changes. No GitHub release is published by this build. In-game verification remains pending: cold boot the new ISO and check Psycho Gundam's Diffuse Mega Gun, plus a weapon with Ignore Size or both effects.

Verified output: ISO 3,791,781,888 bytes, SHA-256 `dace5293564246f268305e1edb4d26c9787944aa6d7148d7cab9250532e06e34`. Clean-disc patch 19,457,773 bytes, SHA-256 `67d3b0effefe7493bfe37efb29b147f36555edc1b794069a58d234b58e353805`. Both regression tests, whole-disc comparison, ISO/runtime readback and exact patch reconstruction passed.
