# Changelog

## 0.9.0 — 2026-12-11 (public hardware-compatible release)

- Publish the exact hardware-tested v0.3.54 image as v0.9.0; no game bytes changed during promotion.
- Fix PS2 startup by preserving all four native save-size placeholders; retain the corrected ELF packaging and full English runtime.
- Include the Library boundary fix, Back Log scrolling and Bazaar popup fixes, title subtitle cleanup, Library heading alignment, weapon/skill labels and name corrections developed since public v0.3.20.
- [Real PS2 testing](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7624752241) confirms title/menu startup, Library, Theater, Battle Viewer, Extra Stage/story mode, Link Data, saving/loading and battle animations. A full playthrough and broader editorial review remain outstanding.
- Provide a clean Japanese disc patch and a direct upgrade from the exact public v0.3.20 image, with Retro Trans Automatic manifests and validation. Existing diagnostic v0.3.54 users already have the same game image.
- Verify both complete patch reconstructions and actual Retro Trans Automatic recognition/application for original ISO/BIN, public v0.3.20 ISO and the clean supported CHD container; all outputs match the hardware-tested image.

- Publish v0.9.0 as the latest regular release; verify all seven public downloads and both live Automatic routes after the scoped catalog refresh. Preserve diagnostic v0.3.54 and its identical game image.

## 0.3.54 — 2026-12-11 (startup save-size placeholder repair)

- Trace v0.3.53’s black screen to the native startup search-and-copy routine: translated numeric glyphs removed the full-width-nine tokens, causing a null-destination write.
- Preserve runtime tokens in all four save-capacity messages. Exactly 20 executable bytes differ from full-English v0.3.29; retain its translation support, matching Library tables and ELF packaging.
- Add field-specific encoding safeguards and four regression tests, including actual MIPS execution that reproduces the old failure and verifies all corrected substitutions.
- Build and fully reconstruct original-disc and diagnostic v0.3.53 upgrade xdelta routes; both match the target SHA-256 and size. PCSX2 cold boot reaches the English no-card prompt with 276 KB shown. Navigation/Library testing and physical-console acceptance remain pending.

- Publish `diagnostic-v0.3.54`, verify all four public downloads, and share both patch routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7617858542). Keep v0.3.20 as the latest regular release.

## 0.3.53 — 2026-12-10 (no-memory-card message boot diagnostic)

- Record v0.3.52's black-screen report in issue #1. Its four-field group reproduces the startup failure without the checking-card message.
- Test only the no-memory-card field at file offset 0x3AD220 and restore the three equipment-name fields. The selected allocation changes 44 words / 174 bytes relative to booting v0.3.34.
- Verify all source bindings, capacities, terminators, disjoint field boundaries and exact reconstruction of v0.3.52/v0.3.34. Preserve code, post-save data, archive tables and external assets.
- Provide original-disc and v0.3.52 upgrade routes for startup-only testing. The selected message is a hypothesis; no playable hardware fix is claimed.

- Complete image readback and both xdelta reconstructions passed. Original-disc patch: 45,598,013 bytes; v0.3.52 upgrade: 13,228 bytes. Both reconstruct the identical v0.3.53 image. The subsequent hardware report confirms a black screen at boot.

- Publish `diagnostic-v0.3.53`, verify every uploaded and downloaded asset digest/size, and share both patch routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7576503353). Keep v0.3.20 as the latest regular release.

## 0.3.52 — 2026-12-09 (four-field complement boot diagnostic)

- Record v0.3.51 reaching the title/menu in issue #1. The checking-memory-card field alone does not reproduce the startup failure in the tested configuration.
- Test the other four complete fields from failing v0.3.50: three equipment names and the no-card message. Restore the checking-card field. The retained group changes 55 words / 216 bytes relative to booting v0.3.34.
- Verify source bindings, capacities, terminators, disjointness with v0.3.51 and exact reconstruction of v0.3.50/v0.3.34. Preserve code, post-save data, archive tables and external assets.
- Provide original-disc and v0.3.51 upgrade routes for startup-only testing. No playable hardware fix is claimed.
- Complete image readback and both xdelta reconstructions passed. Original-disc patch: 45,598,012 bytes; v0.3.51 upgrade: 13,345 bytes. Both reconstruct the identical v0.3.52 image. The subsequent hardware report confirms a black screen at boot.
- Publish `diagnostic-v0.3.52`, verify every uploaded digest/size and share both patch routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7541280388). Keep v0.3.20 as the latest regular release.


## 0.3.51 — 2026-12-09 (checking-memory-card message boot diagnostic)

- Record v0.3.50's black-screen report in issue #1. Its five-field group reproduces the startup failure.
- Test only the checking-memory-card field at file offset 0x3AD1F0 and restore the other four complete fields. The selected allocation changes 12 words / 46 bytes relative to booting v0.3.34.
- Verify all source bindings, capacities, terminators, disjoint field boundaries and exact reconstruction of v0.3.50/v0.3.34. Preserve code, post-save data, archive tables and external assets.
- Provide original-disc and v0.3.50 upgrade routes for startup-only testing. The selected message is a hypothesis; no playable hardware fix is claimed.
- Complete image readback and both xdelta reconstructions passed. Original-disc patch: 45,597,970 bytes; v0.3.50 upgrade: 13,254 bytes. Both reconstruct the identical v0.3.51 image. The subsequent hardware report confirms title/menu startup only.
- Publish `diagnostic-v0.3.51`, verify every uploaded digest/size and share both patch routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7525065029). Keep v0.3.20 as the latest regular release.


## 0.3.50 — 2026-12-08 (5-field inline UI boot diagnostic)

- Record v0.3.49's black-screen report in issue #1. Its nine-field group reproduces the startup failure.
- Test the first five complete fields of that group by original file offset and restore the other four. The retained group changes 67 words / 262 bytes relative to booting v0.3.34.
- Verify source hashes, capacities, terminators, disjoint field boundaries and exact reconstruction of v0.3.49/v0.3.34. Preserve code, post-save data, archive tables and external assets.
- Provide original-disc and v0.3.49 upgrade routes for startup-only testing. No playable hardware fix is claimed.
- Complete image readback and both xdelta reconstructions passed. Original-disc patch: 45,598,036 bytes; v0.3.49 upgrade: 13,275 bytes. Both reconstruct the identical v0.3.50 image. The subsequent hardware report confirms a black screen at boot.
- Publish `diagnostic-v0.3.50`, verify every uploaded digest/size and share both patch routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7508842025). Keep v0.3.20 as the latest regular release.


## 0.3.49 — 2026-12-07 (9-field inline UI boot diagnostic)

- Record v0.3.48's black-screen report in issue #1. Its 17-field group reproduces the startup failure.
- Test the first nine complete fields of that group by original file offset and restore the other eight. The retained group changes 133 words / 521 bytes relative to booting v0.3.34.
- Verify source hashes, capacities, terminators, disjoint field boundaries and exact reconstruction of v0.3.48/v0.3.34. Preserve code, post-save data, archive tables and external assets.
- Provide original-disc and v0.3.48 upgrade routes for startup-only testing. No playable hardware fix is claimed.
- Complete image readback and both xdelta reconstructions passed. Original-disc patch: 45,598,070 bytes; v0.3.48 upgrade: 13,356 bytes. Both reconstruct the identical v0.3.49 image. The subsequent hardware report confirms a black screen at boot.
- Publish `diagnostic-v0.3.49`, verify every uploaded digest/size and share both patch routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7484004384). Keep v0.3.20 as the latest regular release.


## 0.3.48 — 2026-12-07 (17-field inline UI boot diagnostic)

- Record v0.3.47's black-screen report in issue #1. Its 33-field group reproduces the startup failure.
- Test the first 17 complete fields of that group by original file offset and restore the other 16. The retained group changes 235 words / 916 bytes relative to booting v0.3.34.
- Verify source hashes, capacities, terminators, disjoint field boundaries and exact reconstruction of v0.3.47/v0.3.34. Preserve code, post-save data, archive tables and external assets.
- Provide original-disc and v0.3.47 upgrade routes for startup-only testing. No playable hardware fix is claimed.
- Complete image readback and both xdelta reconstructions passed. Original-disc patch: 45,598,089 bytes; v0.3.47 upgrade: 13,581 bytes. Both reconstruct the identical v0.3.48 image. The subsequent hardware report confirms a black screen at boot.
- Publish `diagnostic-v0.3.48`, verify every uploaded digest/size and share both patch routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7470135311). Keep v0.3.20 as the latest regular release.


## 0.3.47 — 2026-12-06 (33-field inline UI boot diagnostic)

- Record v0.3.46's black-screen report in issue #1. Its complementary 65-field group reproduces the startup failure.
- Test the first 33 complete fields of that group by original file offset and restore the other 32. The retained group changes 503 words / 1,966 bytes relative to booting v0.3.34.
- Verify source hashes, capacities, terminators, disjoint field boundaries and exact reconstruction of v0.3.46/v0.3.34. Preserve code, post-save data, archive tables and external assets.
- Provide original-disc and v0.3.46 upgrade routes for startup-only testing. No playable hardware fix is claimed.
- Complete image readback and both xdelta reconstructions passed. Original-disc patch: 45,598,106 bytes; v0.3.46 upgrade: 14,686 bytes. Both reconstruct the identical v0.3.47 image. The subsequent hardware report confirms a black screen at boot.
- Publish `diagnostic-v0.3.47`, verify every uploaded digest/size and share both patch routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7456775531). Keep v0.3.20 as the latest regular release.


## 0.3.46 — 2026-12-06 (complementary 65-field UI boot diagnostic)

- Record v0.3.45 reaching the title/menu in issue #1. Its first 65 fields alone do not reproduce the startup failure in the tested configuration.
- Test the other 65 complete fields from failing v0.3.44 on booting v0.3.34, restoring the first 65. The selected group changes 1,118 words / 4,363 bytes.
- Verify source bindings, field boundaries, disjointness with v0.3.45 and exact reconstruction of v0.3.44/v0.3.34. Preserve code, post-save data, archive tables and external assets.
- Provide original-disc and v0.3.45 upgrade routes for startup-only testing. No playable hardware fix is claimed.
- Complete image readback and both xdelta reconstructions passed. Original-disc patch: 45,598,169 bytes; v0.3.45 upgrade: 15,916 bytes. Both reconstruct the identical v0.3.46 image. The subsequent hardware report confirms a black screen at boot.
- Publish `diagnostic-v0.3.46`, verify every uploaded digest/size and share both patch routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7450109600). Keep v0.3.20 as the latest regular release.


## 0.3.45 — 2026-12-06 (65-field inline UI boot diagnostic)

- Record v0.3.44's black-screen report in issue #1. Its complementary 130-field group reproduces the startup failure.
- Test the first 65 complete fields of that group by original file offset and restore the other 65. The retained group changes 402 words / 1,519 bytes relative to booting v0.3.34.
- Verify source hashes, capacities, terminators, disjoint field boundaries and exact reconstruction of v0.3.44/v0.3.34. Preserve code, post-save data, archive tables and external assets.
- Provide original-disc and v0.3.44 upgrade routes for startup-only testing. No playable hardware fix is claimed.
- Complete image readback and both xdelta reconstructions passed. Original-disc patch: 45,598,208 bytes; v0.3.44 upgrade: 15,250 bytes. Both reconstruct the identical v0.3.45 image. The subsequent hardware report confirms title/menu startup only.
- Publish `diagnostic-v0.3.45`, verify every uploaded digest/size and share both patch routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7443207209). Keep v0.3.20 as the latest regular release.


