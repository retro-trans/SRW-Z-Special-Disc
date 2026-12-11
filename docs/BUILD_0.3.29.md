# v0.3.29 — PS2 loader compatibility test

Date: 2026-11-16. Based on local v0.3.28, retaining its cumulative translation and UI fixes. **Hardware follow-up: the user reports that v0.3.29 still produces a black screen. The packaging change did not resolve the reported failure.** No public release was created.

## Report and evidence

The user relayed that the latest public release does not work on PS2 hardware. GitHub identifies that release as v0.3.20. The reporter subsequently clarified that booting produces a black screen and that they use OPL with an internal drive. They have not tried the unpatched Japanese image. The OPL version and console model remain unknown; the symptom alone does not confirm the cause.

The public patch was decoded as a stream and the entire reconstructed image matched SHA-256 `414c0228a9bf23caeeb697aacda6cf69a9bfc95d2fb88dc6ab0a2b31309053f6`. Its extracted executable is 4,112,652 bytes, SHA-256 `74c592e4e6e145d92ac777d859fa82c1ccb5121868d7f9a4e799806a9ef6eb9d`.

The original file-backed segment ends at file offset `0x3CB700`. The English segment starts at `0x3CB770`, within the same 64 KiB read block. The [PS2SDK LOADFILE implementation](https://github.com/ps2dev/ps2sdk/blob/699ad5431159d79ba336abbd9e7564b82530f61e/iop/system/loadfile/src/eeelfloader.c#L302) rotates its read buffer after a transfer. At this segment transition, a model of that implementation selects an older buffer without reading the required block again. The proposed source range is outside the selected buffer. [OPL's LoadElf wrapper](https://github.com/ps2homebrew/Open-PS2-Loader/blob/master/ee_core/src/modmgr.c#L172) delegates ELF loading to LOADFILE RPC. This makes the layout a plausible cause of a boot failure; it does not identify the reporter's loader implementation or prove the cause on their console.

## Packaging change

- English segment file offset: `0x3CB770` → `0x3D0070`.
- Inserted gap: 18,688 zero bytes; four final zero bytes provide a complete final 16-byte file block.
- Preserve the segment's 128-byte file/virtual-address congruence.
- Update only its file offset and the empty terminal marker's file offset in ELF metadata.
- Preserve all file-backed payload bytes, RAM mappings, BSS sizes, heap addresses, entry point, instructions and text.
- Relocate the enlarged boot executable into checked empty disc space and update its ISO directory entry. SYSTEM.CNF remains unchanged.

`tools/ps2_elf_layout.py` owns the layout transformation and loader model. `tools/test_ps2_elf_layout.py` verifies the native control, reproduces the old public/local failure, checks corrected loading at 4/8/16/32/64 KiB read sizes, compares loaded payload bytes, and tests exact unpack/repack, idempotence and rejection of damaged padding. These are model and binary checks, not BIOS execution or physical-console tests.

Build with `python tools/build_ps2_elf_layout.py --write --patch`. Outputs and the verification receipt are under `work/output/SRW Z Special Disc English v0.3.29.*`.

## Completed build verification

- Two focused tests passed, covering both old executables, the original control and all five read-buffer sizes.
- ISO and runtime reads agree on the enlarged executable (4,131,344 bytes at LBA 1,836,550).
- Whole-disc comparison passed: only the planned executable relocation and directory-entry changes differ from v0.3.28.
- Clean-disc xdelta reconstruction matched the candidate image exactly.
- ISO: 3,791,781,888 bytes; SHA-256 `0b0efcdb5783f2b2f53c146324d3fd6b1aafd03cbb51fb646b8824911dd99cec`.
- Patch: 45,596,406 bytes; SHA-256 `bf2811511b0415405d74a557a7d6cb2606dfd71d5eb11b81bc0b45ba49b2b55e`.
- Emulator and physical-console verification remain pending. No public release was created.

## Standalone public-version upgrade

At the user's request, `tools/build_upgrade_0320_0329.py` creates only an upgrade xdelta from the exact published v0.3.20 image. It does not publish a release or change the catalog.

- File: `work/output/SRWZ-SP-English-v0.3.20-to-v0.3.29.xdelta`.
- Size: 23,806,961 bytes.
- SHA-256: `8612a10f8f8c046eaf230a44adacc580fc5e287019a5414d45bc42b3021a1878`.
- Source: public v0.3.20, SHA-256 `414c0228a9bf23caeeb697aacda6cf69a9bfc95d2fb88dc6ab0a2b31309053f6`.
- Reconstructed output: 3,791,781,888 bytes, matching the v0.3.29 SHA-256 above. Verification passed.
- Apply to the published v0.3.20 image, not the original Japanese disc or another local build.

## Future editing

This is a final ELF packaging step. Legacy tools use canonical fixed file offsets for the English segment. Before applying those tools to a packed executable, call `unpack_for_editing`; afterward, call `apply` again. Do not edit the old file offset directly in the packed executable. The unpack operation restores the original executable exactly and checks all packaging padding before removing it.

## Console acceptance still needed

After the v0.3.20-to-v0.3.29 upgrade was supplied, the user reported "still black screen". Loading is through OPL from an internal drive. Whether the original disc boots on the same setup remains untested. Do not describe this candidate as a successful PS2 fix.

Follow-up read-only audit found:

- SYSTEM.CNF and the executable entry point are unchanged.
- In the first 4 KiB of native executable code, only the two previously documented heap-base instructions differ.
- The native startup BSS clear remains unchanged and ends at `0x81C600`, before the English segment at `0x81C970`. The segment ends at `0x83D30C`, below the reserved heap at `0x83D600`.
- `IOPRP310.IMG` is byte-identical to the original.
- COMPDATA strictly decompresses to the same 652,800-byte allocation as the original.
- All 353 SRVC.SEG boundaries remain 16-byte aligned, as in the original. This does not establish safety of every internal field.
- The loader model still passes; this is now explicitly insufficient to predict the reported console result.

These checks narrow the investigation but do not establish the cause. The local audit receipt is `work/cache/hardware-compatibility/v0.3.29-failed-boot-audit.json`. No additional speculative patch has been issued.

The tester subsequently confirmed that the unpatched Japanese image boots using the same setup. The failure is specific to the patched image or its installation. Proceed with the executable isolation documented in `BUILD_0.3.30.md`; the OPL version and console model remain unknown. Do not publish v0.3.29 as hardware-compatible.
