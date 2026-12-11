"""v0.3.22: native Bazaar heading, all scrolling ads, popup widths, scroll log."""
import json
import struct
from sp_disc import ROOT, SOURCE, EXE, Disc, decode, require, sha
from inspect_english_runtime import B_BASE, CAVE, CAVE_FILE, u32
from port_menu_runtime import NEW_CAVE, NEW_FILE
from backlog_runtime import apply as backlog_apply
from build_story import STAGE, HB, TABLE, repack
from menu_encoding import menu_encode
from setup_art import MEMBER as ART, pixels, PAGES
from episode_titles import pack

# These are short UI banners, not dialogue. Fixed native 128-byte allocations.
ADS = {
    '継戦能力を高めるためには……': 'For greater staying power in battle...',
    'どこでも変わらぬ品揃え。必要な品を確実供給。': 'The same selection, wherever you go. The supplies you need, guaranteed.',
    '多元世界が誕生して、もうすぐ一年！　限定品を大放出！': 'Nearly a year since the world merged! Limited items on sale!',
    '武器の地形適応はダメージに関係するぞ。': 'Weapon terrain ratings affect damage.',
    '防衛ラインの形成は機動力が鍵となる。': 'Mobility is the key to a solid defense line.',
    '幸運を味方につければ大儲け！': 'Use Luck to rake in the cash!',
    '何をやるにも気力は大切！': 'Morale matters in everything you do!',
    '現場へ急げ！　機動力が勝敗を分ける！': 'Hurry to the front! Mobility decides the battle!',
    '資金泥棒に獲物を渡すな！': "Don't let money thieves steal your prey!",
    '突撃部隊に戦力を集中させろ。': 'Concentrate your forces in the assault team.',
    '相手は強敵揃い！　最高のセットアップを目指せ！': 'Tough enemies ahead! Bring your best setup!',
}
SLOTS = {1:0x3ac4,2:0x4854,3:0x5574,4:0x4904,8:0x4624,9:0x49d4,
    13:0x5164,14:0x5144,15:0x4414,18:0x6ac4,19:0x43a4,20:0x4b64,
    25:0x2984,27:0x2414,28:0x8914,39:0x23f4,40:0x2114,41:0x20a4,
    42:0x1e34,43:0x1d34,45:0x33b4,46:0x2304,47:0x1fd4,48:0x2644,
    51:0x3714,52:0x2394,53:0x26d4,54:0x28e4,55:0x2724,56:0x28f4,
    60:0x13f4,61:0x1744}
MEASURE, STUB, FLAG = 0x13A5A0, 0x81EC80, 0x81ECF8
SITES = (0x37D97C, 0x37EEAC)


def foff(va):
    return NEW_FILE+va-NEW_CAVE if va >= NEW_CAVE else va-B_BASE


def jal(va): return 0x0c000000 | va >> 2


def popup_apply(exe):
    """Enable the donor's scoped width measure at the two matching SP sites.

    Font-loop code and width map were already relocated by port_menu_runtime;
    this unreachable wrapper still contains donor pointers. No global change
    to measurement semantics, allocations, font size, or heap boundaries.
    """
    donor=(ROOT/'work/cache/english-runtime/english.elf').read_bytes()
    old=struct.unpack_from('<12I',donor,CAVE_FILE+0x78c380-CAVE)
    new=list(old)
    new[3]=new[7]=0x3c010082
    new[4]=0xa038ecf8; new[5]=jal(MEASURE); new[8]=0xa020ecf8
    require(u32(exe,foff(0x13a618))==0x08000000|0x81eb10>>2,'Width loop hook drift')
    require(exe[foff(FLAG)]==0,'Scoped width flag must start clear')
    # Its 96-byte map must exactly match the installed normal widths.
    order=[46,34,39,33,44,45,63]+list(range(48,58))+list(range(65,91))+list(range(97,123))
    expected=bytearray([13]*96)
    widths=exe[foff(0x81e260):foff(0x81e260)+69]
    for i,c in enumerate(order):expected[c-32]=widths[i]+1
    require(exe[foff(0x81f1a0):foff(0x81f1a0)+96]==expected,'Popup width map drift')
    out=bytearray(exe); changes=[]
    def change(va,before,after):
        at=foff(va);now=u32(exe,at)
        require(now in (before,after),'Popup preimage drift at '+hex(va))
        if now!=after:
            struct.pack_into('<I',out,at,after)
            changes.append(dict(va=hex(va),offset=at,before=now,after=after))
    for i,(a,b) in enumerate(zip(old,new)):change(STUB+4*i,a,b)
    for site in SITES:change(site,jal(MEASURE),jal(STUB))
    return bytes(out),dict(patches=changes,sites=[hex(v) for v in SITES],stub=hex(STUB),flag=hex(FLAG))


