"""v0.3.34: v0.3.31 executable plus matching translated archive tables.

Boot test only. Dry run unless --write; no original prose is exported.
"""
import argparse
import hashlib
import json
import struct

from sp_disc import ROOT, SOURCE, SOURCE_SHA, EXE, Disc, require, file_sha, sha, decode, banlz
from library_text import TABLES
from narration_format import parse as parse_narration
from build_native_code_diagnostic import make_patch, CONTROL_EXE_SHA
from build_native_font_diagnostic import verify_libraries
from ps2_elf_layout import headers, simulate_loadfile, BLOCK_SIZES

BASE_SHA = '009dedbaaa8c1d805721ff17d2865cbbaea9bbaf9e6a69f71bf8df20382acb22'
BASE_EXE_SHA = 'b53271e71d3ef87074afc9f06b7f08689fc3ad3296dac218dac095e298300e6e'
DATA_START, DATA_END = 0x34e000, 0x3cb700


def table_ranges():
    ranges = [(0x3542f0, 202*4, 'map_offsets'), (0x384a00, 8*4, 'reference_offsets'),
              (0x387850, 10*4, 'narration_sizes'), (0x387880, 11*4, 'narration_offsets')]
    for key, (oa, sa, count) in TABLES.items():
        ranges.extend([(oa, (count+1)*4, key+'_offsets'), (sa, count*4, key+'_sizes')])
    ranges.sort()
    require(all(a+n <= b for (a,n,_),(b,_,_) in zip(ranges,ranges[1:])), 'Overlapping archive tables')
    return ranges


def verify_archives(exe, disc):
    result = dict(libraries=verify_libraries(exe, disc))
    for name, at, count, sizes_at in [('DATA/NISVDATA.BIN', 0x384a00, 7, None),
                                      ('DATA/MTZSPROS.BIN', 0x387880, 10, 0x387850),
                                      ('MAP/MAPMODEL.BIN', 0x3542f0, 201, None)]:
        blob = disc.read(name)
        offsets = struct.unpack_from('<%dI'%(count+1), exe, at)
        require(offsets[0] == 0 and offsets[-1] <= len(blob) and not any(blob[offsets[-1]:]),
                'Archive bounds/nonzero tail '+name)
        require(list(offsets) == sorted(set(offsets)) and all(v%16 == 0 for v in offsets),
                'Archive offset order/alignment '+name)
        sizes = struct.unpack_from('<%dI'%count, exe, sizes_at) if sizes_at is not None else None
        for i,(lo,hi) in enumerate(zip(offsets, offsets[1:])):
            total, flags, start = banlz.parse_header(blob[lo:hi])
            require(total is not None and total > 0 and 0 < start < hi-lo, 'Compressed header '+name)
            if name == 'MAP/MAPMODEL.BIN':
                # Exact v0.3.33 table/archive pairing is retained. Audit every
                # extent/header here; do not claim a new full-map decode audit.
                continue
            raw, used = decode(blob[lo:hi])
            require(not any(blob[lo+used:hi]), 'Archive record padding '+name)
            if sizes is not None:
                require(len(raw) == sizes[i], 'Archive decoded-size table '+name)
                parse_narration(raw)
        result[name] = dict(records=count, check='bounds_and_headers' if name.startswith('MAP/') else 'strict_decode')
    return result


