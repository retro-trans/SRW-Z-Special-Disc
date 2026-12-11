"""Execute SP's effect selector and unaligned stores for all four bit states."""
import unittest
from sp_disc import ROOT, Disc, EXE
from inspect_english_runtime import B_BASE,u32
from weapon_effect_labels import apply,START,END


def execute(exe,flags):
    r=[0]*32;r[17]=0x900000;r[20]=0xa00000
    mem={0x900021:flags};mem.update({0xa00120+i:0xcc for i in range(0x60)})
    pc=START;pending=None
    for _ in range(200):
        if pc==END:return bytes(mem[0xa00120+i] for i in range(0x60))
        w=u32(exe,pc-B_BASE);op=w>>26;rs=w>>21&31;rt=w>>16&31;rd=w>>11&31;sa=w>>6&31
        imm=w&65535;simm=imm-65536 if imm&32768 else imm
        nxt=pc+4 if pending is None else pending;pending=None
        if w==0:pass
        elif op==0:
            fn=w&63
            if fn in (0x21,0x2d):r[rd]=(r[rs]+r[rt])&0xffffffffffffffff
            elif fn==0:r[rd]=(r[rt]<<sa)&0xffffffff
            elif fn==0x3c:r[rd]=(r[rt]<<(sa+32))&0xffffffffffffffff
            elif fn==0x3e:r[rd]=r[rt]>>(sa+32)
            else:raise AssertionError(hex(w))
        elif op==4:
            if r[rs]==r[rt]:pending=pc+4+simm*4
        elif op==9:r[rt]=(r[rs]+simm)&0xffffffff
        elif op==12:r[rt]=r[rs]&imm
        elif op==13:r[rt]=r[rs]|imm
        elif op==15:r[rt]=imm<<16
        elif op==36:r[rt]=mem[r[rs]+simm]
        elif op in (40,42,46):
            at=r[rs]+simm;v=(r[rt]&0xffffffff).to_bytes(4,'little')
            if op==40:mem[at]=v[0]
            elif op==46:
                for i in range(4-(at&3)):mem[at+i]=v[i]
            else:
                n=(at&3)+1
                for i in range(n):mem[(at&~3)+i]=v[4-n+i]
        else:raise AssertionError(hex(w))
        r[0]=0;pc=nxt
    raise AssertionError('Effect routine failed to return')


class WeaponEffectsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base=Disc(ROOT/'work/output/SRW Z Special Disc English v0.3.22.iso').read(EXE)
        cls.exe,cls.report=apply(cls.base)

    def test_all_flag_combinations_preserve_gameplay_and_neighbour_bytes(self):
        for flags in (0,1,2,3,0xfc,0xfd,0xfe,0xff):
            old=execute(self.base,flags);new=execute(self.exe,flags);expected=bytearray(old)
            slot=14
            if flags&2:
                expected[slot:slot+16]=b'Ignore Size'.ljust(16,b'\0');slot+=32
            if flags&1:expected[slot:slot+12]=b'Pierce'.ljust(12,b'\0')
            self.assertEqual(new,expected)

    def test_idempotence_and_preimage_guard(self):
        self.assertEqual(apply(self.exe)[0],self.exe)
        self.assertEqual(len(self.report['patches']),12)
        bad=bytearray(self.base);bad[0x3bb2a4-B_BASE]^=1
        with self.assertRaises(ValueError):apply(bad)

if __name__=='__main__':unittest.main()
