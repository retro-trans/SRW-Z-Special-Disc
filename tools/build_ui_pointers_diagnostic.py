"""v0.3.36: isolate relocated UI data pointers on the booting v0.3.34.

Boot isolation only. Dry run unless --write. No source prose is exported.
"""
import argparse
import hashlib
import json
import struct

from sp_disc import ROOT, SOURCE, SOURCE_SHA, EXE, Disc, require, file_sha, sha
from build_native_code_diagnostic import make_patch
from build_archive_tables_diagnostic import verify_archives, table_ranges, DATA_START, DATA_END
from build_ui_data_diagnostic import POST_SAVE
from ps2_elf_layout import headers
from reuse_compdata import cstring

BASE_SHA = '4b2922455235e96bb7eefd1c1ffcd61194238f72db9af52d04788aaa7ac5b45e'
BASE_EXE_SHA = '1e3a58c89d71be914b7ab9d6273f5fbb2d575625a15cde376248fd2aa1b55937'
CONTROL_EXE_SHA = 'add315e0031ca143fcb61b7c745fae0372045ba7e15137463461bbab5903b59b'
SPIRITS = {0x355660: (0x4a90c0, 'Soul'), 0x355680: (0x4a9140, 'Love'),
           0x355730: (0x4a93f0, 'Bond')}


def plan(base, control):
    translated, booting = base.read(EXE), control.read(EXE)
    require(sha(translated) == BASE_EXE_SHA, 'v0.3.35 executable drift')
    require(sha(booting) == CONTROL_EXE_SHA, 'v0.3.34 executable drift')
    require(len(translated) == len(booting) and headers(translated) == headers(booting),
            'ELF layout drift')
    metadata = json.loads((ROOT/'work/analysis/system-text-reuse.json').read_text(encoding='utf-8'))
    owners = {at: row for row in metadata['changes'] for at in row.get('pointer_sites', [])}
    payload = bytearray(booting)
    changed = []
    bound = 0
    for at in range(DATA_START, DATA_END, 4):
        old, new = struct.unpack_from('<I',booting,at)[0], struct.unpack_from('<I',translated,at)[0]
        if old == new or not 0x81f200 <= new < 0x83d600:
            continue
        # Verify each selected word is a known text reference, not a numeric
        # coincidence, and both strings lie inside file-backed load segments.
        for data, address in ((booting,old), (translated,new)):
            segments = [r for _,r in headers(data) if r[0] == 1 and r[2] <= address < r[2]+r[4]]
            require(len(segments) == 1, 'Pointer outside unique file-backed segment')
            seg = segments[0]
            offset = seg[1]+address-seg[2]
            parsed = cstring(data,offset)
            require(parsed is not None and data.find(b'\x00',offset,seg[1]+seg[4]) >= 0,
                    'Invalid or unterminated text target')
        if at in SPIRITS:
            require(old == SPIRITS[at][0] and parsed[1] == SPIRITS[at][1], 'Spirit binding drift')
        else:
            require(at in owners and owners[at]['offset']+0xff680 == old, 'UI source binding drift')
            bound += 1
        payload[at:at+4] = translated[at:at+4]
        changed.append(at)
    require(len(changed) == 277 and bound == 274, 'Pointer inventory drift')
    excluded = [i for i in range(0,len(payload)-3,4) if payload[i:i+4] != translated[i:i+4]]
    require(len(excluded) == 10310, 'Excluded UI inventory drift')
    # Independent byte-level reconstruction: no hidden edits outside selected words.
    restored = bytearray(payload)
    for at in changed:
        restored[at:at+4] = booting[at:at+4]
    require(restored == booting, 'Unexpected byte outside pointer sites')
    require(payload[:DATA_START] == translated[:DATA_START] and
            payload[DATA_END:] == translated[DATA_END:], 'Code or added pool changed')
    for lo,hi in POST_SAVE:
        require(payload[lo:hi] == booting[lo:hi] == translated[lo:hi], 'Post-save group changed')
    for at,size,label in table_ranges():
        require(payload[at:at+size] == booting[at:at+size] == translated[at:at+size],
                'Archive table changed '+label)
    entry = base.entries[EXE]
    require(entry['lba'] == 1836550 and entry['size'] == len(payload) and EXE not in base.runtime,
            'Boot extent drift')
    require(base.entries == control.entries, 'Directory control mismatch')
    return bytes(payload), changed, excluded, verify_archives(payload,base)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    args = parser.parse_args()
    base_path = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.35.iso'
    control_path = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.34.iso'
    target = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.36.iso'
    upgrade = ROOT/'work/output/SRWZ-SP-Diagnostic-v0.3.35-to-v0.3.36.xdelta'
    original_patch = ROOT/'work/output/SRWZ-SP-Diagnostic-v0.3.36-from-original.xdelta'
    base = Disc(base_path)
    payload,changed,excluded,checks = plan(base,Disc(control_path))
    print('v0.3.36: test 277 relocated UI pointers on v0.3.34; exclude 10,310 other UI words.',flush=True)
    print(json.dumps(checks),flush=True)
    if not args.write:
        print('DRY RUN: no files written')
        return
    require(not any(p.exists() for p in (target,upgrade,original_patch)), 'Diagnostic output already exists')
    source_hash,target_hash,position = hashlib.sha256(),hashlib.sha256(),0
    offset = base.entries[EXE]['lba']*2048
    print('Writing image and checking complete v0.3.35 source...',flush=True)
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
    require(source_hash.hexdigest() == BASE_SHA, 'Wrong v0.3.35 image; output is not validated')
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
    receipt = dict(version='0.3.36',purpose='Startup isolation only; no gameplay or saving',
        source_sha256=BASE_SHA,target_sha256=digest,target_bytes=base.size,
        diagnostic_exe_sha256=sha(payload),relocated_ui_pointer_words=len(changed),
        other_ui_words_excluded=len(excluded),archive_checks=checks,
        whole_image_readback_verified=True,patches=patches,hardware_test='pending')
    target.with_suffix('.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(receipt,indent=2),flush=True)


if __name__ == '__main__':
    main()