def build(disc):
    exe,popup=popup_apply(disc.read(EXE));exe,backlog=backlog_apply(exe)
    # Restore both native Japanese heading fragments. The prior EP tile
    # overlaps the top two rows of the vowel-stroke fragment.
    art=disc.read(ART); native=Disc(SOURCE).read(ART)
    before=pixels(art,5); orig=pixels(native,5); after=before.copy()
    after[0:64,0:142]=orig[0:64,0:142]
    after[28:38,142:198]=orig[28:38,142:198]
    out=bytearray(art);p=PAGES[5]+64;out[p:p+32768]=pack(after)
    restored=bytes(out)
    mask=before!=after
    protected=mask.copy();protected[:64,:142]=False;protected[28:38,142:198]=False
    require(not protected.any(),'Title restoration escaped heading cells')
    stage,hb=disc.read(STAGE),disc.read(HB)
    offsets=struct.unpack_from('<69I',hb,TABLE)
    edits={};rows=[];hits=[]
    for i,(lo,hi) in enumerate(zip(offsets,offsets[1:])):
        raw=decode(stage[lo:hi])[0];new=bytearray(raw)
        # Discover every remaining Japanese banner, then pin its identity.
        start=0
        while (pos:=raw.find(bytes.fromhex('62006200'),start))>=0:
            at=pos+16;start=pos+4
            slot=raw[at:at+128];value=slot.split(b'\0')[0]
            try:source=value.decode('cp932')
            except UnicodeDecodeError:continue
            if source not in ADS:continue
            require(SLOTS.get(i)==at,'Unbound Bazaar banner')
            require(slot==value+bytes(128-len(value)),'Banner padding changed')
            text=ADS[source];encoded=menu_encode(text)
            require(len(encoded)<128,'Banner exceeds native field')
            new[at:at+128]=encoded+bytes(128-len(encoded))
            hits.append(i)
            rows.append(dict(chunk=i,offset=at,capacity=128,text=text,encoded_bytes=len(encoded),
                source_sha256=sha(slot),context_sha256=sha(raw[at-48:at+140])))
        if new!=raw:
            repaired=bytearray(new);at=SLOTS[i];repaired[at:at+128]=raw[at:at+128]
            require(repaired==raw,'Change outside banner slot')
            edits[i]=bytes(new)
    require(hits==list(SLOTS),'Incomplete Bazaar banner coverage')
    new_stage,new_hb,sizes=repack(stage,hb,edits)
    new_offsets=struct.unpack_from('<69I',new_hb,TABLE)
    for i,(lo,hi) in enumerate(zip(new_offsets,new_offsets[1:])):
        old=stage[offsets[i]:offsets[i+1]];new=new_stage[lo:hi]
        require(decode(new)[0]==(edits[i] if i in edits else decode(old)[0]),'Stage readback')
        if i not in edits:require(new==old,'Untouched stage compressed data changed')
    return {EXE:exe,ART:restored,STAGE:new_stage,HB:new_hb},dict(popup=popup,backlog=backlog,
        title=dict(page=5,rects=[[0,0,142,64],[142,28,198,38]],native_cell_sha256=sha(orig[:64,:142].tobytes()),
            changed_pixels=int(mask.sum()),english_subtitle_preserved=True),banners=rows,
        stage_chunks_verified=68,untouched_chunks_identical=True)
