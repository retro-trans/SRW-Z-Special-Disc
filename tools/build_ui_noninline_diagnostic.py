"""v0.3.38: non-inline-field UI data on the booting v0.3.34 control.

Startup isolation only. Dry run unless --write. No source prose is exported.
"""
import argparse
import hashlib
import json

from sp_disc import ROOT, SOURCE, SOURCE_SHA, EXE, Disc, require, file_sha, sha
from build_native_code_diagnostic import make_patch
from build_archive_tables_diagnostic import verify_archives, table_ranges, DATA_START, DATA_END
from build_ui_data_diagnostic import POST_SAVE
from ps2_elf_layout import headers
from reuse_compdata import cstring

BASE_SHA = '8f5f53a849357b92049f1feb438907ed24e8bddba969b12c0d15f7bb5ef450c1'
BASE_EXE_SHA = 'e6fd104fda1ee0fc4c8de3ba27135d47097902023f2e970c9085d40051919892'
CONTROL_EXE_SHA = 'add315e0031ca143fcb61b7c745fae0372045ba7e15137463461bbab5903b59b'


def plan(base, control):
    failing,native = base.read(EXE),control.read(EXE)
    require(sha(failing) == BASE_EXE_SHA and sha(native) == CONTROL_EXE_SHA,
            'v0.3.37/control executable drift')
    require(len(failing) == len(native) and headers(failing) == headers(native), 'ELF layout drift')
    rows = json.loads((ROOT/'work/analysis/system-text-reuse.json').read_text(encoding='utf-8'))['changes']
    rows = sorted((r for r in rows if 'relocated_address' not in r), key=lambda r:r['offset'])
    payload = bytearray(failing)
    mask = set()
    fields = 0
    for r in rows:
        lo,hi = r['offset'],r['offset']+r['capacity']
        if failing[lo:hi] == native[lo:hi]:
            continue
        require(DATA_START <= lo < hi <= DATA_END and lo%4 == 0 and hi%4 == 0,
                'Inline field bounds/alignment drift')
        require(not any(lo < b and a < hi for a,b in POST_SAVE), 'Post-save field in UI group')
        source = cstring(native,lo)
        require(source is not None and sha(source[0]) == r['source_sha256'], 'Inline source binding drift')
        require(failing.find(b'\0',lo,hi) >= 0, 'Translated inline field lacks terminator')
        positions = set(range(lo,hi))
        require(mask.isdisjoint(positions), 'Overlapping inline fields')
        mask.update(positions)
        payload[lo:hi] = native[lo:hi]
        fields += 1
    require(fields == 2078, 'Inline field inventory drift')
    changed = [i for i in range(0,len(payload)-3,4) if payload[i:i+4] != native[i:i+4]]
    excluded = [i for i in range(0,len(payload)-3,4) if payload[i:i+4] != failing[i:i+4]]
    require(len(changed) == 169 and len(excluded) == 10141 and set(changed).isdisjoint(excluded),
            'Word partition drift')
    differences = {i for i in range(len(payload)) if payload[i] != native[i]}
    require(len(differences) == 449 and differences.isdisjoint(mask), 'Changed-byte inventory drift')
    combined = bytearray(payload)
    for at in excluded: combined[at:at+4] = failing[at:at+4]
    require(combined == failing, 'Partition does not reconstruct failing v0.3.37')
    restored = bytearray(payload)
    for at in changed: restored[at:at+4] = native[at:at+4]
    require(restored == native, 'Unexpected bytes outside retained group')
    require(payload[:DATA_START] == native[:DATA_START] and payload[DATA_END:] == native[DATA_END:],
            'Code or added pool changed')
    for lo,hi in POST_SAVE:
        require(payload[lo:hi] == native[lo:hi], 'Post-save group changed')
    for at,size,label in table_ranges():
        require(payload[at:at+size] == native[at:at+size], 'Archive table changed '+label)
    require(base.entries == control.entries and base.entries[EXE]['lba'] == 1836550 and
            base.entries[EXE]['size'] == len(payload) and EXE not in base.runtime, 'Boot/directory extent drift')
    return bytes(payload),changed,excluded,verify_archives(payload,base)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    args = parser.parse_args()
    base_path = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.37.iso'
    control_path = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.34.iso'
    target = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.38.iso'
    upgrade = ROOT/'work/output/SRWZ-SP-Diagnostic-v0.3.37-to-v0.3.38.xdelta'
    original_patch = ROOT/'work/output/SRWZ-SP-Diagnostic-v0.3.38-from-original.xdelta'
    base = Disc(base_path)
    payload,changed,excluded,checks = plan(base,Disc(control_path))
    print('v0.3.38: test 169 non-inline-field words; restore 2,078 translated inline fields.',flush=True)
    print(json.dumps(checks),flush=True)
    if not args.write:
        print('DRY RUN: no files written')
        return
    require(not any(p.exists() for p in (target,upgrade,original_patch)), 'Diagnostic output already exists')
    source_hash,target_hash,position = hashlib.sha256(),hashlib.sha256(),0
    offset = base.entries[EXE]['lba']*2048
    print('Writing image and checking complete v0.3.37 source...',flush=True)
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
    require(source_hash.hexdigest() == BASE_SHA, 'Wrong v0.3.37 image; output is not validated')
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
    receipt = dict(version='0.3.38',purpose='Startup isolation only; no gameplay or saving',
        source_sha256=BASE_SHA,target_sha256=digest,target_bytes=base.size,
        diagnostic_exe_sha256=sha(payload),retained_non_inline_words=len(changed),
        restored_inline_words=len(excluded),restored_inline_fields=2078,retained_changed_bytes=449,archive_checks=checks,
        whole_image_readback_verified=True,patches=patches,hardware_test='pending')
    target.with_suffix('.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(receipt,indent=2),flush=True)


if __name__ == '__main__':
    main()
