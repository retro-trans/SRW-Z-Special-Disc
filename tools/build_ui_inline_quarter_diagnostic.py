"""v0.3.41: first 520 fields of the failing 1,039-field UI group on v0.3.34.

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

BASE_SHA = 'a88d5906560b1f0b39b4b70dc6151fac501d19935700a491b702b850bacfc65e'
BASE_EXE_SHA = 'c7f13dd34f6510c205b404d97442e47c6ffe5f04bb4a0040e844c1f2ecba0653'
CONTROL_EXE_SHA = 'add315e0031ca143fcb61b7c745fae0372045ba7e15137463461bbab5903b59b'


def plan(base, control):
    failing,native = base.read(EXE),control.read(EXE)
    require(sha(failing) == BASE_EXE_SHA and sha(native) == CONTROL_EXE_SHA, 'v40/v34 executable drift')
    require(len(failing) == len(native) and headers(failing) == headers(native), 'ELF layout drift')
    rows = json.loads((ROOT/'work/analysis/system-text-reuse.json').read_text(encoding='utf-8'))['changes']
    rows = sorted((r for r in rows if 'relocated_address' not in r and
                   failing[r['offset']:r['offset']+r['capacity']] != native[r['offset']:r['offset']+r['capacity']]),
                  key=lambda r:r['offset'])
    require(len(rows) == 1039, 'Full inline inventory drift')
    payload,combined = bytearray(native),bytearray(native)
    previous_end = 0
    for index,r in enumerate(rows):
        lo,hi = r['offset'],r['offset']+r['capacity']
        require(DATA_START <= lo < hi <= DATA_END and lo%4 == hi%4 == 0 and lo >= previous_end,
                'Inline capacity/overlap drift')
        require(not any(lo < b and a < hi for a,b in POST_SAVE), 'Post-save field in UI split')
        source = cstring(native,lo)
        require(source is not None and sha(source[0]) == r['source_sha256'], 'Inline source binding drift')
        require(failing.find(b'\0',lo,hi) >= 0, 'Translated field lacks terminator')
        combined[lo:hi] = failing[lo:hi]
        if index < 520: payload[lo:hi] = failing[lo:hi]
        previous_end = hi
    require(rows[0]['offset'] == 0x375cb0 and rows[519]['offset']+rows[519]['capacity'] == 0x3b2a88 and
            rows[520]['offset'] == 0x3b2a90 and previous_end == 0x3b7784, 'Split boundary drift')
    require(combined == failing, 'Inline fields do not reconstruct v0.3.40')
    changed = [i for i in range(0,len(payload)-3,4) if payload[i:i+4] != native[i:i+4]]
    excluded = [i for i in range(0,len(payload)-3,4) if payload[i:i+4] != failing[i:i+4]]
    require(len(changed) == 4296 and len(excluded) == 2006 and set(changed).isdisjoint(excluded),
            'Word partition drift')
    require(sum(a != b for a,b in zip(payload,native)) == 16392, 'Retained byte count drift')
    restored = bytearray(payload)
    for at in changed: restored[at:at+4] = native[at:at+4]
    require(restored == native, 'Unexpected bytes outside selected fields')
    restored = bytearray(payload)
    for at in excluded: restored[at:at+4] = failing[at:at+4]
    require(restored == failing, 'Half partitions do not reconstruct v0.3.40')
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
    base_path = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.40.iso'
    control_path = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.34.iso'
    target = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.41.iso'
    upgrade = ROOT/'work/output/SRWZ-SP-Diagnostic-v0.3.40-to-v0.3.41.xdelta'
    original_patch = ROOT/'work/output/SRWZ-SP-Diagnostic-v0.3.41-from-original.xdelta'
    base = Disc(base_path)
    payload,changed,excluded,checks = plan(base,Disc(control_path))
    print('v0.3.41: test first 520 complete inline fields; restore the other 519.',flush=True)
    print(json.dumps(checks),flush=True)
    if not args.write:
        print('DRY RUN: no files written')
        return
    require(not any(p.exists() for p in (target,upgrade,original_patch)), 'Diagnostic output already exists')
    source_hash,target_hash,position = hashlib.sha256(),hashlib.sha256(),0
    offset = base.entries[EXE]['lba']*2048
    print('Writing image and checking complete v0.3.40 source...',flush=True)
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
    require(source_hash.hexdigest() == BASE_SHA, 'Wrong v0.3.40 image; output is not validated')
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
    receipt = dict(version='0.3.41',purpose='Startup isolation only; no gameplay or saving',
        source_sha256=BASE_SHA,target_sha256=digest,target_bytes=base.size,
        diagnostic_exe_sha256=sha(payload),retained_inline_words=len(changed),
        excluded_inline_words=len(excluded),retained_inline_fields=520,excluded_inline_fields=519,
        retained_changed_bytes=16392,selection='first 520 of 1039 fields by original file offset',archive_checks=checks,
        whole_image_readback_verified=True,patches=patches,hardware_test='pending')
    target.with_suffix('.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(receipt,indent=2),flush=True)


if __name__ == '__main__':
    main()
