"""Execute the patched header calculation and native format accessor."""
import unittest
import struct
from sp_disc import ROOT, Disc, EXE
from library_header_layout import apply, START, END, LABELS
from test_bazaar_backlog import CPU


class LibraryHeaderTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base=Disc(ROOT/'work/output/SRW Z Special Disc English v0.3.26.iso').read(EXE)
        cls.exe,cls.report=apply(cls.base)

    def test_positions_and_render_inputs(self):
        expected={'Robot Library':49,'Characters':65,'Glossary':75}
        for va,label in LABELS.items():
            for alpha in (64,128,255):
                c=CPU(self.exe)
                for r in range(1,32):c.r[r]=0x123000+r
                c.r[20]=0x900000;c.r[19]=alpha
                c.put(0x900000,struct.pack('<I',va));before=dict(c.mem)
                saved=c.r.copy();c.run(START,END)
                self.assertEqual(30+c.r[22],expected[label])
                self.assertEqual(c.r[2],0x47a690)
                self.assertEqual(c.r[17],va)
                self.assertEqual(c.r[16],alpha)
                self.assertEqual(c.mem,before)
                for r in set(range(1,32))-{2,3,4,8,9,16,17,22,31}:
                    self.assertEqual(c.r[r],saved[r],r)

    def test_preimage_and_protected_bytes(self):
        from inspect_english_runtime import B_BASE
        self.assertEqual(self.exe[:START-B_BASE],self.base[:START-B_BASE])
        self.assertEqual(self.exe[END-B_BASE:],self.base[END-B_BASE:])
        self.assertEqual(apply(self.exe)[0],self.exe)
        broken=bytearray(self.base);broken[START-B_BASE]^=1
        with self.assertRaises(ValueError):apply(broken)


if __name__=='__main__':unittest.main()
