"""v0.3.37: complementary UI data diagnostic, with native text pointers.

Startup isolation only. Dry run unless --write. No source prose is exported.
"""
import argparse
import hashlib
import json
import struct

from sp_disc import ROOT, SOURCE, SOURCE_SHA, EXE, Disc, require, file_sha, sha
from build_native_code_diagnostic import make_patch
from build_archive_tables_diagnostic import verify_archives, table_ranges, DATA_START, DATA_END
from build_ui_data_diagnostic import POST_SAVE
from build_ui_pointers_diagnostic import plan as pointer_plan
from ps2_elf_layout import headers
from reuse_compdata import cstring

BASE_SHA = 'b79a8dba574b1e9ba6d790fcf85962f9db5407733340484692ac947c73c22ee3'
BASE_EXE_SHA = '406e5632cf362057133ed8d9ff823d794d1190e5a790da37a20cb56d7040c723'


def plan(base, control, ui):
    current, native, full_ui = base.read(EXE), control.read(EXE), ui.read(EXE)
    require(sha(current) == BASE_EXE_SHA, 'v0.3.36 executable drift')
    # Reuse the source-bound pointer partition and its pinned v34/v35 inputs.
    expected, pointer_sites, other_sites, checks = pointer_plan(ui,control)
    require(current == expected, 'v0.3.36 does not match pointer-only partition')
    payload = bytearray(full_ui)
    private_glyph_cells = []
    for at in pointer_sites:
        payload[at:at+4] = native[at:at+4]
        address = struct.unpack_from('<I',native,at)[0]
        target = address-0xff680
        old_text, retained_text = cstring(native,target), cstring(payload,target)
        require(old_text is not None, 'Original text target invalid')
        if retained_text != old_text:
            # Soul's name and abbreviation share a cell. The compact-label
            # patch changes it to private glyph 0x85cb (port_compact_labels.py).
            # Keep this in the exact complementary group rather than silently
            # restoring an extra word or treating custom glyphs as CP932 prose.
            require(at == 0x355660 and address == 0x4a90c0 and
                    len(old_text[0]) == 2 and payload[target:target+3] == b'\x85\xcb\0',
                    'Unexpected changed original text target')
            private_glyph_cells.append(target)
    require(private_glyph_cells == [0x3a9a40], 'Shared private-glyph inventory drift')
    changed = [at for at in range(0,len(payload)-3,4) if payload[at:at+4] != native[at:at+4]]
    require(changed == other_sites and len(changed) == 10310, 'Complement partition drift')
    require(set(changed).isdisjoint(pointer_sites), 'Partitions overlap')
    # The two disjoint changes must compose byte-for-byte to the failing v35.
    combined = bytearray(payload)
    for at in pointer_sites:
        combined[at:at+4] = current[at:at+4]
    require(combined == full_ui, 'Complement reconstruction mismatch')
    restored = bytearray(payload)
    for at in changed:
        restored[at:at+4] = native[at:at+4]
    require(restored == native, 'Unexpected bytes outside complementary group')
    require(payload[:DATA_START] == native[:DATA_START] and payload[DATA_END:] == native[DATA_END:],
            'Code or added pool changed')
    require(headers(payload) == headers(current), 'ELF metadata changed')
    for lo,hi in POST_SAVE:
        require(payload[lo:hi] == native[lo:hi], 'Post-save group changed')
    for at,size,label in table_ranges():
        require(payload[at:at+size] == native[at:at+size], 'Archive table changed '+label)
    require(base.entries == ui.entries == control.entries, 'Directory control mismatch')
    require(verify_archives(payload,base) == checks, 'Archive control mismatch')
    return bytes(payload), changed, pointer_sites, checks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    args = parser.parse_args()
    base_path = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.36.iso'
    control_path = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.34.iso'
    ui_path = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.35.iso'
    target = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.37.iso'
    upgrade = ROOT/'work/output/SRWZ-SP-Diagnostic-v0.3.36-to-v0.3.37.xdelta'
    original_patch = ROOT/'work/output/SRWZ-SP-Diagnostic-v0.3.37-from-original.xdelta'
    base = Disc(base_path)
    payload,changed,excluded,checks = plan(base,Disc(control_path),Disc(ui_path))
    print('v0.3.37: test 10,310 other UI words on v0.3.34; keep 277 text pointers native.',flush=True)
    print(json.dumps(checks),flush=True)
    if not args.write:
        print('DRY RUN: no files written')
        return
    require(not any(p.exists() for p in (target,upgrade,original_patch)), 'Diagnostic output already exists')
    source_hash,target_hash,position = hashlib.sha256(),hashlib.sha256(),0
    offset = base.entries[EXE]['lba']*2048
    print('Writing image and checking complete v0.3.36 source...',flush=True)
    with base_path.open('rb') as source,target.open('xb') as output:
        while block := source.read(8 << 20):
            source_hash.update(block)
            expected = bytearray(block)
            lo,hi = max(position,offset),min(position+len(block),offset+len(payload))
            if lo < hi:
                expected[lo-position:hi-position] = payload[lo-offset:hi-offset]
            output.write(expected)
            target_hash.update(expected)
            position += len(block)
    require(source_hash.hexdigest() == BASE_SHA, 'Wrong v0.3.36 image; output is not validated')
    digest = target_hash.hexdigest()
    print('Verifying complete image readback...',flush=True)
    require(target.stat().st_size == base.size and file_sha(target) == digest, 'Image readback mismatch')
    disc = Disc(target)
    require(disc.read(EXE) == payload and disc.entries == base.entries, 'Executable/directory readback mismatch')
    require(disc.read('SYSTEM.CNF') == base.read('SYSTEM.CNF') and disc.read('VMAP.DAT') == base.read('VMAP.DAT'),
            'Boot configuration or runtime map changed')
    require(verify_archives(payload,disc) == checks, 'Archive readback mismatch')
    patches = [make_patch(base_path,target,upgrade,BASE_SHA,digest),
               make_patch(SOURCE,target,original_patch,SOURCE_SHA,digest)]
    receipt = dict(version='0.3.37',purpose='Startup isolation only; no gameplay or saving',
        source_sha256=BASE_SHA,target_sha256=digest,target_bytes=base.size,
        diagnostic_exe_sha256=sha(payload),other_ui_words_restored=len(changed),
        relocated_ui_pointer_words_excluded=len(excluded),
        retained_shared_private_glyph_cell='0x3a9a40',archive_checks=checks,
        whole_image_readback_verified=True,patches=patches,hardware_test='pending')
    target.with_suffix('.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(receipt,indent=2),flush=True)


if __name__ == '__main__':
    main()
