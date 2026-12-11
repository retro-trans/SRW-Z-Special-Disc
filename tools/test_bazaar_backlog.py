"""Run the actual popup measure and scroll-view copy, including delay slots."""
import struct
import unittest
from sp_disc import ROOT, Disc, EXE
from bazaar_backlog import popup_apply, foff, STUB, FLAG, SITES, MEASURE
from backlog_runtime import apply, CONV
from story_runtime import convert
from port_menu_runtime import NEW_FILE
from menu_encoding import menu_encode


class CPU:
    def __init__(self, exe):
        self.exe=exe;self.r=[0]*32;self.mem={};self.pc=0;self.pending=None
        self.r[29]=0x1f00000;self.r[31]=0xdead00

    def put(self,at,data): self.mem.update({at+i:v for i,v in enumerate(data)})

    def read(self,at,n=1):
        out=[]
        for a in range(at,at+n):
            if a in self.mem:out.append(self.mem[a])
            elif 0x100000<=a<0x900000:
                o=foff(a);assert 0<=o<len(self.exe),hex(a);out.append(self.exe[o])
            else:raise AssertionError('Read beyond initialized memory: '+hex(a))
        return int.from_bytes(bytes(out),'little')

    def cstr(self,at):
        out=bytearray()
        while (c:=self.read(at+len(out))):
            out.append(c);assert len(out)<560
        return bytes(out)

    def run(self,start,stop):
        self.pc=start
        signed=lambda x,n=32: (x&((1<<n)-1))-(1<<n) if x&(1<<(n-1)) else x&((1<<n)-1)
        for _ in range(50000):
            if self.pc==stop:return
            pc=self.pc;w=self.read(pc,4);op=w>>26
            rs,rt,rd,sa,fn=w>>21&31,w>>16&31,w>>11&31,w>>6&31,w&63
            imm=w&65535;sim=signed(imm,16);r=self.r
            nxt=self.pending if self.pending is not None else pc+4;self.pending=None
            if op==0:
                if fn==0:r[rd]=(r[rt]<<sa)&0xffffffff
                elif fn==2:r[rd]=(r[rt]&0xffffffff)>>sa
                elif fn==3:r[rd]=signed(r[rt])>>sa
                elif fn in (0x21,0x2d):r[rd]=r[rs]+r[rt]
                elif fn==0x23:r[rd]=r[rs]-r[rt]
                elif fn==0x25:r[rd]=r[rs]|r[rt]
                elif fn==0x2a:r[rd]=int(signed(r[rs])<signed(r[rt]))
                elif fn==0x2b:r[rd]=int((r[rs]&0xffffffff)<(r[rt]&0xffffffff))
                elif fn==8:self.pending=r[rs]
                elif fn==0x3c:r[rd]=r[rt]<<(sa+32)
                elif fn==0x3f:r[rd]=signed(r[rt],64)>>(sa+32)
                else:raise AssertionError((hex(pc),hex(w)))
            elif op in (2,3):
                if op==3:r[31]=pc+8
                self.pending=(w&0x3ffffff)<<2
            elif op in (4,5):
                if (r[rs]==r[rt])==(op==4):self.pending=pc+4+sim*4
            elif op==1:
                assert rt==1
                if signed(r[rs])>=0:self.pending=pc+4+sim*4
            elif op==9:r[rt]=(r[rs]+sim)&0xffffffff
            elif op==11:r[rt]=int((r[rs]&0xffffffff)<(sim&0xffffffff))
            elif op==12:r[rt]=r[rs]&imm
            elif op==13:r[rt]=r[rs]|imm
            elif op==15:r[rt]=imm<<16
            elif op in (0x20,0x21,0x23,0x24,0x25,0x1e):
                size={0x20:1,0x21:2,0x23:4,0x24:1,0x25:2,0x1e:16}[op]
                v=self.read((r[rs]+sim)&0xffffffff,size)
                r[rt]=signed(v,size*8)&0xffffffffffffffff if op in (0x20,0x21) else v
            elif op in (0x28,0x29,0x2b,0x1f):
                size={0x28:1,0x29:2,0x2b:4,0x1f:16}[op]
                self.put((r[rs]+sim)&0xffffffff,(r[rt]&((1<<(size*8))-1)).to_bytes(size,'little'))
            else:raise AssertionError((hex(pc),hex(w)))
            r[0]=0;self.pc=nxt
        raise AssertionError('Machine code did not return')


class BazaarBacklogTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base=Disc(ROOT/'work/output/SRW Z Special Disc English v0.3.21.iso').read(EXE)
        cls.exe,cls.popup=popup_apply(cls.base);cls.exe,cls.backlog=apply(cls.exe)
        cls.table=cls.exe[NEW_FILE+0x14c:NEW_FILE+0x14c+190]

    def measure(self,raw,scoped=True):
        c=CPU(self.exe);c.put(0x900000,raw+b'\0');c.r[4]=0x900000;c.r[5]=1
        c.put(0x4ed5c0,bytes(64))
        c.put(0x4ed5ec,struct.pack('<h',22));c.put(0x4ed5f4,struct.pack('<h',13))
        c.put(0x4ed5c8,struct.pack('<h',22));c.put(0x4ed5f8,struct.pack('<h',1))
        saved={i:0x123000+i for i in range(16,21)}
        for i,v in saved.items():c.r[i]=v
        c.run(STUB if scoped else MEASURE,0xdead00)
        self.assertEqual(c.r[29],0x1f00000)
        self.assertEqual(c.read(FLAG),0)
        for i,v in saved.items():self.assertEqual(c.r[i],v)
        return c.r[2]

    def test_popup_matches_glyph_advances(self):
        for text in ['Apogee Motor','Propellant Tank','Mega Booster','A','Odd','', '" will be bought.']:
            raw=menu_encode(text)
            widths=self.exe[foff(0x81f1a0):foff(0x81f1a0)+96]
            expected=sum(widths[ord(c)-32] for c in text)
            self.assertEqual(self.measure(raw),expected,text)
        self.assertNotEqual(self.measure(b'Apogee Motor'),self.measure(b'Apogee Motor',False))

    def test_scoped_sites_and_guards(self):
        for at in SITES:self.assertEqual(struct.unpack_from('<I',self.exe,foff(at))[0],0xc000000|STUB>>2)
        self.assertEqual(popup_apply(self.exe)[0],self.exe)
        self.assertEqual(len(self.popup['patches']),7)
        bad=bytearray(self.base);bad[foff(SITES[0])]^=1
        with self.assertRaises(ValueError):popup_apply(bad)

    def test_actual_scroll_row_call_keeps_punctuation_and_terminator(self):
        cases=[b'Aww... I wanted to watch the fight',b'Know your place, Jie.',
            b'Now that we have Scirocco and Dewey',bytes(range(32,127)),b'A'*255,
            '「あいう」123:45...'.encode('cp932')]
        for raw in cases:
            c=CPU(self.exe);src,dst=0x900000,0x62ec60;sp=c.r[29]
            c.put(src,raw+b'\0');c.put(dst,b'\xcc'*560)
            c.r[4]=dst;c.r[6]=len(raw);c.r[16]=src;c.r[2]=0
            c.put(sp+0xa8,struct.pack('<I',len(raw)))
            c.run(0x225fd0,0x225b90)
            expected=convert(raw,self.table)
            self.assertEqual(c.r[6],dst)
            self.assertEqual(c.cstr(dst),expected)
            self.assertEqual(c.read(dst+len(expected)+1),0xcc)
            # A second pass (already encoded story text) must not expand again.
            from backlog_runtime import run_conv
            self.assertEqual(run_conv(self.exe,expected),expected)

if __name__=='__main__':unittest.main()
