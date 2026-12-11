# v0.3.31 — reserved-memory boot diagnostic

Hardware follow-up, 2026-12-01: [issue #1's tester](https://github.com/retro-trans/SRW-Z-Special-Disc/issues/1#issuecomment-7301540495) confirms that the original-disc control patch boots on the setup where v0.3.33 remains black. They report a freeze when selecting the story menu. This is a separate post-startup symptom, not evidence that this diagnostic is playable.

Packaging follow-up, 2026-12-01: `tools/build_original_0331.py` adds a direct original-disc patch for a same-setup startup control alongside v0.3.33. The target image is unchanged. Complete reconstruction passed; patch size 45,597,942 bytes and SHA-256 `c2c4aa6f4886d19f973531a8d464586905ec60ac2625cbaeba204a63fba870e9`. This does not change the Library limitation or authorize gameplay testing.

Date: 2026-11-16. Local diagnostic; not a public release or playable translation.

## Hardware follow-up — 2026-11-29

The tester explicitly confirmed version 0.3.31 for their report of a freeze when opening a Library/glossary entry after starting a fresh game. They tentatively remember "faith" and also describe mech information, so the precise entry/screen remains uncertain. Reaching that screen confirms this diagnostic passed startup on the reported OPL/internal-drive setup. It does not establish gameplay usability.

FAITH exists as `KW/22/WORD`. A read-only audit of the installed images found that all 795 records pass strict read, size, wrapper and padding checks with v0.3.29's matching tables, while none pass all those checks with v0.3.31's intentionally restored native tables. For FAITH, the valid English range is 17,648..18,320 with decoded size 1,488; v0.3.31 instead uses 13,568..14,160 and size 1,120, which fails decompression. This explains a concrete Library incompatibility in the diagnostic, without proving which record the tester opened.

The boot result shifts the next isolation step to English hooks and modified main-segment data. See `BUILD_0.3.32.md`. The extra segment/heap layout alone did not prevent startup in v0.3.31; that does not exclude interactions with English code in v0.3.29.

## Evidence motivating this test

The unpatched game and v0.3.30 (native executable, translated data) boot on the tester's OPL/internal-drive setup. v0.3.29 does not. v0.3.30 retained the v0.3.29 executable LBA, so that relocation alone does not explain the black screen. The v0.3.30 missing dialogue and reported Library freeze are consistent with the deliberately removed English support and translated index tables.

## Exact variant

Start from v0.3.29. Keep its executable file size, ISO location, ELF headers, added English segment and all translated external data. Replace the original main segment's file-backed payload (`0x980..0x3CB700`) with the Japanese bytes, except for the three words that reserve memory for the added segment:

| File offset | Purpose | Value retained from v0.3.29 |
| --- | --- | --- |
| `0xB50` | InitHeap high half at VA `0x1001D0` | `0x3C040084` |
| `0xB58` | InitHeap low half at VA `0x1001D8` | `0x2484D600` |
| `0x34F0B4` | libkernel break | `0x0083D600` |

The English segment remains at VA `0x81C970`, ending at `0x83D30C`, below heap base `0x83D600`. The original BSS clear still stops at `0x81C600`. The builder verifies every word of the main payload differs from Japanese only at those three offsets, and that the ELF layout and added segment remain identical to v0.3.29. English hooks and translated executable tables remain absent.

Unlike v0.3.30, this restores the extra load segment and its heap reservation. It is a grouped test of these necessary companion changes, not proof about either one alone.

## Tester instructions

Apply `SRWZ-SP-Diagnostic-v0.3.29-to-v0.3.31.xdelta` to **v0.3.29**, not v0.3.30 or the original Japanese image. Create a separate output and launch that installation fresh with the same OPL settings.

Report only whether it stays black, shows a logo, or reaches the title/menu. Do not enter Library, start gameplay or save. Missing/incorrect text and Library failures can still occur because this remains an intentionally mixed build.

## Interpretation

- If it boots, loading the English segment and reserving its heap space are sufficient for startup in this native-code variant; next isolate English hooks and modified executable data/tables.
- If it stays black, focus on the restored ELF layout, segment loading and heap reservation, including their interactions with the translated pointer pool. This does not identify a specific loader instruction or prove a heap fault by itself.

## Verification

Builder: `python tools/build_reserved_boot_diagnostic.py --write`; without `--write`, it checks the plan only. The input executable and native reference are hash-pinned. Output generation allows only the executable extent to change, verifies the complete source and output hashes, preserves all directory entries and boot/runtime maps, and reconstructs the complete image from the xdelta. The hardware follow-up above confirms startup, with a reported Library freeze.

Completed: complete-image readback and xdelta reconstruction passed. The image remains 3,791,781,888 bytes.

- ISO SHA-256: `94f7a63cd80b33ab96239e5d3b9eaf9b76af348d5cecd643802c794328c0b49d`.
- Patch size: 48,642 bytes.
- Patch SHA-256: `9aad8cbe1eb7fdb8cc26b241c0f1fda8aae49ae4637432ea040cedc44d76e867`.