## 0.3.44 — 2026-12-05 (complementary 130-field UI boot diagnostic)

- Record v0.3.43 reaching the title/menu in issue #1. Its first 130 fields alone do not reproduce the startup failure in the tested configuration.
- Test the other 130 complete fields from failing v0.3.42 on booting v0.3.34, restoring the first 130. The selected group changes 1,520 words / 5,882 bytes.
- Verify source bindings, field boundaries, disjointness with v0.3.43 and exact reconstruction of v0.3.42/v0.3.34. Preserve code, post-save data, archive tables and external assets.
- Provide original-disc and v0.3.43 upgrade routes for startup-only testing. No playable hardware fix is claimed.
- Complete image readback and both xdelta reconstructions passed. Original-disc patch: 45,598,381 bytes; v0.3.43 upgrade: 18,095 bytes. Both reconstruct the identical v0.3.44 image. The subsequent hardware report confirms a black screen at boot.
- Publish `diagnostic-v0.3.44`, verify every uploaded digest/size and share both patch routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7433953314). Keep v0.3.20 as the latest regular release.


## 0.3.43 — 2026-12-04 (130-field inline UI text boot diagnostic)

- Record v0.3.42's black-screen report in issue #1. Its 260-field group reproduces the startup failure.
- Test the first 130 complete fields by original file offset and restore the other 130. The retained group changes 1,072 words / 4,125 bytes relative to booting v0.3.34.
- Verify all source hashes, capacities, terminators, disjoint field boundaries and byte-for-byte reconstruction of both controls. Preserve code, post-save data, archive tables and external assets.
- Provide original-disc and v0.3.42 upgrade routes for startup-only testing. No playable hardware fix is claimed.
- Complete image readback and both xdelta reconstructions passed. Original-disc patch: 45,597,913 bytes; v0.3.42 upgrade: 15,972 bytes. Both reconstruct the identical v0.3.43 image. The subsequent hardware report confirms title/menu startup only.
- Publish `diagnostic-v0.3.43`, verify every uploaded digest/size and share both patch routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7408669014). Keep v0.3.20 as the latest regular release.


## 0.3.42 — 2026-12-04 (260-field inline UI text boot diagnostic)

- Record v0.3.41's black-screen report in issue #1. Its 520-field group reproduces the startup failure.
- Test the first 260 complete fields by original file offset and restore the other 260. The retained group changes 2,592 words / 10,007 bytes relative to booting v0.3.34.
- Verify all source hashes, capacities, terminators, disjoint field boundaries and byte-for-byte reconstruction of both controls. Preserve code, post-save data, archive tables and external assets.
- Provide original-disc and v0.3.41 upgrade routes for startup-only testing. No playable hardware fix is claimed.
- Complete image readback and both xdelta reconstructions passed. Original-disc patch: 45,598,138 bytes; v0.3.41 upgrade: 17,173 bytes. Both reconstruct the identical v0.3.42 image. The subsequent hardware report confirms a black screen at boot.
- Publish `diagnostic-v0.3.42`, verify every uploaded digest/size and share both patch routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7399328744). Keep v0.3.20 as the latest regular release.

## 0.3.41 — 2026-12-03 (520-field inline UI text boot diagnostic)

- Record v0.3.40's black-screen report in issue #1. Its first 1,039 inline fields reproduce the startup failure.
- Test the first 520 fields by original file offset, keeping each allocation intact and restoring the other 519 fields. The retained group changes 4,296 words / 16,392 bytes relative to booting v0.3.34.
- Verify all source hashes, capacities, terminators, disjoint field boundaries and byte-for-byte reconstruction of both controls. Preserve code, post-save data, archive tables and external assets.
- Provide original-disc and v0.3.40 upgrade routes for startup-only testing. No playable hardware fix is claimed.
- Complete image readback and both xdelta reconstructions passed. Original-disc patch: 45,597,896 bytes; v0.3.40 upgrade: 16,235 bytes. Both reconstruct the identical v0.3.41 image. The subsequent hardware report confirms a black screen at boot.
- Publish `diagnostic-v0.3.41`, verify every uploaded digest/size and share both patch routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7368149968). Keep v0.3.20 as the latest regular release.

## 0.3.40 — 2026-12-02 (first-half inline UI text boot diagnostic)

- Record v0.3.39's black-screen report in issue #1. Its 2,078 inline fields alone reproduce the startup failure.
- Test the first 1,039 fields sorted by original file offset, keeping each allocation intact and restoring the other 1,039 fields. The retained half changes 6,302 words / 23,740 bytes relative to booting v0.3.34.
- Verify all source hashes, capacities, terminators, disjoint field boundaries and byte-for-byte reconstruction of both controls. Preserve code, post-save data, archive tables and external assets.
- Provide original-disc and v0.3.39 upgrade routes for startup-only testing. No playable hardware fix is claimed.
- Complete image readback and both xdelta reconstructions passed. Original-disc patch: 45,597,694 bytes; v0.3.39 upgrade: 20,905 bytes. Both reconstruct the identical v0.3.40 image. The subsequent hardware report confirms a black screen at boot.
- Publish `diagnostic-v0.3.40`, verify every uploaded digest/size and share both patch routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7350466665). Keep v0.3.20 as the latest regular release.

## 0.3.39 — 2026-12-02 (inline UI text boot diagnostic)

- Record v0.3.38's successful title/menu startup in issue #1. Its 169-word group alone does not reproduce the failure.
- Test only 2,078 translated inline text fields (10,141 changed words / 37,659 bytes) on the booting v0.3.34 control. Keep the other 169 UI words and the 277 relocated pointer sites at their original values.
- Reuse source-bound field checks; verify exact disjoint partitions and byte-for-byte reconstruction of v0.3.37 and v0.3.34. Preserve code, post-save data, archive tables and external assets.
- Provide original-disc and v0.3.38 upgrade routes for startup-only testing. No playable hardware fix is claimed.
- Complete image readback and both xdelta reconstructions passed. Original-disc patch: 45,597,149 bytes; v0.3.38 upgrade: 30,779 bytes. Both reconstruct the identical v0.3.39 image. The subsequent hardware report confirms a black screen at boot.
- Publish `diagnostic-v0.3.39`, verify every uploaded digest/size and share both patch routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7344114832). Keep v0.3.20 as the latest regular release.

## 0.3.38 — 2026-12-02 (non-inline-field UI data boot diagnostic)

- Record v0.3.37's black-screen report in issue #1. Its complementary UI data group reproduces the failure without the 277 relocated UI references.
- Restore 2,078 source-bound inline text allocations (10,141 changed words) and test the remaining 169 changed words/449 bytes on the booting v0.3.34 control. The retained group includes compact glyphs, layout data and other UI edits outside those allocations.
- Verify source hashes, field capacity/termination, exact disjoint partitions and byte-for-byte reconstruction of both controls. Preserve code, post-save data, archive tables and external assets.
- Provide original-disc and v0.3.37 upgrade routes for startup-only testing. No playable hardware fix is claimed.
- Complete image readback and both xdelta reconstructions passed. Original-disc patch: 45,597,998 bytes; v0.3.37 upgrade: 31,456 bytes. Both reconstruct the identical v0.3.38 image. The subsequent hardware report confirms title/menu startup only.
- Publish `diagnostic-v0.3.38`, verify every uploaded digest/size and share both patch routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7339900157). Keep v0.3.20 as the latest regular release.

## 0.3.37 — 2026-12-02 (complementary UI data boot diagnostic)

- Follow up on v0.3.36 reaching the title/menu. Test the other 10,310 UI-group words from v0.3.35 while keeping the 277 relocated pointer sites at v0.3.34 values.
- Verify both groups are disjoint and compose byte-for-byte to v0.3.35. Preserve code, post-save blocks, archive tables, executable layout and external assets.
- Explicitly retain and validate the shared Soul name/abbreviation private-glyph cell as part of the exact complement. This is an observed data change, not a confirmed cause.
- Provide original-disc and v0.3.36 upgrade routes for startup-only testing. Gameplay and the earlier story/Library freezes remain unresolved.
- Complete image readback and both xdelta reconstructions passed. Original-disc patch: 45,597,121 bytes; v0.3.36 upgrade: 31,299 bytes. Both reconstruct the identical v0.3.37 image. The subsequent hardware report confirms a black screen at boot.
- Publish `diagnostic-v0.3.37`, verify every uploaded digest/size and share both patch routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7333218995). Keep v0.3.20 as the latest regular release.

## 0.3.36 — 2026-12-01 (relocated UI pointer boot diagnostic)

- Hardware follow-up recorded 2026-12-02: [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7315036235) confirms the original-disc patch boots to the title/menu. The 277-pointer group alone does not reproduce the startup failure in this configuration; investigate the other 10,310 UI-group words and interactions. Later modes remain unverified.

- Record issue #1's v0.3.35 black-screen failure, following v0.3.34's successful title-menu startup.
- Isolate 277 relocated UI data pointers on the booting v0.3.34 executable; exclude the other 10,310 UI-group words. Preserve code, inline strings, layout, post-save blocks, archive tables and external assets.
- Validate 274 UI source bindings and three compact spirit-name bindings, both old/new string targets, archive structure and unchanged protected bytes. Provide original-disc and v0.3.35 upgrade routes for a startup-only test; no playable hardware fix is claimed.

- Complete image readback and both xdelta reconstructions passed. Original-disc patch: 45,598,136 bytes; v0.3.35 upgrade: 31,732 bytes. Both reconstruct the identical v0.3.36 image. The subsequent hardware report confirms title/menu startup only.
- Publish `diagnostic-v0.3.36`, verify every uploaded digest/size and share both patch routes in [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7310562896). Keep v0.3.20 as the latest regular release.

## 0.3.35 — 2026-12-01 (UI-data boot diagnostic)

- Record issue #1's successful v0.3.34 startup: the original-disc patch loads and reaches the title menu without a black screen. This confirms startup only, not gameplay or the story-menu freeze.
- Add back the 10,587-word non-post-save data group from failing v0.3.33 to booting v0.3.34. This includes UI strings, pointers, compact labels and layout data. Keep the post-save text and scripts together at their v0.3.34 values, excluding 6,166 changed words.
- Verify all 378 changed post-save text references belong to the protected script span and preserve the scene table. Keep the archive tables, code, memory layout and disc assets from the startup control. Validate archive bindings and provide a startup-only test; no playable fix is claimed.
- Complete image readback and both xdelta reconstructions passed. Original-disc patch: 45,597,307 bytes; v0.3.34 upgrade: 31,340 bytes. Both reconstruct the same v0.3.35 image; the subsequent hardware test failed at boot.
- Publish `diagnostic-v0.3.35`, verify all uploaded asset hashes/sizes and share both patch routes in issue #1 with startup-only instructions. v0.3.20 remains the latest regular release.

## 0.3.34 — 2026-12-01 (archive-table boot diagnostic)

