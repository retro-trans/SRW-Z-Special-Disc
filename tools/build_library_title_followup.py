"""Build v0.3.25 library loading, subtitle and text fixes; dry run unless --write."""
import argparse, hashlib, json, shutil, struct, subprocess
from sp_disc import ROOT, SOURCE, SOURCE_SHA, EXE, Disc, require, file_sha
from library_title_followup import build, SPEC, STAGE, HB, MAP
from sp_disc import VT1
from build_bonus_results import plan


BASE_SHA='52a3bd8c267cdcd2a7bedff8a9f5fdb34bfa0029919f9b1fa21880849c67f8a9'


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write',action='store_true');p.add_argument('--patch',action='store_true')
    args=p.parse_args()
    base=ROOT/'work/output/SRW Z Special Disc English v0.3.24.iso'
    target=ROOT/'work/output/SRW Z Special Disc English v0.3.25.iso'
    disc=Disc(base); runtime=Disc(base,True)
    require(all(disc.read(n)==runtime.read(n) for n in json.loads(SPEC.read_text(encoding='utf-8'))['base_members']),'ISO/runtime inputs disagree')
    members,report=build(disc)
    writes,placements=plan(disc,{n:b for n,b in members.items() if n not in (EXE,VT1)})
    old=disc.read(EXE);new=members[EXE]
    require(len(new)==len(old),'Executable allocation changed')
    # Coalesce only actual executable edits. Keep the executable at its LBA.
    at=0
    while at<len(old):
        if old[at]==new[at]:at+=1;continue
        lo=at
        while at<len(old) and old[at]!=new[at]:at+=1
        writes.append((disc.entries[EXE]['lba']*2048+lo,new[lo:at]))
    # The large title archive retains its extent; only one record changes.
    lo,hi=report['subtitle']['start'],report['subtitle']['end']
    writes.append((disc.entries[VT1]['lba']*2048+lo,members[VT1][lo:hi]))
    writes.sort()
    require(all(a+len(b)<=c for (a,b),(c,d) in zip(writes,writes[1:])), 'Overlapping disc writes')
    print(json.dumps(dict(version='0.3.25',library=report['library'],terrain_fields=report['terrain_fields'],stage_fields=len(report['stage'])),indent=2),flush=True)
    if not args.write:
        print('DRY RUN: no game files written');return
    require(not target.exists() and not target.with_suffix('.xdelta').exists(),'Candidate already exists')
    require(file_sha(base)==BASE_SHA,'Wrong v0.3.24 input image')
    if args.patch:require(file_sha(SOURCE)==SOURCE_SHA,'Wrong clean source image')
    print('Writing v0.3.25 image...',flush=True)
    shutil.copyfile(base,target)
    with target.open('r+b') as f:
        for at,data in writes:f.seek(at);f.write(data)
    patched=Disc(target);running=Disc(target,True)
    for name,data in members.items():
        require(patched.read(name)==running.read(name)==data,'Member readback '+name)
    # Verify the entire image against exactly the planned writes, including
    # spans crossing chunk boundaries. Old extents and unrelated assets remain.
    print('Verifying all disc bytes...',flush=True)
    h=hashlib.sha256();at=0
    with base.open('rb') as a,target.open('rb') as b:
        while True:
            old=a.read(8<<20)
            if not old:require(not b.read(1),'Output size changed');break
            new=b.read(len(old));expected=bytearray(old)
            for off,data in writes:
                lo=max(at,off);hi=min(at+len(old),off+len(data))
                if lo<hi:expected[lo-at:hi-at]=data[lo-off:hi-off]
            require(new==expected,'Unexpected disc change at '+hex(at))
            h.update(new);at+=len(old)
    result=dict(version='0.3.25',base=base.name,base_sha256=BASE_SHA,iso=target.name,
        iso_sha256=h.hexdigest(),iso_bytes=target.stat().st_size,placements=placements,
        library_title_followup=report,all_other_bytes_identical=True,emulator='pending')
    if args.patch:
        patch=target.with_suffix('.xdelta');check=ROOT/'work/output/verify-library-title-followup-0.3.25.iso'
        require(not check.exists(),'Verification output exists')
        xdelta=ROOT.parent/'SRW Z/xdelta3.exe'
        print('Creating and reconstructing clean-disc patch...',flush=True)
        subprocess.run([str(xdelta),'-e','-9','-A','-s',str(SOURCE),str(target),str(patch)],check=True)
        subprocess.run([str(xdelta),'-d','-s',str(SOURCE),str(patch),str(check)],check=True)
        require(file_sha(check)==result['iso_sha256'],'Patch reconstruction mismatch')
        check.unlink()
        result['xdelta']=dict(name=patch.name,bytes=patch.stat().st_size,sha256=file_sha(patch),roundtrip_verified=True)
    target.with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='library_title_followup'},indent=2),flush=True)

if __name__=='__main__':main()
