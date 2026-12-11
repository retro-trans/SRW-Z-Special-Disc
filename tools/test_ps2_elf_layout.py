"""Regress the public ELF's same-block segment transition and its packaging fix."""
import unittest
from sp_disc import ROOT, SOURCE, EXE, Disc, sha
from ps2_elf_layout import apply, unpack_for_editing, simulate_loadfile, BLOCK_SIZES


class PS2LayoutTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.native=Disc(SOURCE).read(EXE)
        cls.public=(ROOT/'work/cache/hardware-compatibility/public-0.3.20.elf').read_bytes()
        assert sha(cls.public)=='74c592e4e6e145d92ac777d859fa82c1ccb5121868d7f9a4e799806a9ef6eb9d'
        cls.latest=Disc(ROOT/'work/output/SRW Z Special Disc English v0.3.28.iso').read(EXE)

    def test_native_passes_public_regresses_and_packing_repairs_model(self):
        for block in BLOCK_SIZES:
            self.assertTrue(simulate_loadfile(self.native,block)['ok'])
            for exe in (self.public,self.latest):
                failure=simulate_loadfile(exe,block)
                self.assertFalse(failure['ok'])
                self.assertEqual(failure['segment_va'],0x81c970)
                fixed,_=apply(exe)
                self.assertTrue(simulate_loadfile(fixed,block)['ok'])

    def test_lossless_roundtrip_idempotence_and_guards(self):
        for exe in (self.public,self.latest):
            fixed,_=apply(exe)
            self.assertEqual(unpack_for_editing(fixed),exe)
            self.assertEqual(apply(fixed)[0],fixed)
            broken=bytearray(fixed);broken[0x3cb780]=1
            with self.assertRaises(ValueError):unpack_for_editing(broken)


if __name__=='__main__':unittest.main()
