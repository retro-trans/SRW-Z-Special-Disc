# v0.3.25 local test candidate

Base: v0.3.24. Build using `tools/build_library_title_followup.py --write --patch`.
Without flags, the builder validates the changes and renders the subtitle preview.

## Encyclopedia loading

The loader's compressed offset tables have **record count + 1** entries. Previous compilation wrote only record count entries, leaving the original archive-end sentinel in place. For the last robot entry, Shurouga, that end was lower than its translated start offset. The pilot and keyword archives had the same defect.

All three terminal offsets are now updated, including when an archive's text did not change. Every one of the 330 robot, 413 pilot and 52 keyword records is strictly decompressed using its actual indexed start/end pair. Padding, decoded allocation and ZKAN structure are checked. The reusable encyclopedia compiler also writes the terminal offset.

Three description fields now use Lancerow Darwell: both descriptions for RT/176 and PT/203's first description. Other description fields and metadata are preserved.

## Layout and labels

- Clear detached SPECIAL/DISC overlay tiles in VT1 record 28. Retain the complete subtitle on the bar, original palettes, frame, tail, record allocation and all other title art.
- Reword Garrod's c07_02280 as: “It'll still take time to connect $c's warship to Yapan's Ceiling.” It uses three display lines and reserves ten full-width cells for the expanded squad name. No story events or pointers change.
- Translate the shared Noir 7 squad string in stage chunk 11. Preserve its 14 pointer references and squad data.
- Translate 21 terrain name fields to Arid in 12 map records, matching the main SRW Z compact translation. Each changed record is recompressed and strictly decoded against a copy with only the selected name fields changed. All other compressed records remain exact, including the translated world-map title pictures. Map offsets are rebuilt; decoded allocations stay the same.

The Kazami screenshot was confirmed to belong to the main game and was excluded at the user's request.

## Verification and delivery

The public specification contains English, field identities and hashes without original dialogue. Outputs and verification receipts are stored under `work/output/`. The builder checks ISO/runtime member agreement, all planned disc changes and clean-disc xdelta reconstruction. This is a local candidate, not a published release. Emulator verification remains pending: open Shurouga and return, view the title menu, replay Garrod's scene, check Noir 7/Arid, and open Lancerow's encyclopedia entry.