- Hardware result: [issue #1](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7304893794) confirms v0.3.34 loads and reaches the title menu without a black screen. Later modes and the story-menu freeze remain unverified.
- Record issue #1's same-setup comparison: v0.3.33 stays black; the v0.3.31 control boots but freezes when selecting the story menu. The latter is a post-startup symptom in an intentionally incomplete diagnostic.
- Reduce the executable difference from the booting v0.3.31 control to 1,797 archive-table words, retaining the translated map, reference, Library and narration indexes/sizes. Restore the other 16,753 data words from v0.3.33 to the control values; preserve code, heap reservation, added segment, disc layout and external assets.
- Verify all 795 Library records, seven reference records and ten narration records by strict decoding, plus every map record extent/header. Keep native UI and post-save data together. This remains a startup diagnostic, not a playable build or a confirmed fix.
- Complete output readback and both xdelta reconstruction routes passed. Original-disc patch: 45,597,947 bytes; v0.3.33 upgrade: 44,153 bytes. Both reconstruct the same pinned v0.3.34 image; the subsequent hardware test reaches the title menu.
- Publish `diagnostic-v0.3.34` with verified upload hashes/sizes, instructions and checksums, and share the next boot-only test in issue #1. Keep v0.3.20 as the latest regular release.

## 0.3.33 — 2026-12-01 (native-code boot diagnostic)

- Hardware follow-up: issue #1 reports v0.3.33 still black-screens, while the provided v0.3.31 control boots on the same setup and freezes at story-menu selection. This narrows the initial boot comparison to main executable data and its interactions, rather than the restored instruction edits alone.
- Record issue #1's v0.3.32 result: still black at startup using USB/exFAT HDD with OPL 1.2.0, Neutrino 1.8.0 and Riptopl 1.0; the unpatched Japanese image runs on that setup. This is not a same-console confirmation of the earlier v0.3.31 boot result.
- Restore the 134 remaining modified words in the established main-code scan region, excluding the retained heap reservation. Match v0.3.31's code in that region while preserving v0.3.32's translated tables, added segment, file layout and external data.
- Keep matching Library indexes and verify all 795 records structurally. This is a grouped startup diagnostic, not a playable fix; native code and translated assets can still be incompatible after startup.
- Full-image readback and both original-disc and v0.3.32-upgrade reconstructions passed for the identical v0.3.33 image. Patches are 45,596,290 and 14,014 bytes respectively; the subsequent hardware test still failed at startup.
- Add an original-disc route to the unchanged v0.3.31 diagnostic as a same-setup control if v0.3.33 still fails. Its 45,597,942-byte patch reconstructs the pinned v0.3.31 image exactly; its known Library limitation remains.
- Publish `diagnostic-v0.3.33` with both v0.3.33 routes, the optional v0.3.31 control, instructions and checksums; verify every uploaded digest and size and reply in issue #1 with the test order. v0.3.20 remains the latest regular release.

## 0.3.32 — 2026-11-29 (native-font boot diagnostic)

- Hardware follow-up, 2026-12-01: issue #1 reports that the diagnostic still black-screens with OPL 1.2.0, Neutrino 1.8.0 and Riptopl 1.0 using USB/exFAT HDD. The original Japanese game runs. Reverting the shared font routines alone did not resolve startup on this setup.
- 2026-11-30: Add an original-Japanese-disc-to-v0.3.32 diagnostic patch (45,596,395 bytes) for issue #1. Complete reconstruction matches the existing v0.3.32 image; hardware testing remains pending.
- Publish the verified original-disc patch, instructions and checksums as the `diagnostic-v0.3.32` prerelease and share it in issue #1. Keep v0.3.20 as the latest regular release; instructions restrict testing to startup.
- Record confirmation that the tester's latest Library-freeze report concerns v0.3.31. It boots on OPL/internal drive; the original Library indexes retained by that boot-only diagnostic do not match the translated archives. FAITH is glossary record KW/22, but the tester's exact selected entry remains uncertain.
- Start from the complete v0.3.29 English image and restore only 16 native font-routine words. Preserve all other English executable changes, Library tables, translated data, memory reservations and file locations.
- Validate all 795 Library records with the retained English tables. This diagnostic isolates the font changes as a group; rendering can still be incorrect and no playable hardware fix is claimed.
- Full-image readback and v0.3.29-to-v0.3.32 patch reconstruction passed. The patch is 13,305 bytes; physical-console testing remains pending.
- Add a direct v0.3.31-to-v0.3.32 diagnostic patch (46,930 bytes). Full reconstruction matches the same v0.3.32 target hash; the existing v0.3.29 route is unchanged.

## 0.3.31 — 2026-11-16 (reserved-memory boot diagnostic)

- Hardware follow-up, 2026-11-29: the tester confirms this version boots but freezes in Library. Its native Library tables fail to locate the translated records; this was a boot-only test with those tables intentionally absent.
- Follow up on v0.3.30 successfully booting on the tester's OPL/internal-drive setup, with missing text and a Library freeze in that intentionally mixed build.
- Test the v0.3.29 ELF layout and added English segment with its matching heap reservation, retaining the original main executable payload except the three heap-related words. Keep all translated data and the boot-file location unchanged.
- This isolates loading/reserved-memory changes from English hooks and translated executable tables. It is a boot-only diagnostic, not a playable release.
- Full-image readback and v0.3.29-to-v0.3.31 patch reconstruction passed. The patch is 48,642 bytes; physical-console testing remains pending.

## 0.3.30 — 2026-11-16 (boot isolation diagnostic)

- Hardware result: the tester confirms startup succeeds, but reports missing text and a Library freeze. Those later symptoms are consistent with the removed English runtime and Library tables; this diagnostic is not a playable release.
- Record the tester's confirmation that the unpatched Japanese disc boots using the same OPL/internal-drive setup, while v0.3.29 remains black at startup.
- Restore the exact Japanese executable in the v0.3.29 boot-file location. Keep translated data, SYSTEM.CNF, VMAP.DAT and all other file locations unchanged. Only the executable extent and its directory size change.
- Provide a diagnostic upgrade from v0.3.29. This is a startup test, not a playable translation or a public release; English rendering and translated-data compatibility may be broken by the original executable.
- Complete-image readback and xdelta reconstruction passed. The diagnostic patch is 48,813 bytes; physical-console testing remains pending.

## 0.3.29 — 2026-11-16 (hardware test candidate)

- Hardware follow-up: the user reports the black screen persists with v0.3.29 using OPL from an internal drive. This candidate does not resolve the reported PS2 startup failure; the unpatched Japanese image has not yet been tested on that setup.
- Investigate the reported PS2 hardware failure in public v0.3.20. Reconstruct its executable from the published patch and verify the complete reconstructed image hash.
- Move the English ELF segment's file offset from `0x3CB770` to `0x3D0070`, placing it in a fresh loader read block while retaining the required alignment. Preserve all loaded code/data, RAM addresses, entry point, heap and BSS sizes; add zero file padding and relocate the enlarged executable on disc.
- Reproduce an invalid ring-buffer selection in a model of PS2SDK LOADFILE for both public v0.3.20 and local v0.3.28. The repacked executables pass the model at five read-buffer sizes; the unpatched game passes as a control. Verify lossless unpack/repack and unchanged loaded bytes.
- Verify the complete candidate image against the planned changes and reconstruct it exactly from the clean-disc patch. Both checks passed.
- Add a standalone upgrade patch from the exact public v0.3.20 image to v0.3.29. Verify the complete reconstructed output hash and size; no release was published.
- Retain all v0.3.28 fixes. This addresses a demonstrated loader-model incompatibility, but the reported OPL/internal-drive boot still shows a black screen. No public release is created.

## 0.3.28 — 2026-10-12 (local test candidate)

- Correct Jee to Jie in three encyclopedia descriptions, matching the Jie Babel header and nickname. Preserve the separate Ji Eder name and all other wording.
- Update the English translation sources and native-gated spelling glossary; rewrap the corrected descriptions to the existing panel width. Retain every v0.3.27 fix and validate all 795 encyclopedia records. Whole-disc comparison and clean-disc patch reconstruction passed. In-game visual verification remains pending.

## 0.3.27 — 2026-10-12 (local test candidate)

- Center Robot Library, Characters and Glossary within the library title bar using the installed English glyph widths. Replace the old byte-count calculation, which pushed Robot Library against the left tip after translation.
- Preserve the native title-bar center, font size, vertical position, colors and opacity. Keep list entries, sort controls and page indicators unchanged; retain every v0.3.26 fix.
- Execute the patched heading calculation for all three labels and all opacity states, verify register/memory preservation and reject altered patch preimages. Whole-disc comparison and clean-disc patch reconstruction passed. In-game visual verification remains pending.

## 0.3.26 — 2026-10-12 (local test candidate)

- Correct Lowen's name in six encyclopedia fields: both Chaos Leo descriptions, both descriptions of its mass-production variant, and both Schlan profiles. Standardize Chaos Leo's owner to Captain Lowen General, matching the native rank and existing name header.
- Bind future spelling corrections to Lowen's native identity, preserving the separate Gravion character Raven. Rewrap corrected text to the encyclopedia panel widths and retain all v0.3.25 fixes.
- Validate all 795 encyclopedia records and preserve unrelated fields, compressed records and executable data. Whole-disc comparison and clean-disc patch reconstruction passed. In-game verification remains pending.

## 0.3.25 — 2026-10-11 (local test candidate)

- Fix the blank, unresponsive Shurouga encyclopedia entry by updating the terminal compressed-record offset. Repair the same stale end boundary in all three encyclopedia archives and validate all 795 records through their complete start/end tables.
- Remove the two duplicate Special Disc subtitle word overlays, retaining the complete English subtitle and its original border, tail and palettes.
- Reword and wrap Garrod's reported line across three lines. Account for the expanded squad-name token when measuring future dialogue instead of measuring `$c` literally.
- Translate the scripted squad label to Noir 7 and 21 Arid terrain labels across 12 maps, using SRW Z's compact terminology. Recompress the affected maps and verify that terrain names are the only decoded changes.
- Standardize three encyclopedia description fields to Lancerow Darwell, matching his name header. Retain every v0.3.24 fix. Verify whole-disc changes and clean-disc patch reconstruction; in-game verification remains pending.

## 0.3.24 — 2026-10-11 (local test candidate)

- Correct Schran to Schlan in six pilot display/given-name fields and five Battle Theater speaker fields. Correct the related encyclopedia mention to Schlan Opel and retain the spelling in translation sources and the local glossary.
- Translate the previously skipped single-character pilot skill as `Supreme`, matching SRW Z, within its eight-byte allocation. Explicitly include this skill in future UI extraction without enabling unrelated single-character strings.
- Translate the shared combination-attack class sprite as `Combo`, preserving its palette, sampling rectangles and all neighboring artwork.
- Retain v0.3.22's Back Log scrolling fix and v0.3.23's `Ignore Size`/`Pierce` weapon effects. Verify protected fields and pixels, disc readback and clean-disc patch reconstruction. In-game verification remains pending.

## 0.3.23 — 2026-10-11 (local test candidate)

- Translate the two weapon-effect labels assembled directly by executable instructions: Barrier Pierce displays as `Pierce`, and Ignore Size displays as `Ignore Size`, following SRW Z's accepted compact wording.
- Change only 12 immediate values. Preserve effect flags, damage behavior, display-field addresses, unaligned stores and all other executable bytes.
- Execute the effect-selection code for each effect separately, together and absent, including unrelated flag bits; verify text, terminators, adjacent bytes and patch guards. Retain all v0.3.22 fixes and verify the whole image and clean-disc patch reconstruction. In-game visual verification remains pending.

## 0.3.22 — 2026-10-11 (local test candidate)

- Restore the original large Japanese Bazaar heading and its long-vowel stroke, retaining the existing English `-Bazaar-` subtitle and Buy/Sell buttons. The shared heading also appears on the purchase and sale screens.
- Translate all 32 remaining Japanese Bazaar scrolling-banner fields (11 distinct messages), including the reported shop advertisement. Preserve the three previously translated willpower banners.
- Fix purchase-confirmation overlap by enabling the SRW Z proportional-width wrapper at the two corresponding popup call sites and relocating its previously unused pointers. Preserve other callers' measurement behavior and native popup controls.
- Fix the Back Log scrolling view's separate raw-text copy, which v0.3.17 missed. Convert its row before drawing and terminate at the converted length, preserving punctuation and native scrolling limits.
- Retain v0.3.21's Buran, squad-name and End Phase fixes. Execute machine-code regression tests, verify all stage chunks and protected pixels/bytes, and verify clean-disc patch reconstruction. In-game visual checks remain pending.

## 0.3.21 — 2026-10-10 (local test candidate)

- Correct Buran Blutarch's full and display names in all three pilot records; preserve field capacities and gameplay data.
- Translate 175 remaining Japanese squad presets (19 distinct names) across 13 stage chunks, preserving squad members, indices and flags. Retain previously translated presets.
- Fix End Phase text colliding with the dynamic squad count: use `Squads ready:` and remove the redundant suffix while keeping the count and confirmation controls intact.
- Guard field identities, measure text, verify all stage chunks and protected data, and reconstruct the clean-disc patch. In-game checks remain pending; squad names stored in existing saves may persist.

## 0.3.20 — 2026-10-10

- Publish the cumulative v0.3.17–v0.3.20 update, with a clean-disc patch and direct upgrades from published v0.3.0 and v0.3.16. Use the SRW Z release-note format and the canonical Retro Trans package.

- Translate the remaining labels visible in the reported Battle Viewer screenshots: attack/counter icons to ATK/CNT, the battle-start button to Start Battle, and the three narrow HIT indicators to B/P/D (Barrier, Barrier Pierce, Defend).
- Bind artwork to the native sprite rectangles, including every matching selected/disabled-state reference. Keep the original palettes, button frames, sprite geometry, and unrelated atlas pixels.
- Preserve executable instructions and all text outside the three HIT abbreviations. Retain v0.3.19's translated help and every previous fix; verify whole-disc changes and clean-disc patch reconstruction. In-game verification remains pending.

## 0.3.19 — 2026-10-08 (local test candidate)

- Translate the Battle Viewer bottom-bar help for Start, Save, Load, BGM Setup, vibration, and Exit, including the two reported messages.
- Translate its three BGM-source choices and their descriptions: the right leader's theme, the left leader's theme, and manual selection.
- Keep all 12 strings in their native allocations, preserve pointers and the controller-button token, and verify one-line widths against the installed English font. Retain all v0.3.18 artwork and earlier fixes.
- Verify protected data, ISO/runtime reads, whole-disc changes, and clean-disc patch reconstruction. In-game verification remains pending.

## 0.3.18 — 2026-10-08 (local test candidate)

- Replace both native title wordmarks and their matching glows with SRW Z's accepted English logo artwork. Preserve the original animated Z and translate Special Disc's separate subtitle sprites, including their palette variants.
- Translate the Special Theater header and all five menu banners: Quit Messages, Movie Gallery, Design Gallery, Battle Theater, and Wallpapers.
- Keep native texture palettes, sprite geometry, archive offsets, illustrations outside the lettering regions, and every prior fix, including v0.3.17's Back Log and Fedayeen corrections.
- Add guarded artwork tooling, protected-pixel checks, whole-disc comparison, and clean-disc patch reconstruction. In-game verification remains pending.

## 0.3.17 — 2026-10-07 (local test candidate)

- Fix the Back Log: it draws raw story strings, and its renderer read ASCII `.`, digits and `:`/`;`/`/` as control codes, so English rows broke at each period and overprinted. Route both Back Log row copies through the already ported main-game converting copy (six guarded instruction words, the SRW Z fix). The dialogue box path is unchanged.
- Rename the Gabthley's Fedain Rifle and Fedain Rifle (Rapid) to Fedayeen; no other occurrence exists on the disc. Update the glossary and translation files.
- Keep the Back Log patch in future story builds. Add machine-code tests for the screenshot rows, all printable ASCII, mixed text, idempotence and guards. Verify every other byte against v0.3.16 and exact clean-disc patch reconstruction. In-game verification pending.

## 0.3.16 — 2026-10-01

- Release notes: follow the SRW Z release layout, with patch selection, commands, changes, testing status, coverage, credits and contribution links.
- Release packaging: add the missing v0.3.0 → v0.3.16 upgrade patch and Retro Trans route. It reconstructs the same v0.3.16 ISO; preserve the existing full patch and release tag.

- Replace Ep. with Stage on the shared stage-entry title card. Match the label's 16-pixel capital height and baseline to the native stage number.
- Combine the original prefix and suffix texture space, then reposition one- and two-digit numbers. Preserve the number artwork, title illustrations, palette, animation, output buffer dimensions and all prior fixes.
- Check all 100 supported number combinations, guarded native instruction changes, texture compression readback, complete-disc preservation and clean-source patch reconstruction. Add a reconstructed layout preview; in-game verification remains pending.

## 0.3.15 — 2026-10-01 (local test candidate)

- Complete the remaining battle-caption set: add 23,359 source-bound English captions at 53,252 indexed occurrences. All 58,880 player-facing indexed records are now English; retain prior translations and the 382 statically suppressed production-note records.
- Reuse matching SRW-Z English translations, with explicit source-reviewed edits for Roger's reported line and one long Newtype/Black History caption. Apply glossary spelling and verify every new caption fits two rows, a 460-unit width and the existing 96-byte buffer.
- Translate all 4,297 Battle Theater speaker-name slots across 1,031 scenes and 28 banks, including Roger. Reuse source-matched pilot display names and translate the eight AI labels.
- Preserve voice metadata, event selection, gameplay data, opaque archive tails and all earlier fixes. Add exhaustive caption/name readback, font-atlas previews, complete-disc preservation checks and clean-disc patch reconstruction.
- English inherited from SRW-Z is not newly proofread line by line. Emulator playback and timing verification remain pending.

## 0.3.14 — 2026-10-01 (local test candidate)

- Standardize Hundred Demon Empire to Hyakki Empire in all 23 installed occurrences: 16 story dialogue strings across four stages, five executable UI/chart/recap strings, and two briefing rows.
- Make Hyakki Empire canonical in the glossary, update 22 active/public English translation files, and normalize this faction name before future story layout. Preserve Hyakki Hundred as a distinct subgroup.
- Keep existing line breaks, text allocations, pointers, gameplay data and all prior fixes. Verify row widths never increase, all stage chunks and protected disc bytes remain intact, and the clean-disc patch reconstructs correctly.
- In-game verification remains pending.

## 0.3.13 — 2026-10-01 (local test candidate)

- Translate the shared combat forecast attack/counter icons to ATK/CNT and the support-defense components to S/D; the original numeric rank remains unchanged.
- Translate both remaining Getter Robo squad-name strings in stage chunks 18 and 40, preserving all four native pointer bindings. Hyakki Empire was already translated in the fixed stage headings.
- Preserve all other atlas pixels, palettes, sprite coordinates, stage commands, dialogue and previous fixes. Verify name capacities, all stage chunks, whole-disc changes and clean-disc patch reconstruction.
- In-game testing remains pending. Existing saves may retain old squad names; cold boot the new ISO and restart the affected mission or rename the squad where available.

## 0.3.12 — 2026-10-01 (local test candidate)

- Translate the reported Hyakki Soldier battle caption as "Damn you, Getter Robo... Die!" in all six indexed occurrences across three banks.
- Keep voice metadata, unrelated captions, opaque bank data and all earlier fixes intact. Check caption width, encoded buffer capacity, member readback, full-disc write boundaries and clean-source patch reconstruction.
- In-game visual verification remains pending.

## 0.3.11 — 2026-10-01 (local test candidate)

- Shorten the three Search headings to Search Item, Search Filter and Search Use so they stay clear of the fixed OK button legend.
- Audit all 57 unique ability descriptions in the shared Search help bank; reflow 26 overflowing descriptions within three lines and a conservative 510-unit width.
- Compact five longer descriptions without dropping their effects, activation requirements or targeting rules. Repair and Supply retain their squad-member effect and turn-start recovery.
- Preserve existing text allocations, pointers, executable instructions, gameplay data and all previous fixes. Add a font-based layout preview, protected-byte checks and clean-disc patch reconstruction. Emulator review remains pending.

## 0.3.10 — 2026-10-01 (local test candidate)

- Translate the six scripted Grendizer squad presets in stage chunks 18–21, addressing the Japanese name reported on the Experience panel.
- Preserve each preset's index, six member IDs, flags, all other stage data, dialogue and prior translations. The regular unit name was already English.
- Verify every stage chunk, protected name-field boundaries, ISO/runtime member reads, complete disc changes and clean-disc patch reconstruction. In-game verification remains pending.

## 0.3.9 — 2026-10-01

- Translate all 12 shared battle formation/attack banners, including TRI Formation, by reusing matching SRW-Z sprites.
- Translate the adjacent No Target, Can't Attack and (Range) warning sprites from the same reference build.
- Check every native rectangle and both used palettes before reuse; preserve Special Disc's unrelated texture nibbles, animation data and all earlier fixes.
- Add a guarded builder, pixel readback verification and clean-disc xdelta reconstruction. Emulator review remains pending.

## 0.3.8 — 2026-10-01 (local test candidate)

- Align all 18 Challenge Battle briefings: move the title/body 32 units left and reflow within a conservative 500-unit width, seven rows and the existing 56-byte line slots. Shorten two briefings without removing their mission details.
- Translate 81 distinct fixed squad headings at 1,012 occurrences across the stage archive, including all 58 Hyakki Empire labels. Include related factions, enemy names, unit groups and unknown-name markers using the existing English font.
- Preserve each 23-byte text field's preceding marker, following deployment fields, all stage commands, dialogue and reward logic. Preserve the v0.3.7 menu-reader fix.
- Check every installed label and briefing through the native-reader instruction model, all 68 stage chunks, complete ISO write boundaries and clean-disc patch reconstruction. In-game visual testing remains pending.

## 0.3.7 — 2026-10-01 (local test candidate)

- Fix stray gold glyphs under the Story Mode bonus heading. The shared token-aware menu reader previously copied ordinary text in two-byte steps; an odd-length English label could skip its null terminator and consume stale segment bytes. Consume ASCII one byte at a time and retain the native two-byte path for Japanese/private glyphs.
- Preserve native button, spacing and newline controls, including controls after odd-length English text. Move the bonus totals column from x400 to x352 to accommodate the native 12-cell Funds and 10-cell BS/PP padding.
- Add seven checks that execute the installed reader instructions, reproduce the original overread and verify the corrected bounds, controls and layout. Keep all earlier translations and reward calculations unchanged.
- Verify every planned ISO write and exact clean-disc xdelta reconstruction. In-game visual testing remains pending; cold boot this image instead of loading an older save state.

## 0.3.6 — 2026-10-01 (local test candidate)

- Install all 296 unique post-save/Special Theatre messages across all 57 scenes and 379 typed text references. Add 288 previously Japanese messages and retain the eight Rand/Mel translations from v0.3.5.
- Reuse the complete reviewed English set, with 43 source-checked compact fits for the narrower three-line box. Repack inside the original 23,312-byte text region; 21,323 bytes used. Preserve scene commands, speaker portraits, timing and the unrelated numeric-table address collision.
- Install 236 additional reviewed battle captions from candidate slices 960–1199 at 694 occurrences, including the reviewed compact corrections. Keep all earlier translations and voice metadata. Total installed indexed battle coverage is now 2,155 unique captions; 23,367 remain native.
- Execute the installed converter for every post-save message, check all text references and line bounds, and separately audit all 59,262 indexed battle records. Verify the whole image against planned writes and reconstruct its clean-disc patch. In-game visual testing remains pending.

## 0.3.5 — 2026-10-01 (local test candidate)

- Translate the complete eight-message Rand/Mel console-care conversation in Special Theatre/suspend scene 56, including speaker names, the Beater Services introduction, the chop joke and Mel's correction.
- Adapt the existing reviewed drafts to fit their original executable text slots. Balance lines within a conservative 400-unit width and three body rows, using the installed story converter.
- Execute the converter model for all eight messages and verify text-slot limits, line-parser bounds, source identity and typed scene pointers. Preserve all scene commands, portraits, timing, save behavior and earlier fixes.
- Build a local ISO and verify exact clean-disc patch reconstruction. In-game visual testing remains pending.

## 0.3.4 — 2026-10-01 (local test candidate)

- Translate the two reported SEED Destiny battle-demo captions: Sting's excited laugh and Shinn's taunt. Update their shared battle-caption records so normal battles also use the translations.
- Append the English strings within their existing caption banks, preserving all prior translations, native opaque data, voice metadata and executable code. Keep the one-line Shinn and two-line Sting layouts within the existing display limits.
- Audit all 59,262 indexed caption records: only the two selected strings change. Relocate the caption archive and segment table into empty reserved disc space and verify the finished ISO and clean-disc patch. Emulator visual testing remains pending.

## 0.3.3 — 2026-10-01 (local test candidate)

- Translate the six shared character setup labels using matching SRW Z artwork: RENAME, NAME, ALIAS (nickname), BORN (birthday), BLOOD (blood type) and OK.
- Reuse only verified native-matching tiles and identical palette banks. Keep texture dimensions, character data, portraits, button behavior and all previous fixes unchanged.
- Verify indexed texture roundtrip and unchanged pixels outside the six regions; inspect the resulting sheet. Verify every ISO byte outside the planned texture plane and exact clean-disc patch reconstruction. Emulator visual testing remains pending.

## 0.3.2 — 2026-09-30 (local test candidate)

- Translate all eleven shared Story Mode bonus-result fields: Funds, BS, PP, Parts, starting values, totals and the added-parts message.
- Give bonus headings and numeric totals fixed columns. Align the `---` markers across all four result pages, preserving the earlier cleared-stage confirmation layout.
- Keep v0.3.1's dialogue renderer fix, reward calculations, selectors, colors, row spacing and heap boundary unchanged. Extend the existing executable segment by 224 bytes; relocate the executable and COMPDATA safely inside reserved disc space.
- Verify all four bonus-panel tests and six story-renderer tests. Verify the whole ISO against the planned writes and reconstruct it exactly from the clean-disc xdelta. Emulator visual testing remains pending.

## 0.3.1 — 2026-09-30 (local test candidate)

- Address overlapping story dialogue reported in the chapter-7 Eiji scene. Enable the main SRW Z converter before Special Disc story layout, mapping ASCII to the installed two-byte English glyph codes while preserving explicit newlines, Japanese text and expanded names.
- Relocate the existing converter and its three native helper calls; change only 13 executable words. No dialogue wording, stage data, font artwork, memory allocation or heap boundaries change from v0.3.0.
- Include the converter in future story builds. Add machine-code tests for the screenshot, all printable ASCII, mixed Shift-JIS/control bytes, macro expansion, null input, idempotence and guarded writes. Check all 7,509 ordinary dialogue rows plus two silent occurrences.
- Verify the finished ISO differs only in the 13 planned words and that the clean-disc xdelta reconstructs it exactly. Normal story-builder preflight retains all 45 story chunks.
- Local candidate only: emulator rendering remains unverified. Cold boot the new image; a save state can restore the old executable code.

## Publication packaging — 2026-09-28

- Prepare v0.3.0 for the SRW-Z-Special-Disc GitHub repository with installation instructions, coverage, limitations and release notes modeled on the main SRW-Z project.
- Publish English-only review exports, excluding original script corpora, extracted assets, local receipts and private caches. Add an index audit and publication workflow.
- Document both DVD and single MODE1/2048 data-track CHD extraction; the local source uses the latter container.
- Match the catalog importer's core-file checksum scope; verify optional documentation assets separately on upload.
- Use Retro Trans canonical release metadata, full patch reconstruction and raw-image hash aliases. The v0.3.0 game bytes are unchanged; the distributed patch is re-encoded without local paths.

## 0.3.0 — 2026-09-27

- First build with English story dialogue, on top of 0.2.24 (all its
  non-story work retained). All 45 story chunks installed: 7,511 dialogue
  rows, 71 scene captions and the chunk-66 demo scene. See docs/BUILD_0.3.0.md.
- Text is packed inside each chunk's native Japanese text region and every
  pointer repointed and read back; 796 rows use independently reviewed
  shorter fits (86 review corrections) to keep boxes at three lines and
  chunks within budget. Labels that may be lookup keys stay native.
- STAGE.BIN grows to 548,272 bytes and moves to reserved disc
  space (ISO directory + VMAP updated); HB.BIN's chunk table is rewritten.
  Every other ISO byte equals 0.2.24. xdelta reconstruction verified.
- Rank titles follow the SRW Z rulings; name rules now also apply to fits.
- In-game rendering of story text is not yet verified.

## 0.2.24 — 2026-09-27

- Replace the shared squad Confirm/Cancel artwork with OK/Cancel image tiles.
- Translate the missing composed naming and formation help, preserving red
  emphasis and reserving measured gaps between the colored text pieces.
- Shorten two naming descriptions and both Join headers to fit their panels.
  Separate Sq from the live squad number and use action wording in the
  confirmation/cancellation report.
- Pass 16-entry independent meaning review, bounded component preflight and
  finished-disc audit. Verify exact patch reconstruction and all 313 recorded
  inputs; freeze a 317-entry input archive. Emulator testing remains pending.
  Story dialogue and game logic stay unchanged. See BUILD_0.2.24.md.

## 0.2.23 — 2026-09-27

- Apply SRW Z's indexed-image replacement method to 26 intermission, Bazaar,
  status-bar and scrolling-banner tiles. Reuse 15 matching donor tiles;
  preserve native palettes, button tinting and all unrelated graphics.
- Relocate the banner's English fragments into unused Special Disc texture
  space and align all 12 sprite records, titles and three digit styles.
  Keep the MISSION portion of both intermission headings in its native suffix
  region for composed headings; its in-game appearance remains unverified.
- Translate all three copies of the pictured Bazaar slogan to “Does willpower
  decide the outcome?” Preserve all other stage dialogue and gameplay bytes.
- Pass independent meaning review, component preflight and finished-disc audit.
  Verify exact patch reconstruction and all 308 recorded inputs; freeze a
  312-entry input snapshot. Emulator testing remains pending by user choice.
  See BUILD_0.2.23.md.

## 0.2.22 — 2026-09-27

- Translate the shared Challenge briefing confirmation to “Attempt this
  mission?” after independent meaning review. This late-table field was outside
  the earlier menu inventory and is shared by all 18 Challenge briefings.
- Center the question using the installed English font's 210-unit width.
  Change one 32-byte text slot and one final x-position instruction; preserve
  pointer selection, measurement/draw calls, Yes/No controls and all other data.
- Pass four focused checks covering the English selector target, centering,
  rejection of the original Japanese prompt and protection of adjacent bytes.
  Emulator testing remains pending by user choice. See BUILD_0.2.22.md.
- Verify the finished ISO and exact reconstruction from the 5,052,921-byte
  patch. The independent audit confirms the two intended changes and all
  earlier translations. Verify all 298 recorded inputs and preserve the
  302-entry input archive with exact readback.

## 0.2.21 — 2026-09-26

- Apply SRW Z's terrain micro-glyph technique to every one of the 11 native
  Air/Ground/Sea/Space rating rows. Replace ordinary-text labels with the
  existing AIR/GND/SEA/SPC full-width image cells, separated by full-width
  blank cells. Preserve the original seven-cell structure and 16-byte slots.
- Reuse the exact donor artwork and installed glyph renderer. Keep rating
  values, drawing coordinates, Japanese story glyphs, movement-only A/G/S
  fields and all other translations unchanged. No new code or art is injected.
- Independently approve all four meanings and validate exact donor pixels,
  empty spacer artwork, complete row coverage and protected executable bytes.
  Add six focused regression tests and an exact-art static preview. Emulator
  testing remains pending by user choice; see BUILD_0.2.21.md.
- Verify the finished ISO and exact reconstruction from the 5,052,912-byte
  patch. Only the eleven approved text slots differ from v0.2.20; every other
  translated archive and all VT1 textures match. Verify all 292 build inputs
  and preserve the 296-entry input snapshot with exact readback.

## 0.2.20 — 2026-09-26

- Translate five standalone squad suffixes to Sq and three fixed-width terrain
  markers to A/G/S (Air/Ground/Sea). Use Will for the cramped Morale footer label.
  Independently review all 13 text/template entries, including their encodings.
- Repair movement templates shortened by an earlier in-place translation.
  Preserve the native two-byte cells, four-byte number insertion, byte-eight
  terminator and six-byte terrain placeholder. Keep AirOnly/GndOnly/AirSea.
- Adjust seven coordinate words to separate the Forces count, slash, enemy
  count, Move label, movement value and Pilot label. Preserve count values,
  comparison colors, sorting, terrain eligibility and every gameplay instruction.
- Trace five native selector routines and verify 44 existing English labels:
  three formation names, three diagram labels, 22 settings descriptions,
  15 list headings and the Group Formation hint. These were already translated
  in 0.2.18; retained Japanese source strings are not active display targets.
- Pass seven focused regression tests, including all 1,101 movement/terrain
  combinations and rejection of the old shortened templates. Add a measured
  static preview. Story dialogue stays unchanged; emulator testing remains
  pending by user choice. See BUILD_0.2.20.md for finished-artifact verification.
- Verify the finished ISO and exact reconstruction from the 5,052,908-byte
  patch. Only the 20 approved executable spans differ from 0.2.19; every other
  translated member and all VT1 textures match. Verify all 285 build inputs and
  preserve the 289-entry input snapshot with exact readback.

## 0.2.19 — 2026-09-26

- Translate the reported victory and defeat conditions: “Defeat all enemies”
  and “An allied battleship is shot down”. Cover all 60 distinct condition
  texts at 114 pointer sites in 39 modules, including all 18 Challenges and
  the developer test module. Preserve 38 hidden “???” placeholders.
- Bind the category to native victory/defeat/extra table assignments, not
  dialogue punctuation. Redirect display pointers to persistent English
  memory, retaining all source strings, event commands and mission logic.
- Review every full translation before shortening; independently approve
  14 compact/layout variants, then apply glossary spelling. Preserve funds
  earned, deadlines, thresholds, reinforcement rules and deployment limits.
- Keep every group within four renderer rows and each line within 460 font
  units. Recompress all affected modules inside their original allocations.
- Add six scope/encoding/layout tests, final-disc pointer and glyph readback,
  and 39 static layout previews. Keep story dialogue unchanged and emulator
  testing pending by user choice. See BUILD_0.2.19.md for release validation.
- Verify the finished ISO and exact reconstruction from the 5,052,893-byte
  patch. Only STAGE and the executable differ from v0.2.18; all previous
  English-pool bytes and the entire VT1 texture archive match. Verify all
  277 build inputs and preserve the 281-entry input snapshot with readback.

## 0.2.18 — 2026-09-26

- Translate the pictured deployment hint and 95 related late-table menu entries.
  Five dynamic naming fragments remain native until their composition is verified.
- Translate all 12 names in the tournament roster: QF Group 1–8, Round 1 Losers,
  Argama, Minerva and King Beal. Redirect only 27 typed display-name pointers;
  preserve all dialogue, squad membership, positions and event commands.
- Translate New Squad, To Reserve, To Squads and Deployed in the squad word
  sheet. Preserve palette banks, all other sprites and archive geometry.
- Shorten only the squad screen heading to Squads, leaving space for NEXT.
  The Squad Setup menu command retains its existing wording.
- Independently review all 113 entries, including 20 approved compact forms.
  Apply glossary spelling after meaning review and freeze the rendered tiles.
- Add five negative/ownership tests and an independent final-disc audit.
  Verify exact reconstruction from the 4,815,171-byte patch and retain every
  VT1 byte from v0.2.17. The longest new hint is within the 560-unit limit.
  Verify all 263 receipt-listed inputs and freeze the 267-entry input snapshot.
  Emulator testing remains pending by user choice. See BUILD_0.2.18.md.

## 0.2.17 — 2026-09-26

- Translate all 21 episode-entry title slots: author 20 English images and
  preserve the already-English “at the risk of pride” image exactly.
- Translate the shared episode-number heading to “Ep.” while preserving all
  ten native digit tiles. Keep title/number selection and animation data intact.
- Independently review all 21 titles across 24 active stage bindings. Correct
  the native duplicate image for Prologue using its COMPDATA selector binding.
- Preserve full wording and center title images with the native pixel aspect.
  Keep original palettes, texture sizes, archive allocations and runtime tables.
  Two small allocations use fewer antialias shades without changing the words.
- Add independent artwork readback, pixel/overflow/compression guards, and a
  comparison with the previous release outside the 21 new texture spans.
- Verify the finished ISO and exact reconstruction from the 4,801,254-byte
  patch. All 254 receipt-listed inputs match; freeze and read back the
  258-entry, 10,864,640-byte input snapshot.
- Keep story dialogue and pending caption/suspend drafts untouched. Emulator
  testing remains pending by user choice. See BUILD_0.2.17.md for validation.

## 0.2.16 — 2026-09-26

- Translate all 13 globe location cards shown before dialogue, including
  Western Gallia Continent and the three Special Disc base/region additions.
  Bind every caption to its native image hash and reviewed full English text.
- Review all 13 native images independently; use Federation Forces for the
  general military term and apply the locked Domepolis spelling afterward.
- Center each full caption within its native 512×32 image. Preserve original
  palettes, English subtitles, map geometry, offsets, archive size, all other
  decoded bytes and all 188 unrelated compressed map members.
- Add pixel-orientation, packing and overflow guards plus independent final
  disc readback. Keep earlier translations and panel alignment unchanged.
- Verify the finished ISO, exact reconstruction from the 4,781,579-byte patch,
  and all 247 build inputs. Freeze a 10,843,583-byte input snapshot. A whole-disc
  comparison confirms only MAPMODEL differs from v0.2.15.
- Story dialogue and pending battle/suspend drafts remain untouched. Emulator
  testing remains pending by user choice. See BUILD_0.2.16.md for verification.

## 0.2.15 — 2026-09-26

- Align the episode-introduction and cleared-stage panels from the user's
  screenshots. Move headings and body labels to a shared left margin, and
  rewrap all six introduction pages within 500 units. Preserve every word,
  the nine-row page format and all eighteen Challenge briefings.
- Place the cleared-stage dashes and CLEAR! markers in a fixed column.
  Keep their native status logic, colors and row ownership. Other reward
  modes retain the original append path.
- Center the three known English confirmation questions using actual glyph
  advances, with native measurement as the fallback for other text or modes.
- Pass 48 bounded instruction-model and negative-guard cases across four test
  methods. Inspect two reconstructed previews using the actual Latin atlas.
  Final ISO/patch readback passes, including all six full paragraphs and the
  unchanged Challenge panels. Correct the auditor's comparison to use the
  established glossary spellings and previous-release words; preserve the
  original assembly receipt and record the verification-only hash change.
- Verify all 236 acceptance-receipt inputs and freeze them with the receipt
  and audits in a 10,824,067-byte snapshot. Exact patch reconstruction passes;
  all bytes outside planned writes remain native. Details are in BUILD_0.2.15.md.
- Keep the v0.2.14 translation coverage, including the pre-title demo fixes.
  The 236 newly reviewed caption drafts remain separate for the next translation
  build. Story dialogue is unchanged; emulator testing remains pending.

## 0.2.14 — 2026-09-26

- Add 239 independently reviewed battle captions at 547 occurrences from IDs 720-959.
  Retain caption 807 and every v0.2.13 release entry exactly. Coverage reaches
  1,917 identities / 4,870 occurrences; the translation remains incomplete.
- Approve three compact captions separately after full meaning review. All new
  captions fit two rows and the existing buffers; inspect actual-atlas previews.
- Pin independent review and compact-approval bytes, and reject malformed,
  empty or oversized layouts. All 56 independent preflight cases pass.
- Build the ISO and 4,491,757-byte patch. Exact reconstruction and independent
  final-disc readback pass. All 3,773,343,084 bytes outside planned writes remain
  native. Only SRVC caption and segment payloads differ from v0.2.13.
- Verify all 219 receipt-listed inputs and preserve them with the receipt and
  audits in a 10,599,960-byte snapshot. Story dialogue is unchanged; emulator
  testing remains pending by user choice.
- Establish the native suspend display path and parser limits in a read-only
  audit. Confirm that the existing English font hooks serve it and pass 419
  bounded spacing checks. Storage, visible capacity and integration remain unfinished.

### Unreleased drafts after 0.2.14

- Save two 80-ID slices for 960-1119: 157 new full drafts and three exact
  retentions across 458 assigned occurrences. Source, baseline and literal
  break checks pass. Independent meaning review now passes all 160 IDs;
  separate compact reviews approve 967, 980 and 1116 without losing meaning.
- Research the scoped Orguss addresses and King Gainer startup interference.
  Preserve caption 1104's omitted agents and full caption 1116 for review.
  All 219 receipt-listed v0.2.14 inputs remain unchanged after these saves.
- Author and independently review 1120-1199: 79 new full translations at
  243 occurrences, plus exact retention 1174 at two occurrences. Approve a
  separate compact 1122; preserve musical notes in 1145/1146 for font checking.
- Record sourced Detector II, Vascud Crisis and Gagundura terms, corrected
  Anemone/Dominic profile notes, and the scoped Library spelling follow-up.
  The combined unreleased batch has 236 new texts at 694 occurrences.
- Add a reproducible suspend substitution audit. All 296 encoded drafts omit
  the dollar byte used by all fourteen native dictionary keys; none expands
  under that dictionary. The 174-byte peak remains a requirement, not an
  approved storage capacity. Visible layout and installation remain pending.

## 0.2.13 — 2026-09-26

- Add 215 reviewed battle captions at 427 native occurrences from IDs 480-719.
  Preserve 24 baseline translations exactly. Total installed coverage reaches
  1,678 identities / 4,323 occurrences; the translation remains incomplete.
- Keep caption 600 native pending verified spelling of Gain's birth name.
  Earlier deferred captions 323 and 444 remain native.
- Apply three independently reviewed Library meaning fixes and six approved
  Overfrozen forms before the source-bound Overfreeze, METEOR and Hughes Gauli
  spelling pass. Compare all 4,995 Library fields against frozen v0.2.12:
  only the 16 intended fields change. Two menu terms change; Meteor music is
  protected. Narration wording and layout are unchanged.
- Preserve all pre-title demo fixes, including Koji's pictured Rocket Punch
  shout. Inspect reconstructed caption layouts using the actual Latin atlas;
  the complete release still fits the existing 96-byte caption buffers.
- Add guarded release merging, persistent reviewed Library corrections and
  receipt-input verification. Story dialogue is unchanged; emulator testing
  remains pending by user choice.
- Build the ISO and 4,486,385-byte xdelta. Exact patch reconstruction and
  independent final-disc readback pass; all 3,773,353,324 bytes outside planned
  writes remain native. Demo and narration archives match v0.2.12 exactly.
- Verify all 82 tool / 109 translation / 15 glossary input hashes and preserve
  them with the receipt and audits in a 10,036,282-byte input snapshot. Every
  archive member reads back exactly; external game/font dependencies stay external.

### Unreleased caption drafts after 0.2.13

- Save three 80-ID author slices for 720-959: 239 new full drafts and one exact
  retention across 550 native occurrences. Root source, baseline and literal
  break checks pass. Subsequent independent reviews are incorporated in 0.2.14.
- Keep full drafts754/768 for later compact-layout review and retain documented
  ambiguity and wordplay limitations. Add sourced terminology notes without
  changing the frozen release. All 206 v0.2.13 receipt inputs still match.

## 0.2.12 — 2026-09-26

- Add 231 independently authored and reviewed battle captions at 467 native
  occurrences, covering consecutive IDs 240-479 in three 80-row slices.
  Seven previously approved identities are retained. Installed coverage is
  1,463 identities / 3,896 occurrences; the translation remains incomplete.
- Keep caption 323 native because its coined term lacks a substantiated
  rendering. Preserve all 382 copies of production placeholder 444: both
  native caption fill paths skip it before reading its text. This static
  finding does not claim the prior caption clears or replace emulator testing.
- Apply Asakim Dowen and Raster Edge after meaning review: four prior caption
  identities, four Library fields, three menu fields, nine system labels and
  one narration record. Seven other Library fields adopt settled Domepolis.
  Source bindings protect unrelated names; all other words are retained.
- Replace one unsupported colon in caption 270 through an independently
  reviewed punctuation supplement. Full wording and the question are retained.
- Keep all pre-title demo fixes. Unrelated Library edits refresh dependency
  hashes only; every approved demo label, source binding and layout field must
  still equal the original reviewed manifest.
- Add frozen-baseline and unhandled-amendment guards for the next caption
  batch. Historical authors, reviews, release inputs and ISO files remain
  unchanged. Story dialogue is unchanged; emulator testing remains pending.
- Build the ISO and 4,482,107-byte xdelta; exact patch reconstruction and
  independent final-disc readback pass. All 3,773,363,564 unplanned bytes
  remain native, and all 76 tool / 99 translation / 14 glossary input hashes
  match the receipt. The pre-title demo archive is unchanged from v0.2.11.

### Battle-caption preparation after 0.2.12 (released in 0.2.13)

- Independently author and review the next three 80-ID slices, 480-719,
  covering all 496 native occurrences and their complete sequence context.
  Preserve 24 existing translations exactly. The consolidated candidates
  contain 215 new English captions at 427 occurrences; caption 600 remains
  native pending substantiated spelling of Gain's birth name.
- Preserve missing ranks, relationships, unfinished clauses and support
  direction. Resolve late-DESTINY Mu's native rank as Captain, and record
  METEOR / Overfreeze terminology with sources and a whole-corpus scan.
  Existing Library/menu spelling follow-ups are recorded, not applied yet.
- Independently review a compact version of caption 604 retaining the
  Citizens' Charter, Article 9 and Exodus Law alias. All 215 candidate texts
  pass two-row layout and encoding readback; the longest needs 89 of the
  existing 96 buffer bytes. The tilde uses the verified native glyph exception.
- Save the reviewed candidates separately from the release. They are not
  installed in v0.2.12. Preserve that build's receipt-listed inputs and final
  audits in a verified 9,536,238-byte input snapshot ZIP; external game/font
  dependencies are not bundled. Story dialogue and emulator status are unchanged.
- Check 15 distinct malformed/stale input scenarios. Fix compact approval
  validation to reject a string-valued false; boolean false also rejects.
  The real reviewed output remains unchanged after the guard correction.

## Unreleased — story dialogue translation (started 2026-09-26)

- Story dialogue is now in scope at the user's request. `tools/extract_story.py`
  exports 7,509 dialogue rows from STAGE chunks 1-67 (44 non-empty scenario
  chunks) into 117 slices of up to 80 rows, bound by chunk, native offset,
  source SHA-256 and absolute pointer sites (base 0x8045F0). Offset order
  matches script order in every chunk. Japanese source stays in the ignored
  cache; 773 other referenced strings (scene captions, conditions, map names)
  are exported separately for a later pass.
- `tools/story_glossary.py` merges all project glossaries (1,177 terms) for
  translators; `work/translation/en/story_speakers.json` maps all 277 speaker
  lines, with six generic-role overrides.
- `docs/STORY_TRANSLATION_BRIEF.md` defines the agent contract; outputs go to
  `work/translation/en/story/`. `tools/check_story.py` validates coverage,
  placeholders, ASCII and length. No ISO is built yet: relocation, wrapping
  and dialogue-box layout still need implementing and verifying.
- All 7,509 rows drafted in 117 slices (0 unresolved) by source-bound agents;
  `check_story.py` passes coverage, placeholder, `{tm}` and ASCII checks.
  Fourteen native runtime-value tags (＜ｔｍ＞…) are kept as `{tm}` markers and
  must be restored verbatim by the build.
- Independent meaning review of every row (`docs/STORY_REVIEW_BRIEF.md`):
  28 corrections, including reversed subjects, a conditional read as past,
  an invented condition, the colony-drop allusion, plural address, a
  misgendered group, and compact variants for seven overlong rows.
  `apply_story_review.py` rejects stale `was` values and writes
  `work/translation/en/story_reviewed/`; drafts stay immutable. One review
  file that covered 66 of 80 rows was rejected and redone.
- Terminology research (`work/glossary/story-research.json`): 108 terms, six
  rank recommendations and 277 speaker records (160 with established
  gender, 117 left unknown rather than guessed). Two proposals rested on
  katakana absent from the game text; Poe Aijee and Luzianna were re-verified
  against Gundam sources. The Saint Reagan proposal was not adopted: the
  reviewed glossary spelling Saint Regan stands.
- Name pass `tools/story_names.py` (after review, as BASE_RULES requires):
  reviewed spelling corrections plus 21 source-scoped rules in
  `work/glossary/story-name-rules.json`; each fires only when the native row
  contains the named term. 58 rows changed; output in
  `work/translation/en/story_final/`. Rank titles are unchanged pending a
  project decision.
- Rank titles follow the SRW Z rulings (E:/Projects/SRW Z name_sweep.py):
  大尉 Captain per character with Lt. Quattro/Lt. Amuro, 中尉 Lt. before a
  name, 少尉 Ensign, 准将 General. Scoped rules in story-name-rules.json;
  110 rows changed in total by the name pass.
- `tools/extract_story_extra.py` exports the remaining story text: 376
  unique strings at 621 occurrences (71 scene captions, 66 conditions and
  keyword descriptions, 190 labels, 46 inline-speaker lines of the chunk-66
  demo/Kanada tribute scene, 2 choice lists and the silent `$n` row the
  dialogue filter missed at two sites); 29 binary false positives excluded.
  All 376 translated (`work/translation/en/story_extra/A.json`, `B.json`,
  brief `docs/STORY_EXTRA_BRIEF.md`); keyword links written `{{Term}}` and
  matched to their label entries. Independent review checked every row
  (all 57 B conditions number by number): four corrections, including
  新西暦 as New Western Calendar (wiki) and the exact Lemures Test Type
  unit name. Reviewed output: `work/translation/en/story_extra_reviewed/`.
- Still pending: dialogue-box width measurement and
  wrapping, and the STAGE relocation writer. No story build exists yet.

## 0.2.11 — 2026-09-26

- Add 229 independently authored/reviewed battle captions at 1,114 native
  occurrences, after checking consecutive native IDs 0-239 and their full
  containing sequences. Total installed coverage: 1,232 identities / 3,429
  occurrences. The remaining 55,833 indexed occurrences stay native.
- Correct the earlier caption 169 from "ZAFT scum" to "ZAFT weaklings" through
  an explicit source-bound amendment. New drafts repair reversed support
  direction, bailout wording, a prized-asset idiom and stolen-machine wording.
- Bind candidate author/reviewer/source/glossary hashes before compilation;
  apply researched, source-scoped names after meaning review and preserve
  complete text during two-row layout. Document the workflow in
  `docs/BATTLE_CANDIDATE_BRIEF.md`.
- Preserve established Mach Band Shaker and Domepolis spellings after a
  whole-project scan. Normalize one earlier chart synopsis from "Dome Polis
  Katez" to "Domepolis Katez" and rewrap its complete prose.
- Retain v0.2.10's pre-title demo fixes. Story dialogue stays excluded from
  this active build; separate story drafts are preserved. Emulator acceptance
  remains pending by user choice. See `docs/BUILD_0.2.11.md` for final checks.

## 0.2.10 — 2026-09-26

- Fixes the separate pre-title battle-demo text reported on v0.2.9. Its
  series titles are TIM2 graphics in `BTL/OP.BIN`, and its speaker names are
  local crew records; changing regular COMPDATA names does not update them.
- Translates all 20 series-title graphics and 61 demo speaker-name fields
  using existing Library titles and exact pilot/display identities. Keeps
  native palettes, crew IDs, commands, animation data and segment offsets.
- Adds three independently reviewed Great Wheel Rocket Punch shout variants,
  including the pictured "Great Wheel Rocket Puuunch!". Battle coverage is
  now 1,003 captions at 2,315 occurrences. The previous 1,000 entries are
  unchanged; English captions remain relocated outside native strings.
- Adds demo parsing, source-bound translation data, static atlas previews
  and an independent final-disc preservation/readback audit. The name field
  is 20 bytes within a 32-byte crew record; numeric fields are not text padding.
- ISO and xdelta build pass final readback and exact patch reconstruction.
  All 3,773,388,140 bytes outside the 42 planned writes remain native; build
  dependencies match their recorded hashes. Earlier v0.2.9 outputs are retained.
- Emulator testing remains pending by user choice. Other unreviewed battle
  captions remain Japanese. Story translation work above is separate and
  is not installed by this non-story build.

## 0.2.9 — 2026-09-25

- Adds five independently reviewed save/load summaries, bringing coverage
  to 65 of 66 records. The remaining entry 27 preserves full meaning in its
  English draft but still needs four rows; the build retains native text.
- Corrects Takeshi Tsukikage in two Library fields using Ashi Productions'
  English cast. Whole-corpus scanning precedes native-scoped replacement.
  Previously released 60 recaps and 1,000 battle-caption texts are unchanged.
- Drafts and independently reviews all 296 suspend messages at 379 occurrences
  across 57 scenes, including seven Special Disc variants. Matches 289 native
  texts to main-game STAGE chunk 0 through typed command pointers. Preserves
  gameplay tips, prophecy clauses, character jokes and military-drill glosses.
- Adds source-bound extraction and review consolidation, terminology sources,
  and format notes. Suspend messages are not yet installed: buffer, encoding
  and display contracts still need verification. Story dialogue stays excluded.
- Save-summary follow-up merge rejects duplicate proposal IDs, stale reviews,
  bad correction preimages, unapproved edits and incorrect archive hashes.
  Emulator testing remains pending by user choice.
- Builds the ISO and 4,358,034-byte xdelta with exact patch reconstruction.
  All 3,774,186,636 unplanned bytes match the source; story chunks, native
  save data and all 57 suspend scenes are preserved. Build input hashes match
  all 63 tools, 77 translations and eight glossary files.
- Independent ISO readback passes for all 65 English recaps, 4,995 Library
  fields, 729 relocated targets and 2,312 translated caption occurrences.
  All 56,950 unreviewed caption occurrences and voice metadata remain native.

## 0.2.8 — 2026-09-25

- Adds the remaining 397 conflicting battle captions at 964 occurrences.
  The release contains all 877 disagreement rows and 123 new captions:
  1,000 texts at 2,312 occurrences. All fit the measured two-row layout.
- Restores omitted conditions, corrects reversed speakers and commands,
  preserves the full Double Reversal attack variant, and verifies Julie's
  gender and Sozo Haran's identity. The long unfinished proverb received an
  independent compact-wording review without losing its uncertainty.
- Applies source-scoped terms to 45 Library fields, 15 menu fields and seven
  chart summaries, including Orson, Solar Wing, Mechaboost, Musouken and
  Sigma Breast. Historical drafts and previous versioned build inputs are
  retained. The original 96-byte caption buffers remain sufficient.
- Built and independently verified the ISO and 4,358,313-byte xdelta. Exact
  patch reconstruction passes. All 3,774,186,636 unplanned bytes match the
  source; 56,950 unreviewed indexed captions and all voice metadata retain
  native data. Existing Library, menu, chart, recap and narration checks pass.
- Story dialogue remains excluded. Emulator testing remains pending by
  user choice. Other captions, suspend messages, recaps and artwork still
  require work; the full non-story goal remains active.

## 0.2.7 — 2026-09-25

- Adds 320 independently reviewed captions at 708 occurrences. Total English
  caption coverage is now 603 texts / 1,348 occurrences, with no layout deferrals
  in the reviewed release. Story dialogue remains excluded.
- Corrects reversed addresses, missing qualifications, atonement, reprimands
  and ambiguous referents. Two compact forms preserve full meaning and ranks;
  an ordinary Japanese farewell is translated as Goodbye.
- Applies researched names and ability terms to 148 Library fields, 52 menu/name
  fields and two Q&A pages. Corrects the inherited Barrge typo. Preserves the
  native identity of saber weapons and English family/given-name reordering.
- Adds regression checks for source-scoped names and records the native glyph
  mapping for the tilde vocal inflection. Versioned caption input and preview
  preserve the previous release's artifacts.
- Built and independently verified the ISO and 4,348,976-byte xdelta. Exact
  reconstruction passes. All 3,774,205,068 unplanned bytes match the clean disc;
  57,914 unreviewed caption occurrences and all voice metadata remain unchanged.
  Existing Library, menu, chart, recap and narration checks pass.
- Emulator testing remains pending by user choice. The full non-story goal
  remains active; other captions, suspend messages and artwork still need work.

### Drafts prepared after this release

- Reuse queue 480-639 has native-source authoring and independent reviews:
  160 captions at 437 occurrences. One cross-review correction restores the
  singular next opponent. These drafts are outside the 0.2.7 release and were
  subsequently normalized, laid out and included in 0.2.8.
- Follow-up research records Ray Beams versus Rey, Orson, Pain Shouter,
  Vegan Empire, Harry's named rank and the Chaos Leo spoken attack declaration.
  Whole-corpus variant scanning found further Library/menu candidates;
  native identity checks and the spelling pass were completed for 0.2.8.

## 0.2.6 — 2026-09-25

- Adds 283 reviewed battle captions at all 640 matching occurrences: 123 new
  captions and 160 reuse disagreements. Independent reviews check every native
  occurrence with adjacent context.
- Corrects missing facts and reversed support commands, then applies researched
  names. One compact taunt received another meaning check; every released
  caption fits two rows in full, without truncation.
- Appends English after native SRVC blocks and updates their index/SEG tables
  and both disc maps. Preserves voice metadata and all original block bytes
  except selected text-offset words. Unreviewed captions stay native.
- Adds format, relocation and independent readback checks, a corpus spelling
  inventory and static layout previews. Optional larger-buffer adapters pass
  instruction tests but are not installed: current captions fit 96 bytes.
- Emulator testing stays pending by user choice. Story dialogue is excluded;
  other captions, suspend messages and remaining artwork still need work.
- Built and independently verified the ISO and 4,340,681-byte xdelta. Exact
  patch reconstruction passes. All 3,774,219,404 unplanned disc bytes match
  the source; 58,622 unapproved indexed captions and all voice metadata remain
  unchanged. Existing Library, menu, chart, recap and narration checks pass.

## 0.2.5 — 2026-09-25

- Adds all ten English episode narration and journal entries. Full drafts
  were checked against all 130 native lines and paired context. Corrected
  ZEUTH's descriptor to "independent mobile force"; two compact variants
  received a further meaning check. Names are normalized after meaning edits.
- Expands length-delimited text and updates native allocation/offset tables,
  preserving every picture, music, timing, modifier and clip command. All
  entries retain thirteen lines; dates, signatures and attribution are intact.
- Adds strict container tests, source/review bindings, finished-ISO checks,
  a terminology supplement and ten reconstructed layout previews. Emulator
  testing remains pending by user choice. Story dialogue stays excluded.
- Built and independently verified the ISO and 3,166,877-byte xdelta. Patch
  reconstruction is exact; all ten narration texts read back with every
  nontext command intact. All 3,777,655,336 unplanned disc bytes match the
  clean image. Existing coverage, six native recap deferrals and story
  protection pass their checks. Older builds are unchanged.

## 0.2.4 — 2026-09-25

- Adds 60 English save/load summaries, including challenge objectives and
  literal developer placeholders. All 66 full drafts and compact alternatives
  received independent native-source meaning review. Applied nine corrections
  after the compact pass, then checked glossary spelling and display bounds.
- Six records remain native: IDs 2, 13, 17, 27, 44 and 53. Their full meanings
  exceed the three-row limit; they are explicitly deferred without truncation.
- Replaces the recap getter with a guarded 67-entry table in loaded English
  memory, and changes the two line strides to 256 bytes. Native fallback cells
  are preserved in the same wider record shape. HSFC and save-file layouts
  are unchanged; story dialogue remains excluded.
- Added exhaustive low-16-bit lookup tests, independent finished-ISO recap
  checks, a UI width profile, review hashes and glossary provenance notes.
- Built and independently verified the ISO and 3,161,438-byte xdelta. Patch
  reconstruction is exact; all 60 English recaps and six native deferrals
  read back correctly. All story chunks, HSFC and unplanned disc bytes are
  unchanged. Emulator acceptance remains pending by user choice.

## 0.2.3 — 2026-09-25

- Added all 110 main-game Scenario Chart summaries, completing the 131-summary
  chart. Reused donor candidates by complete native-text identity and followed
  the donor's relocated pointers instead of assuming matching byte offsets.
- Meaning reviewers checked all 110 entries and adjacent context. Applied 78
  corrections, including missing facts, reversed actions, mistaken characters,
  misgendered referents, and unsupported claims that characters had died.
- Applied names after meaning review. Corrected 129 Library fields and 36
  COMPDATA fields; protected unrelated actors and characters from ambiguous
  name replacements. Source-specific rules distinguish Freeden/Freedom,
  Four/Fa, Mel/Black Mail and fictional Ameria/real-world America.
- Relocated every new summary to loaded English memory. All fit eleven lines
  at the existing 560-unit limit. Native main-summary bytes remain preserved;
  only their typed pointer table is redirected. Story chunks 1–67 are retained.
- Saved the review notes, name research and binding metadata. Emulator
  testing remains pending by user choice; other in-scope surfaces remain work
  to do and are tracked in the scope ledger.
- Built and independently verified the ISO and 3,157,348-byte xdelta. Patch
  reconstruction is exact; 395 chart fields and 665 relocated texts read back
  correctly, with all story chunks and unplanned disc bytes unchanged.

## 0.2.2 — 2026-09-25

- Added 113 squad-name presets, preserving every squad's membership data.
- Added all 200 map labels. Reused 74 only after exact native-source matching;
  authored Special Disc changes and preserved SP future-map variant numbers.
- Added Scenario Chart text: 131 titles, 128 episode labels, 21 SP summaries and
  five control hints. Three route-node labels are intentionally empty.
- Relocated the complete English summaries to the loaded English segment,
  with a conservative 560-unit line width and eleven-line limit. Retained the
  native chart buffer, archive slot, and every byte of story chunks 1–67.
- Reviewed all 21 new summaries, 113 squad presets and six authored map labels
  for meaning. Corrected ambiguous referents and an unsupported fatal outcome.
- Applied glossary corrections across generated text: Earthgertz, Meeya,
  Medaiyu and Mischa, plus squad/map terminology. English chapter titles now
  use Wings to Dry Tears and Rosary of Grief instead of romanized Japanese.
- Clarified the active scope: only story dialogue is excluded. Battle captions
  and suspend messages remain work to do. Emulator testing stays pending.
- Inventoried 110 additional main-game summaries in the chart overlay; they
  remain native and are explicitly tracked for the next translation pass.
- Built and independently verified the ISO and 3,133,784-byte xdelta. The patch
  recreates the exact ISO; all 598 new fields and 555 relocated text targets
  read back correctly, with story chunks and unplanned disc bytes unchanged.

## 0.2.1 — 2026-09-25

- Added all 102 Strategy Q&A pages and 264 chapter/keyword fields, plus the
  shared tutorial record. Reviewed 22 changed pages against Special Disc.
- Corrected the help for absent SR Points, Parts-only Bazaar, replay rules,
  Extra Stage Continue, completion bonuses, and barrier EN costs.
- Translated all 24 fixed selection and briefing panels: Data Link, five
  episode introductions and eighteen Challenge Battle briefings. Preserved
  every objective, deadline, page size and archive slot.
- Reviewed newly authored Library entries and briefings for meaning. Corrected
  Mazinger Z's launch description, Toby's unspecified partner gender, and
  Another Side's chronology. Applied reviewed name spellings across components.
- Added a local glossary snapshot (1,078 inherited terms), researched additions,
  provisional-name notes, source links and spelling rules.
- Added screenshot measurements and clearly marked English asset/layout
  previews. Emulator validation remains pending by user choice.
- Built the ISO and 3,097,777-byte xdelta. Patch reconstruction matched the ISO
  hash; independent checks passed for 4,995 Library fields, 535 relocated text
  entries, 34,964 description lines and English segment/heap separation.
- Recorded remaining chart/narration, squad-name and embedded-artwork coverage
  explicitly. This candidate is not a claim that every Japanese surface is gone.

## 0.2.0 — 2026-09-25

- Added the supplied Library screenshots as UI references.
- Bound existing English robot, character, and keyword entries by native field
  identity. Reviewed Special Disc wording changes and translated new entries.
- Completed 4,995 Library text fields across 795 records, including both
  description variants. Story dialogue remains excluded.
- Ported the existing English menu glyph renderer using verified native code
  correspondence, relocated references, and separate heap space. Runtime testing
  remains pending at the user's request.
- Translated 5,521 menu/name fields and 2,362 executable UI fields, including
  Battle Viewer, Special Theater, unit/pilot/weapon names and music names.
- Reused verified Library and shared UI graphics, authored four mode headings,
  and added English compact Spirit/terrain labels with separate private glyphs.
- Built and verified the versioned ISO and xdelta patch. Relocated enlarged
  archives into verified empty disc space and updated ISO/VMAP entries together.
- Preserved story, battle and suspend dialogue, original font archive and all
  disc bytes outside the planned text/graphic changes.

## 0.1.0 — 2026-09-25

- Started English work with front-end graphics only, following the instruction
  to leave story dialogue for later.
- Translated 12 buttons in the title, Extra Stage, and Battle Viewer menus,
  covering all 60 native highlight/transition images.
- Reused SRW-Z's MIT-licensed ISO reader and Banpresto compression libraries.
  Added a separate Special Disc source contract and native TIM2 authoring.
- Added English label JSON, measured text bounds, source/font/asset hashes,
  frozen indexed pixels, and native/English atlas previews.
- Built a versioned ISO and xdelta patch. Verified strict decompression, native
  palettes and texture frames, fixed archive capacity, all protected disc bytes,
  unchanged ISO layout, and patch reconstruction of the exact output hash.
- Kept the executable, original font, story and battle dialogue, and gameplay
  behavior data unchanged. No upstream unlock/reward/skip modifications applied.
- Prepared an isolated PCSX2 instance without existing memory cards or texture
  replacements. Runtime validation is pending: Windows input failed with
  `GetCursorPos failed: Access is denied. (0x80070005)` and captures were black.
- Restricted native texture export to the three visually checked 512x512
  atlases; smaller heading texture layouts remain to be researched.

## Initial assessment — 2026-09-25

- Inspected the Special Disc workspace, local SRW Z projects, and dyzz/srwz-zh
  at commit `f6673b1edf697df3501fba3889e930815fd1b001`.
- Extracted the supplied CHD into a local MODE1/2048 source image and verified
  its whole-image SHA-256 and all 65 members against the upstream inventory.
- Added a read-only audit tool and reports for source identity, compression,
  original font compatibility, and English battle-caption reuse candidates.
- Recorded glossary disagreements, stale caption exports, and differing story
  exports without changing the original SRW Z projects.
- Documented Special Disc format differences and the recommended implementation
  order. No translation, runtime patch, playable build, or emulator test was made.
- Reserved **0.1.0** for the first actual test build; this audit is not a build.
