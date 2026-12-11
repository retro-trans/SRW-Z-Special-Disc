"""Regressions for final-entry archive bounds and expanded dialogue tokens."""
import json,struct,unittest
from sp_disc import ROOT,EXE,Disc,decode
from library_text import TABLES,fields,text
from library_title_followup import verify_library,SPEC
from story_layout import px


class LibraryFollowupTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.disc=Disc(ROOT/'work/output/SRW Z Special Disc English v0.3.24.iso')
        cls.exe=cls.disc.read(EXE)

    def test_old_terminal_offsets_fail_then_all_records_load(self):
        total=0
        for key,(oa,sa,n) in TABLES.items():
            blob=self.disc.read('DATA/MTVZKN'+key+'.BIN')
            with self.assertRaises(ValueError):verify_library(self.exe,blob,key)
            fixed=bytearray(self.exe);struct.pack_into('<I',fixed,oa+n*4,len(blob))
            total+=verify_library(fixed,blob,key)
            if key=='RT':
                lo,hi=struct.unpack_from('<2I',fixed,oa+(n-1)*4)
                name=dict(fields(decode(blob[lo:hi])[0])[1])['RBTN']
                self.assertEqual(text(name),'Shurouga')
            # An out-of-bounds or inverted last read must never pass validation.
            struct.pack_into('<I',fixed,oa+n*4,len(blob)+16)
            with self.assertRaises(ValueError):verify_library(fixed,blob,key)
        self.assertEqual(total,795)

    def test_dialogue_preserves_token_and_reserves_full_width_name(self):
        cfg=json.loads(SPEC.read_text(encoding='utf-8'))
        row=next(r for r in cfg['stage'] if r['kind']=='dialogue')
        self.assertEqual(row['text'].count('$c'),1)
        lines=row['text'].splitlines()[1:]
        self.assertEqual(len(lines),3)
        self.assertEqual(px('$c'),240)
        for line in lines:
            self.assertLessEqual(px(line),480)
            self.assertLessEqual(px(line.replace('$c','ＺＥＵＴＨ')),480)
        self.assertLess(len(row['text'].encode('cp932')),row['capacity'])


if __name__=='__main__':unittest.main()
