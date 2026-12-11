"""v0.3.25: encyclopedia EOF bounds, title overlays and reported text fixes."""
import json,struct,re,subprocess
import numpy as np
from PIL import Image
from sp_disc import ROOT,EXE,VT1,VT1_TABLE,Disc,decode,banlz,sha,require
from library_text import TABLES,fields,serialize,text,encode
from build_story import STAGE,HB,TABLE,repack
from title_theater import pictures,indices,palette,put,pack,PACKER
from story_layout import px

MAP='MAP/MAPMODEL.BIN'
MAP_TABLE=0x3542f0
SPEC=ROOT/'work/translation/en/public/library_title_followup.json'
DEST=ROOT/'work/ui/six-screen-fixes'


def verify_library(exe,blob,key):
    oa,sa,count=TABLES[key]
    offsets=struct.unpack_from('<%dI'%(count+1),exe,oa)
    sizes=struct.unpack_from('<%dI'%count,exe,sa)
    require(offsets[0]==0 and offsets[-1]==len(blob) and list(offsets)==sorted(set(offsets)),key+' archive bounds')
    for i,(lo,hi) in enumerate(zip(offsets,offsets[1:])):
        raw,used=decode(blob[lo:hi])
        require(len(raw)==sizes[i] and not any(blob[lo+used:hi]),key+' record read/padding '+str(i))
        fields(raw)
    return count


