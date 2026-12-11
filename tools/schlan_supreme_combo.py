"""Guarded v0.3.24 name, single-character skill and weapon-class fixes."""
import json, struct
import numpy as np
from PIL import Image
from sp_disc import ROOT, EXE, Disc, SOURCE, sha, require, decode, banlz, file_sha
from pilot_squad_phase import replace_fields
from library_text import fields, serialize, text, encode, TABLES
from episode_titles import unpack, pack
from deployment_ui import render, FONT

COMP='DATA/COMPDATA.BN'
THEATER='BTL/ST.BIN'
LIB='DATA/MTVZKNRT.BIN'
ART='KURODATA/KVMDATA.BIN'
SPRITES='KURODATA/KVPDATA.BIN'
SPEC=ROOT/'work/translation/en/public/schlan_supreme_combo.json'


def build(disc):
    cfg=json.loads(SPEC.read_text(encoding='utf-8'))
    base={n:disc.read(n) for n in cfg['base_members']}
    require({n:sha(b) for n,b in base.items()}==cfg['base_members'],'Input member drift')
    native=Disc(SOURCE)
    old=decode(base[COMP])[0]
    source=decode(native.read(COMP))[0]
    for r in cfg['pilots']:
        at=r['offset'];raw=source[at:at+r['capacity']].split(b'\0')[0]
        require(sha(raw)==r['source_sha256'],'Native pilot identity')
    comp=replace_fields(old,cfg['pilots'])
    require(b'Schran' not in comp,'Remaining COMPDATA spelling')
    packed=banlz.compress_record(comp,flags=banlz.parse_header(base[COMP])[1])
    packed+=bytes((-len(packed))%16)
    require(decode(packed)[0]==comp,'COMPDATA compression readback')
    for r in cfg['theater']:
        at=r['offset']
        require(struct.unpack_from('<I',base[THEATER],at-12)[0]==r['pilot_id'],'Theater pilot identity')
        require(sha(native.read(THEATER)[at:at+20].split(b'\0')[0])==r['source_sha256'],'Theater native identity')
    theater=replace_fields(base[THEATER],cfg['theater'])
    require(b'Schran' not in theater,'Remaining Theater spelling')
    exe=bytearray(replace_fields(base[EXE],[cfg['skill']]))
    # Preserve all compressed encyclopedia records except the one corrected
    # English field. Only its offset/decoded-size tables may change in the EXE.
    oa,sa,count=TABLES['RT'];offsets=list(struct.unpack_from('<%dI'%count,base[EXE],oa))
    sizes=list(struct.unpack_from('<%dI'%count,base[EXE],sa));ends=offsets[1:]+[len(base[LIB])]
    require(offsets[0]==0 and offsets==sorted(set(offsets)),'Library index order')
    chunks=[];new_offsets=[];cursor=0;selected=cfg['library']
    for i,(lo,hi) in enumerate(zip(offsets,ends)):
        chunk=base[LIB][lo:hi];raw=decode(chunk)[0]
        require(len(raw)==sizes[i],'Library decoded size')
        if i==selected['record']:
            header,rows=fields(raw);changed=[];found=False
            for tag,value in rows:
                if tag==selected['tag']:
                    require(sha(value)==selected['before_sha256'],'Library field identity')
                    require(text(value).replace('Schran Oper','Schlan Opel')==selected['text'],'Name-only library edit')
                    value=encode(selected['text']);found=True
                changed.append((tag,value))
            require(found,'Missing library field')
            result=serialize(header,changed)
            require(fields(result)==(header,changed),'Library structure readback')
            sizes[i]=len(result);chunk=banlz.compress_record(result)
            require(decode(chunk)[0]==result,'Library compression readback')
            chunk+=bytes((-len(chunk))%16)
        new_offsets.append(cursor);chunks.append(chunk);cursor+=len(chunk)
    struct.pack_into('<%dI'%count,exe,oa,*new_offsets)
    struct.pack_into('<%dI'%count,exe,sa,*sizes)
    restored=bytearray(exe)
    for lo,hi in [(oa,oa+count*4),(sa,sa+count*4),(cfg['skill']['offset'],cfg['skill']['offset']+8)]:
        restored[lo:hi]=base[EXE][lo:hi]
    require(restored==base[EXE],'Executable changes outside skill/index tables')
    icon=cfg['icon'];page=icon['page'];start=page+64;end=start+32768
    require(base[ART][page:page+8]==b'TIM2\x04\0\x01\0' and struct.unpack_from('<HH',base[ART],page+36)==(256,256),'Atlas geometry')
    require(file_sha(FONT)==cfg['font_sha256'],'Font drift')
    x,y,r,b=icon['box'];before=unpack(base[ART][start:end],256,256);after=before.copy()
    require(sha(before[y:b,x:r].tobytes())==icon['source_sha256'],'Class tile preimage')
    require(all(base[SPRITES][p:p+4]==bytes(icon['box']) for p in icon['sprite_refs']),'Class sprite boundaries')
    tile,layout=render(icon['text'],icon['box']);require(layout==icon['layout'],'Class label layout')
    after[y:b,x:r]=tile
    mask=np.ones(before.shape,bool);mask[y:b,x:r]=False
    require(np.array_equal(before[mask],after[mask]),'Unrelated atlas pixels changed')
    art=base[ART][:start]+pack(after)+base[ART][end:]
    require(np.array_equal(unpack(art[start:end],256,256),after),'Atlas readback')
    dest=ROOT/'work/ui/schlan-supreme-combo';dest.mkdir(parents=True,exist_ok=True)
    Image.fromarray(after*17).resize((1024,1024),Image.Resampling.NEAREST).save(dest/'after-0.3.24.png')
    (dest/'layout.json').write_text(json.dumps(icon,indent=2)+'\n',encoding='utf-8')
    return {EXE:bytes(exe),COMP:packed,THEATER:theater,LIB:b''.join(chunks),ART:art},dict(
        pilots=len(cfg['pilots']),theater_names=len(cfg['theater']),library_fields=1,skill='Supreme',weapon_class=icon,
        protected_pixels_and_other_fields_identical=True,emulator='pending')
