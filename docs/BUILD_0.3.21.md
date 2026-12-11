# Build 0.3.21

Local test candidate based on the published v0.3.20 image.

- Correct all three Buran pilot records (IDs 247–249): display name Buran, full name Buran Blutarch. Store the complete full name in the native given-name field and clear the other full-name component, avoiding the inherited reversed name. Each field stays within its existing capacity.
- Translate all 175 remaining Japanese squad presets in the recognized 52-byte record format, covering 19 names across 13 stage chunks. Preserve squad indices, member IDs, flags and every byte outside the 33-byte name slots. The six previously translated Grendizer presets are retained.
- Shorten the End Phase prefix to `Squads ready:` and clear its redundant ` squads left.` suffix. Preserve the dynamic number, prompt, buttons, pointers and executable instructions. The new prefix measures 158 units against a conservative 200-unit allowance before the count.

The preset labels include Task Force 013, AEUG, ZAFT, Militia, Mazinger Team, God Sigma, King Beal Team, Gran Knights, Glory Star, Freeden Team, Gekkostate, Singularity, Iron Gear Team, Getter Team, Aquarion, Baldios, Big O, Exodus and Beater Services.

## Verification

`python -B tools/build_pilot_squad_phase.py --write --patch` builds the candidate. Without flags it checks all field preimages, native record bindings, encoded capacities, widths, compression readback, all 68 stage chunks, protected stage bytes and HB table bounds. The write path additionally checks the published base hash, ISO/runtime reads, the entire disc against the planned writes, and clean-disc patch reconstruction.

The public specification is `work/translation/en/public/pilot_squad_phase.json`. Pilot and system builders load its overrides for future builds. Original short UI names remain available only in the local extraction inventory; the public specification uses hashes and English labels.

## In-game checks pending

Verified output: ISO 3,791,781,888 bytes, SHA-256 `f538d63cc499ab4351f49bfe2ccec7217ce2f9ea5720c30a1de468ed87199e84`. Clean-disc patch 17,543,580 bytes, SHA-256 `cc38c90d0807e29e4f1435653cbf2b487979572e3a18c1b1187dd7698e2c2814`. Full-disc preservation and exact patch reconstruction passed. Reported screenshots and layout measurements are retained under `work/ui/pilot-squad-phase/`.

Cold boot the new image and load an in-game memory-card save. Check Buran's status card and an End Phase prompt with one and several squads still ready. Check presets in newly started missions: squad names already stored in a save may persist until the mission is restarted or squads are renamed. The supplied additional screenshot repeated End Phase and did not identify a particular untranslated squad; this build covers all remaining Japanese names in the recognized preset-record format, not every possible saved or script-generated name.