def build(disc):
    cfg=json.loads(SPEC.read_text(encoding='utf-8'));base={n:disc.read(n) for n in cfg['base_members']}
    require({n:sha(b) for n,b in base.items()}==cfg['base_members'],'Follow-up base drift')
    exe=bytearray(base[EXE]);members={};library=[]
    for key,(oa,sa,count) in TABLES.items():
        name='DATA/MTVZKN'+key+'.BIN';blob=base[name]
        offsets=list(struct.unpack_from('<%dI'%count,exe,oa));ends=offsets[1:]+[len(blob)]
        sizes=list(struct.unpack_from('<%dI'%count,exe,sa));chunks=[];new_offsets=[];cursor=0
        changed={r['record']:[] for r in cfg['library'] if r['set']==key}
        for r in cfg['library']:
            if r['set']==key:changed[r['record']].append(r)
        for i,(lo,hi) in enumerate(zip(offsets,ends)):
            chunk=blob[lo:hi]
            if i in changed:
                raw=decode(chunk)[0];header,rows=fields(raw);targets={r['tag']:r for r in changed[i]};out=[]
                for tag,value in rows:
                    if tag in targets:
                        r=targets[tag];require(sha(value)==r['before_sha256'],'Library text preimage')
                        require(text(value).replace('Lancerow Dawell','Lancerow Darwell')==r['text'],'Library name-only edit')
                        value=encode(r['text'])
                    out.append((tag,value))
                require(set(targets)<=set(dict(rows)),'Missing library tag')
                result=serialize(header,out);require(fields(result)==(header,out),'Library structure')
                sizes[i]=len(result);chunk=banlz.compress_record(result);chunk+=bytes((-len(chunk))%16)
                require(decode(chunk)[0]==result,'Library compression')
            new_offsets.append(cursor);chunks.append(chunk);cursor+=len(chunk)
        # The terminal offset is part of the loader's table, not padding.
        old_end=struct.unpack_from('<I',exe,oa+count*4)[0]
        struct.pack_into('<%dI'%(count+1),exe,oa,*new_offsets,cursor)
        struct.pack_into('<%dI'%count,exe,sa,*sizes)
        result=b''.join(chunks);verified=verify_library(exe,result,key)
        if result!=blob:members[name]=result
        library.append(dict(set=key,records_verified=verified,old_end=old_end,new_end=cursor))
    restored=bytearray(exe)
    for oa,sa,n in TABLES.values():
        restored[oa:oa+(n+1)*4]=base[EXE][oa:oa+(n+1)*4]
        restored[sa:sa+n*4]=base[EXE][sa:sa+n*4]
    require(restored==base[EXE],'Unrelated executable changes')
    stage=base[STAGE];hb=base[HB];offs=struct.unpack_from('<69I',hb,TABLE);edits={}
    for row in cfg['stage']:
        c=row['chunk'];raw=edits.get(c,decode(stage[offs[c]:offs[c+1]])[0]);at,cap=row['offset'],row['capacity']
        require(sha(raw[at:at+cap])==row['before_sha256'],'Stage text identity')
        for p in row['pointer_sites']:
            require(struct.unpack_from('<I',raw,p)[0]==0x8045f0+at,'Stage pointer binding')
        value=row['text'].encode('cp932');require(len(value)<cap,'Stage field capacity')
        out=raw[:at]+value+bytes(cap-len(value))+raw[at+cap:]
        require(len(out)==len(raw) and out[:at]==raw[:at] and out[at+cap:]==raw[at+cap:],'Stage protected bytes')
        if row['kind']=='dialogue':
            lines=row['text'].splitlines()[1:];require(len(lines)<=3 and max(map(px,lines))<=480,'Expanded squad-name layout')
        edits[c]=out
    members[STAGE],members[HB],_=repack(stage,hb,edits)
    no=struct.unpack_from('<69I',members[HB],TABLE)
    for c in range(68):
        a=stage[offs[c]:offs[c+1]];b=members[STAGE][no[c]:no[c+1]]
        require(decode(b)[0]==edits[c] if c in edits else a==b,'Stage chunk preservation')
    # Recompress whole selected map records: shared dictionary references make
    # direct edits to compressed literals unsafe for unrelated map data.
    DEST.mkdir(parents=True,exist_ok=True)
    old=base[MAP];mo=struct.unpack_from('<202I',base[EXE],MAP_TABLE);map_edits={}
    for row in cfg['terrain']:
        c=row['chunk'];lo,hi=mo[c:c+2];raw=decode(old[lo:hi])[0]
        require(sha(raw)==row['decoded_sha256'],'Map source identity')
        expected=bytearray(raw)
        for f in row['fields']:
            p=f['offset'];require(sha(raw[p:p+5])==f['before_sha256'],'Terrain field identity');expected[p:p+5]=b'Arid\0'
        plain=DEST/f'map-{c}.decoded';packed=DEST/f'map-{c}.banlz';plain.write_bytes(expected)
        subprocess.run([str(PACKER),str(plain),str(packed),'96','optimal'],check=True,capture_output=True)
        data=packed.read_bytes();require(decode(data)[0]==expected,'Map recompression changed protected data')
        map_edits[c]=data+bytes((-len(data))%16)
    chunks=[];offsets=[];cursor=0
    for c,(lo,hi) in enumerate(zip(mo,mo[1:])):
        data=map_edits.get(c,old[lo:hi]);offsets.append(cursor);chunks.append(data);cursor+=len(data)
    members[MAP]=b''.join(chunks)
    struct.pack_into('<202I',exe,MAP_TABLE,*offsets,cursor)
    # Map decoded sizes do not change; all nonselected compressed records do
    # remain byte-for-byte copies, including translated globe title pictures.
    members[EXE]=bytes(exe)
    vt=base[VT1];vo=struct.unpack_from('<109I',base[EXE],VT1_TABLE);lo,hi=vo[28:30]
    raw=decode(vt[lo:hi])[0];require(sha(raw)==cfg['subtitle']['decoded_sha256'],'Subtitle source identity')
    p=list(pictures(raw))[0];before=indices(raw,p);after=before.copy();mask=np.zeros(before.shape,bool)
    for x,y,r,b in cfg['subtitle']['clear_boxes']:after[y:b,x:r]=0;mask[y:b,x:r]=True
    require(np.array_equal(before[~mask],after[~mask]),'Title frame or complete subtitle changed')
    out=bytearray(raw);put(out,p,after)
    require(out[:p['start']]==raw[:p['start']] and out[p['end']:]==raw[p['end']:],'Title metadata/palette changed')
    replacement,size=pack(bytes(out),vt[lo:hi],'subtitle-single-0.3.25')
    members[VT1]=vt[:lo]+replacement+vt[hi:]
    DEST.mkdir(parents=True,exist_ok=True)
    Image.fromarray(palette(raw,p['end'],64)[:16][after]).save(DEST/'subtitle-single-0.3.25.png')
    return members,dict(library=library,library_name_fields=len(cfg['library']),stage=cfg['stage'],
        terrain_fields=sum(len(r['fields']) for r in cfg['terrain']),terrain_maps=len(cfg['terrain']),
        subtitle=dict(start=lo,end=hi,compressed_bytes=size,clear_boxes=cfg['subtitle']['clear_boxes']),
        all_unrelated_decoded_bytes_identical=True,emulator='pending')
