"""v0.3.39: translated inline UI fields alone on the v0.3.34 control.

Startup isolation only. Dry run unless --write. No source prose is exported.
"""
import argparse
import hashlib
import json

from sp_disc import ROOT, SOURCE, SOURCE_SHA, EXE, Disc, require, file_sha, sha
from build_native_code_diagnostic import make_patch
from build_archive_tables_diagnostic import verify_archives, table_ranges, DATA_START, DATA_END
from build_ui_data_diagnostic import POST_SAVE
from build_ui_noninline_diagnostic import plan as noninline_plan
from ps2_elf_layout import headers

BASE_SHA = '5013bc0ea6eae3a0e5737df59ecbd0904efe824b9ccb79c793c75397918753cd'
BASE_EXE_SHA = '0fc86135a6d537f7b50a387258f3e1fd0417c8aa827f9bcd0ab85c8b1441418d'


def plan(base, control, failing_disc):
    current,native,failing = base.read(EXE),control.read(EXE),failing_disc.read(EXE)
    require(sha(current) == BASE_EXE_SHA, 'v0.3.38 executable drift')
    # Recreate the exact source-bound field split with pinned v37/v34 inputs.
    expected,other_sites,inline_sites,checks = noninline_plan(failing_disc,control)
    require(current == expected, 'v0.3.38 does not match the non-inline partition')
    payload = bytearray(failing)
    for at in other_sites: payload[at:at+4] = native[at:at+4]
    changed = [i for i in range(0,len(payload)-3,4) if payload[i:i+4] != native[i:i+4]]
    require(changed == inline_sites and len(changed) == 10141, 'Inline partition drift')
    require(set(changed).isdisjoint(other_sites) and len(other_sites) == 169, 'Partition overlap')
    require(sum(a != b for a,b in zip(payload,native)) == 37659, 'Inline byte count drift')
    combined = bytearray(payload)
    for at in other_sites: combined[at:at+4] = current[at:at+4]
    require(combined == failing, 'Partitions do not reconstruct failing v0.3.37')
    restored = bytearray(payload)
    for at in changed: restored[at:at+4] = native[at:at+4]
    require(restored == native, 'Unexpected bytes outside inline group')
    require(headers(payload) == headers(current) and
            payload[:DATA_START] == native[:DATA_START] and payload[DATA_END:] == native[DATA_END:],
            'Code, ELF metadata or added pool changed')
    for lo,hi in POST_SAVE:
        require(payload[lo:hi] == native[lo:hi], 'Post-save group changed')
    for at,size,label in table_ranges():
        require(payload[at:at+size] == native[at:at+size], 'Archive table changed '+label)
    require(base.entries == control.entries == failing_disc.entries and EXE not in base.runtime,
            'Boot/directory extent drift')
    require(verify_archives(payload,base) == checks, 'Archive control mismatch')
    return bytes(payload),changed,other_sites,checks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    args = parser.parse_args()
    base_path = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.38.iso'
    control_path = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.34.iso'
    failing_path = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.37.iso'
    target = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.39.iso'
    upgrade = ROOT/'work/output/SRWZ-SP-Diagnostic-v0.3.38-to-v0.3.39.xdelta'
    original_patch = ROOT/'work/output/SRWZ-SP-Diagnostic-v0.3.39-from-original.xdelta'
    base = Disc(base_path)
    payload,changed,excluded,checks = plan(base,Disc(control_path),Disc(failing_path))
    print('v0.3.39: test 2,078 translated inline fields; keep 169 other UI words native.',flush=True)
    print(json.dumps(checks),flush=True)
    if not args.write:
        print('DRY RUN: no files written')
        return
    require(not any(p.exists() for p in (target,upgrade,original_patch)), 'Diagnostic output already exists')
    source_hash,target_hash,position = hashlib.sha256(),hashlib.sha256(),0
    offset = base.entries[EXE]['lba']*2048
    print('Writing image and checking complete v0.3.38 source...',flush=True)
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
    require(source_hash.hexdigest() == BASE_SHA, 'Wrong v0.3.38 image; output is not validated')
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
    receipt = dict(version='0.3.39',purpose='Startup isolation only; no gameplay or saving',
        source_sha256=BASE_SHA,target_sha256=digest,target_bytes=base.size,
        diagnostic_exe_sha256=sha(payload),retained_inline_words=len(changed),
        excluded_other_ui_words=len(excluded),retained_inline_fields=2078,retained_changed_bytes=37659,archive_checks=checks,
        whole_image_readback_verified=True,patches=patches,hardware_test='pending')
    target.with_suffix('.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(receipt,indent=2),flush=True)


if __name__ == '__main__':
    main()
