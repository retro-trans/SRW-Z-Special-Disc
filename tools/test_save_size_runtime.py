"""Regression checks for executable UI placeholders consumed at startup."""
import json
import unittest
from sp_disc import ROOT, Disc, EXE
from menu_encoding import menu_encode
from system_runtime_tokens import SAVE_SIZE_FIELDS, encode_system_field
from verify_save_size_runtime import trace


class SaveSizeRuntimeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.english = Disc(ROOT/'work/output/SRW Z Special Disc English v0.3.29.iso').read(EXE)
        cls.control = Disc(ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.34.iso').read(EXE)
        cls.single = Disc(ROOT/'work/output/SRW Z Special Disc Diagnostic v0.3.53.iso').read(EXE)
        rows = json.loads((ROOT/'work/analysis/system-text-reuse.json').read_text(encoding='utf-8'))['changes']
        cls.rows = sorted((r for r in rows if r['id'] in SAVE_SIZE_FIELDS), key=lambda r:r['offset'])

    def repair(self, source, rows):
        out = bytearray(source)
        for row in rows:
            encoded = encode_system_field(row['id'],row['text'])
            p, cap = row['offset'],row['capacity']
            out[p:p+cap] = encoded+bytes(cap-len(encoded))
        return bytes(out)

    def test_native_control_and_single_field_failure(self):
        self.assertTrue(trace(self.control)['completed'])
        failed = trace(self.single)
        self.assertFalse(failed['completed'])
        self.assertEqual(failed['copies'][0]['destination'],0)
        fixed = trace(self.repair(self.single,self.rows[:1]))
        self.assertTrue(fixed['completed'])
        self.assertTrue(fixed['only_expected_writes'])

    def test_each_of_four_markers_is_required(self):
        for count in range(4):
            with self.subTest(repaired=count):
                result = trace(self.repair(self.english,self.rows[:count]))
                self.assertFalse(result['completed'])
                self.assertEqual(len(result['copies']),count+1)
                self.assertEqual(result['copies'][-1]['destination'],0)
        fixed = self.repair(self.english,self.rows)
        self.assertEqual(sum(a != b for a,b in zip(fixed,self.english)),20)
        result = trace(fixed)
        self.assertTrue(result['completed'])
        self.assertEqual(result['substitutions_verified'],4)
        self.assertTrue(result['only_expected_writes'])

    def test_unrelated_ui_encoding_is_unchanged(self):
        self.assertEqual(encode_system_field('exe/3ad1f0','Checking memory card (PS2).'),
                         menu_encode('Checking memory card (PS2).'))

    def test_missing_or_ambiguous_marker_is_rejected(self):
        for value in ('Save requires 276KB.','999KB or 999KB.','9999KB.'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                encode_system_field('exe/3ad220',value)


if __name__ == '__main__':
    unittest.main()
