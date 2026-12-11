"""Source-bound Lowen corrections; preserve all other encyclopedia fields."""
import json
import struct
from sp_disc import ROOT, EXE, sha, require, decode, banlz
from library_text import TABLES, fields, serialize, encode, text
from library_title_followup import verify_library
from complete_library import wrap_pixels
from battle_terms import canonicalize

SPEC = ROOT/'work/translation/en/public/lowen_library.json'
NAMES = [EXE] + ['DATA/MTVZKN'+key+'.BIN' for key in TABLES]


def build(disc, spec=SPEC):
    cfg = json.loads(spec.read_text(encoding='utf-8'))
    base = {n: disc.read(n) for n in NAMES}
    require({n: sha(b) for n, b in base.items()} == cfg['base_members'], 'Lowen base drift')
    exe = bytearray(base[EXE]); members = {}; verified = {}
    for key, (oa, sa, count) in TABLES.items():
        name = 'DATA/MTVZKN'+key+'.BIN'; blob = base[name]
        offsets = struct.unpack_from('<%dI'%(count+1), exe, oa)
        sizes = list(struct.unpack_from('<%dI'%count, exe, sa))
        chunks = []; new_offsets = []; cursor = 0
        for i, (lo, hi) in enumerate(zip(offsets, offsets[1:])):
            chunk = blob[lo:hi]
            selected = {r['tag']: r for r in cfg['library'] if r['set'] == key and r['record'] == i}
            if selected:
                header, rows = fields(decode(chunk)[0]); out = []
                for tag, value in rows:
                    if tag in selected:
                        row = selected[tag]
                        require(sha(value) == row['before_sha256'], 'Lowen preimage '+row['id'])
                        require(wrap_pixels(row['text'], key) == row['text'], 'Library line width')
                        value = encode(row['text'])
                    out.append((tag, value))
                require(set(selected) <= set(dict(rows)), 'Missing library fields')
                raw = serialize(header, out)
                require(fields(raw) == (header, out), 'Library field roundtrip')
                sizes[i] = len(raw); chunk = banlz.compress_record(raw)
                chunk += bytes((-len(chunk)) % 16)
                require(decode(chunk)[0] == raw, 'Compression roundtrip')
            new_offsets.append(cursor); chunks.append(chunk); cursor += len(chunk)
        result = b''.join(chunks)
        struct.pack_into('<%dI'%(count+1), exe, oa, *new_offsets, cursor)
        struct.pack_into('<%dI'%count, exe, sa, *sizes)
        verified[key] = verify_library(exe, result, key)
        if result != blob: members[name] = result
    restored = bytearray(exe)
    for oa, sa, count in TABLES.values():
        restored[oa:oa+(count+1)*4] = base[EXE][oa:oa+(count+1)*4]
        restored[sa:sa+count*4] = base[EXE][sa:sa+count*4]
    require(restored == base[EXE], 'Unrelated executable change')
    require(canonicalize('Raven', '\u30ec\u30a4\u30f4\u30f3') == 'Raven', 'Gravion identity protected')
    require(canonicalize('Raven', '\u30ec\u30fc\n\u30d9\u30f3') == 'Lowen', 'Wrapped Lowen native identity')
    members[EXE] = bytes(exe)
    return members, dict(fields=[r['id'] for r in cfg['library']], records_verified=verified,
                        unrelated_fields_and_records_identical=True, emulator='pending')
