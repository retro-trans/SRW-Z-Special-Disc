"""Guarded v0.3.21 pilot names, scripted squad presets and End Phase prompt."""
import json,re,struct
from sp_disc import ROOT,SOURCE,EXE,Disc,decode,banlz,sha,require
from build_story import STAGE,HB,TABLE,repack
from library_text import text,japanese
from menu_encoding import menu_encode
from save_summary_text import width

COMP='DATA/COMPDATA.BN'
SPEC=ROOT/'work/translation/en/public/pilot_squad_phase.json'

def presets(raw):
    for m in re.finditer(b'\xff\xff\xff\xff',raw):
        at=m.start()+5
        if at+51>len(raw) or raw[at+47:at+51]!=b'\xff'*4 or raw[at-1]>30:continue
        slot=raw[at:at+33];name=slot.split(b'\0')[0]
        if not name or len(name)==33 or any(slot[len(name)+1:]):continue
        try:value=text(name)
        except (UnicodeDecodeError,IndexError):continue
        if japanese(value):yield at,value

def replace_fields(raw,rows):
    out=bytearray(raw)
    for r in rows:
        at,cap=r['offset'],r['capacity'];old=raw[at:at+cap]
        require(sha(old)==r['before_sha256'],'Field preimage '+r['id'])
        new=menu_encode(r['text']);require(len(new)<cap,'Field capacity '+r['id'])
        out[at:at+cap]=new+bytes(cap-len(new))
        require(text(out[at:at+cap].split(b'\0')[0])==r['text'],'Text readback')
    restored=bytearray(out)
    for r in rows:
        at,cap=r['offset'],r['capacity'];restored[at:at+cap]=raw[at:at+cap]
    require(restored==raw,'Changes outside selected fields')
    return bytes(out)

def build(disc):
    cfg=json.loads(SPEC.read_text(encoding='utf-8'))
    base={n:disc.read(n) for n in (EXE,COMP,STAGE,HB)}
    require({n:sha(b) for n,b in base.items()}==cfg['base_members'],'Input member drift')
    plain=decode(base[COMP])[0];out=replace_fields(plain,cfg['pilots'])
    for pilot in (247,248,249):
        rows={r['id'].split('/')[-1]:r for r in cfg['pilots'] if r['id'].startswith(f'pilot/{pilot}/')}
        values={k:text(out[r['offset']:r['offset']+r['capacity']].split(b'\0')[0]) for k,r in rows.items()}
        require(values['display']=='Buran' and (values['given']+values['family']).strip()=='Buran Blutarch','Full pilot name')
    packed=banlz.compress_record(out,flags=banlz.parse_header(base[COMP])[1]);packed+=bytes((-len(packed))%16)
    require(decode(packed)[0]==out,'COMPDATA roundtrip')
    exe=replace_fields(base[EXE],cfg['phase'])
    require(width(cfg['phase'][0]['text'])<=200 and cfg['phase'][1]['text']=='','End Phase count clearance')
    ns=Disc(SOURCE);native=ns.read(STAGE);no=struct.unpack_from('<69I',ns.read(HB),TABLE)
    offsets=struct.unpack_from('<69I',base[HB],TABLE);before={};changed={};found=[]
    for c in range(68):
        raw=decode(base[STAGE][offsets[c]:offsets[c+1]])[0]
        found.extend((c,at) for at,value in presets(raw))
        rows=[r for r in cfg['squads'] if r['chunk']==c]
        if not rows:continue
        original=decode(native[no[c]:no[c+1]])[0]
        for r in rows:
            at=r['offset']
            require(raw[at-1:at+51]==original[at-1:at+51],'Native squad record binding')
            require(width(r['text'])<=320,'Squad label width')
        before[c]=raw;changed[c]=replace_fields(raw,rows)
        require(not list(presets(changed[c])),'Untranslated squad preset')
    require(found==[(r['chunk'],r['offset']) for r in cfg['squads']] and len(found)==175,'Preset inventory drift')
    stage,hb,_=repack(base[STAGE],base[HB],changed);offsets2=struct.unpack_from('<69I',hb,TABLE)
    for c in range(68):
        old=base[STAGE][offsets[c]:offsets[c+1]];new=stage[offsets2[c]:offsets2[c+1]]
        require(decode(new)[0]==changed[c] if c in changed else old==new,'Stage preservation '+str(c))
        require(not list(presets(decode(new)[0])),'Remaining native preset')
    restored=bytearray(hb);restored[TABLE:TABLE+276]=base[HB][TABLE:TABLE+276]
    require(restored==base[HB],'HB table boundaries')
    return {EXE:exe,COMP:packed,STAGE:stage,HB:hb},dict(pilots=cfg['pilots'],phase=cfg['phase'],
        squad_presets=175,squad_names=len({r['text'] for r in cfg['squads']}),stage_chunks=sorted(changed),
        all_68_chunks_verified=True,protected_gameplay_and_other_text_identical=True,emulator='pending')