def plan(base, control):
    english, native_data = base.read(EXE), control.read(EXE)
    require(sha(english) == BASE_EXE_SHA, 'v0.3.33 executable drift')
    require(sha(native_data) == CONTROL_EXE_SHA, 'v0.3.31 executable drift')
    require(english[:DATA_START] == native_data[:DATA_START] and
            english[DATA_END:] == native_data[DATA_END:], 'Controls differ outside main data window')
    ranges = table_ranges()
    payload = bytearray(native_data)
    for at, size, label in ranges:
        require(DATA_START <= at < at+size <= DATA_END, 'Table outside data window '+label)
        payload[at:at+size] = english[at:at+size]
    retained = [i for i in range(0, len(payload)-3, 4) if payload[i:i+4] != native_data[i:i+4]]
    restored = [i for i in range(0, len(payload)-3, 4) if payload[i:i+4] != english[i:i+4]]
    require(len(retained) == 1797 and len(restored) == 16753, 'Data-group inventory drift')
    require(all(any(at <= i < at+size for at,size,_ in ranges) for i in retained), 'Unrelated control changes')
    require(all(DATA_START <= i < DATA_END for i in restored), 'Unexpected non-data restoration')
    require(not set(retained).intersection(restored), 'Data groups overlap')
    for at,size,_ in ranges:
        require(payload[at:at+size] == english[at:at+size], 'Translated table changed')
    require(headers(payload) == headers(english), 'ELF metadata changed')
    require(all(simulate_loadfile(payload, block)['ok'] for block in BLOCK_SIZES), 'Loader model failure')
    entry = base.entries[EXE]
    require(entry['lba'] == 1836550 and entry['size'] == len(payload) and EXE not in base.runtime,
            'Boot extent drift')
    return bytes(payload), ranges, retained, restored, verify_archives(payload, base)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    base_path = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.33.iso'
    control_path = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.31.iso'
    target = ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.34.iso'
    upgrade = ROOT/'work/output/SRWZ-SP-Diagnostic-v0.3.33-to-v0.3.34.xdelta'
    original_patch = ROOT/'work/output/SRWZ-SP-Diagnostic-v0.3.34-from-original.xdelta'
    base = Disc(base_path)
    payload, ranges, retained, restored, checks = plan(base, Disc(control_path))
    print('v0.3.34: v0.3.31 executable plus 1,797 changed archive-table words.', flush=True)
    print(json.dumps(checks), flush=True)
    if not args.write:
        print('DRY RUN: no files written')
        return
    require(not any(p.exists() for p in (target, upgrade, original_patch)), 'Diagnostic output already exists')
    source_hash, target_hash, position = hashlib.sha256(), hashlib.sha256(), 0
    offset = base.entries[EXE]['lba'] * 2048
    print('Writing image and checking v0.3.33 source...', flush=True)
    with base_path.open('rb') as source, target.open('xb') as output:
        while block := source.read(8 << 20):
            source_hash.update(block)
            expected = bytearray(block)
            lo, hi = max(position, offset), min(position+len(block), offset+len(payload))
            if lo < hi:
                expected[lo-position:hi-position] = payload[lo-offset:hi-offset]
            output.write(expected)
            target_hash.update(expected)
            position += len(block)
    require(source_hash.hexdigest() == BASE_SHA, 'Wrong v0.3.33 image; output is not validated')
    digest = target_hash.hexdigest()
    print('Verifying complete image readback...', flush=True)
    require(target.stat().st_size == base.size and file_sha(target) == digest, 'Image readback mismatch')
    disc = Disc(target)
    require(disc.read(EXE) == payload and disc.entries == base.entries, 'Executable or directory readback mismatch')
    require(disc.read('SYSTEM.CNF') == base.read('SYSTEM.CNF') and
            disc.read('VMAP.DAT') == base.read('VMAP.DAT'), 'Boot configuration or file map changed')
    require(verify_archives(payload, disc) == checks, 'Archive readback mismatch')
    patches = [make_patch(base_path,target,upgrade,BASE_SHA,digest),
               make_patch(SOURCE,target,original_patch,SOURCE_SHA,digest)]
    receipt = dict(version='0.3.34', purpose='Startup isolation only; no gameplay or saving',
        source_sha256=BASE_SHA, target_sha256=digest, target_bytes=base.size,
        diagnostic_exe_sha256=sha(payload), archive_table_ranges=ranges,
        changed_words_from_control=len(retained), restored_words_from_v0333=len(restored),
        non_table_bytes_match_v0331=True, archive_tables_match_v0333=True,
        archive_checks=checks, whole_image_readback_verified=True, patches=patches, hardware_test='pending')
    target.with_suffix('.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(receipt,indent=2),flush=True)


if __name__ == '__main__':
    main()
