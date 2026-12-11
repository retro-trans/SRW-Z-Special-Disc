# v0.3.24 local test candidate

Base: v0.3.23. Build with `tools/build_schlan_supreme_combo.py --write --patch`.
The default invocation validates and previews the edits without writing a game image.

## Changes

- Six Schlan display/given-name fields across pilot records 753–755, five corresponding Battle Theater fields, and the related Schlan Opel encyclopedia mention.
- Supreme: native skill at executable file offset `0x3a8ec8`, eight-byte allocation. The following description and pointers are preserved. This matches the SRW Z reference translation.
- Combo: shared combination-attack class on word atlas page `0x20900`, rectangle `[208,64,255,88]`. Both native sprite references remain intact. Original palettes and pixels outside that rectangle remain unchanged.

The public specification contains English text, field identities and preimage hashes. Original dialogue is not exported. The builder verifies native pilot bindings, strict compression readback, the encyclopedia structure and all unchanged records, neighboring texture pixels, ISO/runtime member agreement, every planned disc write and clean-disc xdelta reconstruction.

The v0.3.20 Back Log screenshot predates the separate scrolling-copy correction in v0.3.22. That fix and v0.3.23's code-built Ignore Size/Pierce labels are retained without additional changes.

Outputs are in `work/output/`, with a JSON receipt recording hashes and verification results. This is a local candidate, not a published release. Emulator visual verification remains pending; check the four reported screens after booting this image.
