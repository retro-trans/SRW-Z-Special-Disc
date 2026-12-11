"""v0.3.35: restore UI data to the booting v0.3.34, keep post-save data native.

Boot isolation only. Dry run unless --write. No source prose is exported.
"""
import argparse
import hashlib
import json
import struct

from sp_disc import ROOT, SOURCE, SOURCE_SHA, EXE, Disc, require, file_sha, sha
from build_native_code_diagnostic import make_patch
from build_archive_tables_diagnostic import verify_archives, table_ranges, DATA_START, DATA_END
from suspend_format import TEXT_START, TEXT_END, SCRIPT_START, SCRIPT_END, SCENE_TABLE, SCENE_COUNT
from ps2_elf_layout import headers

BASE_SHA = '8cfac974cc1ad9298cc0c7b01fa9b70e7fad018f2eddb5a6cf34dc5fa04809a2'
BASE_EXE_SHA = 'add315e0031ca143fcb61b7c745fae0372045ba7e15137463461bbab5903b59b'
FAILING_EXE_SHA = 'b53271e71d3ef87074afc9f06b7f08689fc3ad3296dac218dac095e298300e6e'
POST_SAVE = ((SCRIPT_START, SCRIPT_END), (TEXT_START, TEXT_END))


def plan(base, failing):
    booting, translated = base.read(EXE), failing.read(EXE)
    require(sha(booting) == BASE_EXE_SHA, 'v0.3.34 executable drift')
    require(sha(translated) == FAILING_EXE_SHA, 'v0.3.33 executable drift')
    require(booting[:DATA_START] == translated[:DATA_START] and
            booting[DATA_END:] == translated[DATA_END:], 'Code/layout/added segment differs')
    payload = bytearray(translated)
    for lo,hi in POST_SAVE:
        payload[lo:hi] = booting[lo:hi]
    changed = [i for i in range(0,len(payload)-3,4) if payload[i:i+4] != booting[i:i+4]]
    excluded = [i for i in range(0,len(payload)-3,4) if payload[i:i+4] != translated[i:i+4]]
    require(len(changed) == 10587 and len(excluded) == 6166, 'Data partition inventory drift')
    require(all(DATA_START <= i < DATA_END and not any(lo<=i<hi for lo,hi in POST_SAVE)
                for i in changed), 'Unexpected non-UI-group change')
    require(all(any(lo<=i<hi for lo,hi in POST_SAVE) for i in excluded), 'Unexpected excluded change')
    require(sum(SCRIPT_START<=i<SCRIPT_END for i in excluded) == 378 and
            sum(TEXT_START<=i<TEXT_END for i in excluded) == 5788, 'Post-save group inventory drift')
    # Check all changed data pointers whose old value refers to the native
    # post-save text pool. None may leak into the restored UI group.
    refs = []
    for at in range(DATA_START,DATA_END,4):
        old,new = struct.unpack_from('<I',booting,at)[0],struct.unpack_from('<I',translated,at)[0]
        if old != new and TEXT_START+0xff680 <= old < TEXT_END+0xff680:
            refs.append(at)
    require(len(refs) == 378 and all(SCRIPT_START<=i<SCRIPT_END for i in refs),
            'Post-save reference outside protected scripts')
    scene_end = SCENE_TABLE+(SCENE_COUNT+1)*8
    require(payload[SCENE_TABLE:scene_end] == booting[SCENE_TABLE:scene_end], 'Post-save scene table changed')
    for at,size,label in table_ranges():
        require(payload[at:at+size] == booting[at:at+size] == translated[at:at+size],
                'Archive table changed '+label)
    require(headers(payload) == headers(booting), 'ELF metadata changed')
    entry = base.entries[EXE]
    require(entry['lba'] == 1836550 and entry['size'] == len(payload) and EXE not in base.runtime,
            'Boot extent drift')
    # Byte-level independent shape check, including any partial-word edits.
    for lo,hi in POST_SAVE:
        require(payload[lo:hi] == booting[lo:hi], 'Post-save bytes changed')
    protected = bytearray(payload)
    for lo,hi in POST_SAVE:
        protected[lo:hi] = translated[lo:hi]
    require(protected == translated, 'Unexpected byte outside protected post-save spans')
    return bytes(payload), changed, excluded, verify_archives(payload, base)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    args = parser.parse_args()
    base_path = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.34.iso'
    failing_path = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.33.iso'
    target = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.35.iso'
    upgrade = ROOT/'work/output/SRWZ-SP-Diagnostic-v0.3.34-to-v0.3.35.xdelta'
    original_patch = ROOT/'work/output/SRWZ-SP-Diagnostic-v0.3.35-from-original.xdelta'
    base = Disc(base_path)
    payload,changed,excluded,checks = plan(base,Disc(failing_path))
    print('v0.3.35: restore 10,587 UI-group data words; keep 6,166 post-save words at v0.3.34.',flush=True)
    print(json.dumps(checks),flush=True)
    if not args.write:
        print('DRY RUN: no files written')
        return
    require(not any(p.exists() for p in (target,upgrade,original_patch)), 'Diagnostic output already exists')
    source_hash,target_hash,position = hashlib.sha256(),hashlib.sha256(),0
    offset = base.entries[EXE]['lba']*2048
    print('Writing image and checking complete v0.3.34 source...',flush=True)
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
    require(source_hash.hexdigest() == BASE_SHA, 'Wrong v0.3.34 image; output is not validated')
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
    receipt = dict(version='0.3.35',purpose='Startup isolation only; no gameplay or saving',
        source_sha256=BASE_SHA,target_sha256=digest,target_bytes=base.size,
        diagnostic_exe_sha256=sha(payload),ui_group_words_restored=len(changed),
        post_save_words_excluded=len(excluded),post_save_spans=POST_SAVE,
        post_save_changed_pointers_checked=378,archive_checks=checks,
        whole_image_readback_verified=True,patches=patches,hardware_test='pending')
    target.with_suffix('.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(receipt,indent=2),flush=True)


if __name__ == '__main__':
    main()
