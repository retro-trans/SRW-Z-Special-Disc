"""Translate code-built weapon effects, following SRW Z patch_effect_strings.py.

SP uses unaligned word stores into two 32-byte display fields. Retain every
store, effect-bit test and buffer address; change only constant immediates.
"""
import struct
from sp_disc import ROOT, SOURCE, EXE, Disc, require, sha
from inspect_english_runtime import B_BASE, u32
from save_summary_text import width

START,END=0x3bb27c,0x3bb328
LABELS=[
    dict(id='ignore-size',text='Ignore Size',source='サイズ補正無視',
         pairs=[(0x3bb294,0x3bb2a0),(0x3bb2a8,0x3bb2b0),(0x3bb2b8,0x3bb2c0),(None,0x3bb2c8)]),
    dict(id='barrier-pierce',text='Pierce',source='バリア貫通',
         pairs=[(0x3bb2f8,0x3bb2fc),(0x3bb300,0x3bb308),(None,0x3bb314)])]


def apply(exe):
    native=(ROOT/'work/cache/english-runtime/special.elf').read_bytes()
    out=bytearray(exe);changes=[];allowed=set();labels=[]
    for row in LABELS:
        pairs=row['pairs'];cap=len(pairs)*4
        source=row['source'].encode('cp932').ljust(cap,b'\0')
        encoded=row['text'].encode('ascii')
        require(len(encoded)<cap and width(row['text'])<=180,'Effect label capacity/width')
        encoded=encoded.ljust(cap,b'\0')
        for i,(hi,lo) in enumerate(pairs):
            value=int.from_bytes(source[i*4:i*4+4],'little')
            new=int.from_bytes(encoded[i*4:i*4+4],'little')
            low=u32(native,lo-B_BASE)
            require(low>>26==13 and low&65535==value&65535,'Native ORI identity')
            if hi is None:
                require(value>>16==new>>16==0 and (low>>21&31)==0,'Missing LUI cannot hold high bytes')
            else:
                high=u32(native,hi-B_BASE)
                require(high>>26==15 and high&65535==value>>16,'Native LUI identity')
                require((high>>16&31)==(low>>21&31),'Immediate register pairing')
            for va,imm in [(lo,new&65535)]+([(hi,new>>16)] if hi else []):
                at=va-B_BASE;before=u32(native,at);after=(before&0xffff0000)|imm;now=u32(exe,at)
                require(now in (before,after),'Effect code preimage at '+hex(va))
                allowed.add(at)
                struct.pack_into('<I',out,at,after)
                if now!=after:changes.append(dict(va=hex(va),offset=at,before=now,after=after))
        labels.append(dict(id=row['id'],text=row['text'],meaning='Barrier Pierce' if row['id']=='barrier-pierce' else 'Ignore Size',
            capacity=cap,width=width(row['text']),source_sha256=sha(source),pairs=pairs))
    for at in range(START-B_BASE,END-B_BASE,4):
        if at not in allowed:require(exe[at:at+4]==native[at:at+4],'Effect control/store code changed')
    restored=bytearray(out)
    for at in allowed:restored[at:at+4]=exe[at:at+4]
    require(restored==exe,'Edit outside effect immediates')
    return bytes(out),dict(labels=labels,patches=changes,code_span=[START,END],
        gameplay_flags_stores_and_buffer_addresses_unchanged=True)


def build(disc):
    exe,report=apply(disc.read(EXE))
    return {EXE:exe},report
