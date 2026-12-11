"""v0.3.54 full-English hardware candidate: preserve native save-size tokens.

Based on v0.3.29. Dry run unless --write; does not claim console acceptance.
"""
import argparse
import hashlib
import json

from sp_disc import ROOT, SOURCE, SOURCE_SHA, EXE, Disc, require, file_sha, sha
from build_native_code_diagnostic import make_patch
from build_archive_tables_diagnostic import verify_archives, table_ranges, DATA_START, DATA_END
from build_ui_data_diagnostic import POST_SAVE
from ps2_elf_layout import headers, simulate_loadfile, BLOCK_SIZES
from menu_encoding import menu_encode
from system_runtime_tokens import encode_system_field, SAVE_SIZE_FIELDS
from verify_save_size_runtime import trace

BASE_SHA = '0b0efcdb5783f2b2f53c146324d3fd6b1aafd03cbb51fb646b8824911dd99cec'
BASE_EXE_SHA = '332cb96636aa2a16a00317ab0d26761d95ff4291b778b0a95b67dcd0abb30804'
UPGRADE_SHA = '785820a374b66794e6aa4c62e047bf065464e8a77c8cc0c18786695ea5866a73'
RUNTIME_LOCKS = (
    (0x1998e0,0x1999dc,'f11883149d1cfb962aa9a2005c9a43a67ebd2c08de6707f798d25a61a6767a34'),
    (0x18fb50,0x18fcb0,'e96751b399c5185331b06e6c8e371bef1ddff3cee05e8231861804095f840d3f'),
    (0x1a5800,0x1a5854,'d1a978f4743dbe6981957a1ee3b9cf3dc057d6094e2a612f7abd3692ce6f72ec'),
    (0x1a5640,0x1a5800,'58cf12f272ab9e3c2d08128f67b218afb31d47b4c49e98349a959005a2adc2e2'),
)


def plan(base):
    english = base.read(EXE)
    require(sha(english) == BASE_EXE_SHA, 'v0.3.29 executable drift')
    payload = bytearray(english)
    rows = json.loads((ROOT/'work/analysis/system-text-reuse.json').read_text(encoding='utf-8'))['changes']
    rows = [r for r in rows if r['id'] in SAVE_SIZE_FIELDS]
    require(len(rows) == 4, 'Save-size field inventory drift')
    native = Disc(SOURCE).read(EXE)
    changes = []
    for r in rows:
        lo, hi = r['offset'], r['offset']+r['capacity']
        require('relocated_address' not in r, 'Save-size field unexpectedly relocated')
        original = native[lo:native.index(b'\0',lo)]
        require(sha(original) == r['source_sha256'], 'Native source binding drift')
        old = menu_encode(r['text'])
        require(english[lo:hi] == old+bytes(r['capacity']-len(old)), 'English field drift')
        new = encode_system_field(r['id'],r['text'])
        require(len(old) == len(new) < r['capacity'], 'Field length/capacity drift')
        payload[lo:hi] = new+bytes(r['capacity']-len(new))
        changes.append(dict(id=r['id'],offset=lo,capacity=r['capacity'],digits=SAVE_SIZE_FIELDS[r['id']]))
    changed = [i for i,(a,b) in enumerate(zip(payload,english)) if a != b]
    require(len(changed) == 20, 'Expected exactly twenty changed placeholder bytes')
    require(headers(payload) == headers(english), 'ELF metadata drift')
    for lo,hi,digest in RUNTIME_LOCKS:
        require(sha(english[lo-0xff680:hi-0xff680]) == digest, 'Startup runtime drift')
    require(all(DATA_START <= p < DATA_END for p in changed), 'Unexpected code/pool changes')
    for lo,hi in POST_SAVE:
        require(payload[lo:hi] == english[lo:hi], 'Post-save data changed')
    for at,size,label in table_ranges():
        require(payload[at:at+size] == english[at:at+size], 'Archive table changed '+label)
    require(base.entries[EXE]['lba'] == 1836550 and EXE not in base.runtime, 'Boot extent drift')
    checks = verify_archives(payload,base)
    checks['loader_models'] = [simulate_loadfile(payload,b)['ok'] for b in BLOCK_SIZES]
    require(all(checks['loader_models']), 'Loader layout model failed')
    before,after = trace(english),trace(bytes(payload))
    require(not before['completed'] and before['copies'][0]['destination'] == 0,
            'Failed startup no longer reproduces')
    require(after['completed'] and after['substitutions_verified'] == 4 and after['only_expected_writes'],
            'Corrected startup substitution failed')
    checks['startup_before'] = before
    checks['startup_after'] = after
    return bytes(payload),changed,changes,checks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    args = parser.parse_args()
    base_path = ROOT/'work/output/SRW Z Special Disc English v0.3.29.iso'
    upgrade_source = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.53.iso'
    target = ROOT/'work/output/SRW Z Special Disc Hardware Test v0.3.54.iso'
    upgrade = ROOT/'work/output/SRWZ-SP-Diagnostic-v0.3.53-to-v0.3.54.xdelta'
    original_patch = ROOT/'work/output/SRWZ-SP-Diagnostic-v0.3.54-from-original.xdelta'
    base = Disc(base_path)
    payload,changed,changes,checks = plan(base)
    print('v0.3.54: preserve four runtime save-size placeholders in the full English build.',flush=True)
    print(json.dumps(checks),flush=True)
    if not args.write:
        print('DRY RUN: no files written')
        return
    require(not any(p.exists() for p in (target,upgrade,original_patch)), 'Diagnostic output already exists')
    source_hash,target_hash,position = hashlib.sha256(),hashlib.sha256(),0
    offset = base.entries[EXE]['lba']*2048
    print('Writing image and checking complete v0.3.29 source...',flush=True)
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
    require(source_hash.hexdigest() == BASE_SHA, 'Wrong v0.3.29 image; output is not validated')
    digest = target_hash.hexdigest()
    print('Verifying complete image readback...',flush=True)
    require(target.stat().st_size == base.size and file_sha(target) == digest, 'Image readback mismatch')
    disc = Disc(target)
    require(disc.read(EXE) == payload and disc.entries == base.entries, 'Executable/directory readback mismatch')
    require(disc.read('SYSTEM.CNF') == base.read('SYSTEM.CNF') and disc.read('VMAP.DAT') == base.read('VMAP.DAT'),
            'Boot configuration or runtime map changed')
    require(verify_archives(payload,disc) == {k:v for k,v in checks.items() if k not in ('loader_models','startup_before','startup_after')}, 'Archive readback mismatch')
    patches = [make_patch(upgrade_source,target,upgrade,UPGRADE_SHA,digest),
               make_patch(SOURCE,target,original_patch,SOURCE_SHA,digest)]
    receipt = dict(version='0.3.54',purpose='Full-English startup fix candidate; hardware acceptance pending',
        base_version='0.3.29',source_sha256=BASE_SHA,target_sha256=digest,target_bytes=base.size,
        diagnostic_exe_sha256=sha(payload),changed_bytes=len(changed),changed_offsets=changed,
        repaired_fields=changes,checks=checks,whole_image_readback_verified=True,
        patches=patches,hardware_test='pending')
    target.with_suffix('.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(receipt,indent=2),flush=True)


if __name__ == '__main__':
    main()
