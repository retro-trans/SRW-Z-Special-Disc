"""v0.3.52: other four fields from the failing five-field UI group on v0.3.34.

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

BASE_SHA = '41abf2b7c55688903f434c43a4c4063c9e0526f8bb33618fe5123ab1da986882'
BASE_EXE_SHA = '4d6f23de1929ec86c66e290337772858cff07e4158126118868b839d544ce7e2'
BOOTING_SHA = 'bc6c2f4c96de3ebea069d35ea572ec015fa356721c3a6bd994ec5d60efe4ac79'
BOOTING_EXE_SHA = 'ad1ced6cf5b7e857be89b52b2417c77f7f88e2ee35395ecb25fac39ebb7274b8'
CONTROL_EXE_SHA = 'add315e0031ca143fcb61b7c745fae0372045ba7e15137463461bbab5903b59b'


def plan(base, control):
    failing,native = base.read(EXE),control.read(EXE)
    require(sha(failing) == BASE_EXE_SHA and sha(native) == CONTROL_EXE_SHA, 'v50/v34 executable drift')
    require(len(failing) == len(native) and headers(failing) == headers(native), 'ELF layout drift')
    rows = json.loads((ROOT/'work/analysis/system-text-reuse.json').read_text(encoding='utf-8'))['changes']
    rows = sorted((r for r in rows if 'relocated_address' not in r and
                   failing[r['offset']:r['offset']+r['capacity']] != native[r['offset']:r['offset']+r['capacity']]),
                  key=lambda r:r['offset'])
    require(len(rows) == 5, 'Full inline inventory drift')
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
        if lo != 0x3ad1f0: payload[lo:hi] = failing[lo:hi]
        previous_end = hi
    require([r['offset'] for r in rows] == [0x3ad1a0,0x3ad1c0,0x3ad1d8,0x3ad1f0,0x3ad220]
            and rows[3]['capacity'] == 48 and previous_end == 0x3ad2d0, 'Field inventory drift')
    require(combined == failing, 'Inline fields do not reconstruct v0.3.50')
    changed = [i for i in range(0,len(payload)-3,4) if payload[i:i+4] != native[i:i+4]]
    excluded = [i for i in range(0,len(payload)-3,4) if payload[i:i+4] != failing[i:i+4]]
    require(len(changed) == 55 and len(excluded) == 12 and set(changed).isdisjoint(excluded),
            'Word partition drift')
    require(sum(a != b for a,b in zip(payload,native)) == 216, 'Retained byte count drift')
    restored = bytearray(payload)
    for at in changed: restored[at:at+4] = native[at:at+4]
    require(restored == native, 'Unexpected bytes outside selected fields')
    restored = bytearray(payload)
    for at in excluded: restored[at:at+4] = failing[at:at+4]
    require(restored == failing, 'Half partitions do not reconstruct v0.3.50')
    require(payload[:DATA_START] == native[:DATA_START] and payload[DATA_END:] == native[DATA_END:],
            'Code or added pool changed')
    for lo,hi in POST_SAVE:
        require(payload[lo:hi] == native[lo:hi], 'Post-save group changed')
    for at,size,label in table_ranges():
        require(payload[at:at+size] == native[at:at+size], 'Archive table changed '+label)
    require(base.entries == control.entries and base.entries[EXE]['lba'] == 1836550 and
            base.entries[EXE]['size'] == len(payload) and EXE not in base.runtime, 'Boot/directory extent drift')
    booting = Disc(ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.51.iso').read(EXE)
    require(sha(booting) == BOOTING_EXE_SHA, 'Booting v51 executable drift')
    require(len(booting) == len(payload), 'Booting v51 size drift')
    require(all((p == n and b == f) or (p == f and b == n)
                for p,n,b,f in zip(payload,native,booting,failing)),
            'Complement overlaps booting group or fails v50 reconstruction')
    return bytes(payload),changed,excluded,verify_archives(payload,base)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    args = parser.parse_args()
    base_path = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.50.iso'
    control_path = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.34.iso'
    target = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.52.iso'
    upgrade = ROOT/'work/output/SRWZ-SP-Diagnostic-v0.3.51-to-v0.3.52.xdelta'
    upgrade_source = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.51.iso'
    original_patch = ROOT/'work/output/SRWZ-SP-Diagnostic-v0.3.52-from-original.xdelta'
    base = Disc(base_path)
    payload,changed,excluded,checks = plan(base,Disc(control_path))
    print('v0.3.52: test other four fields; restore checking-memory-card field.',flush=True)
    print(json.dumps(checks),flush=True)
    if not args.write:
        print('DRY RUN: no files written')
        return
    require(not any(p.exists() for p in (target,upgrade,original_patch)), 'Diagnostic output already exists')
    source_hash,target_hash,position = hashlib.sha256(),hashlib.sha256(),0
    offset = base.entries[EXE]['lba']*2048
    print('Writing image and checking complete v0.3.50 source...',flush=True)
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
    require(source_hash.hexdigest() == BASE_SHA, 'Wrong v0.3.50 image; output is not validated')
    digest = target_hash.hexdigest()
    print('Verifying complete image readback...',flush=True)
    require(target.stat().st_size == base.size and file_sha(target) == digest, 'Image readback mismatch')
    disc = Disc(target)
    require(disc.read(EXE) == payload and disc.entries == base.entries, 'Executable/directory readback mismatch')
    require(disc.read('SYSTEM.CNF') == base.read('SYSTEM.CNF') and disc.read('VMAP.DAT') == base.read('VMAP.DAT'),
            'Boot configuration or runtime map changed')
    require(verify_archives(payload,disc) == checks, 'Archive readback mismatch')
    patches = [make_patch(upgrade_source,target,upgrade,BOOTING_SHA,digest),
               make_patch(SOURCE,target,original_patch,SOURCE_SHA,digest)]
    receipt = dict(version='0.3.52',purpose='Startup isolation only; no gameplay or saving',
        source_sha256=BASE_SHA,target_sha256=digest,target_bytes=base.size,
        diagnostic_exe_sha256=sha(payload),retained_inline_words=len(changed),
        excluded_inline_words=len(excluded),retained_inline_fields=4,excluded_inline_fields=1,
        retained_changed_bytes=216,selection='other four fields, excluding checking-memory-card at 0x3ad1f0',archive_checks=checks,
        whole_image_readback_verified=True,patches=patches,hardware_test='pending')
    target.with_suffix('.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(receipt,indent=2),flush=True)


if __name__ == '__main__':
    main()
