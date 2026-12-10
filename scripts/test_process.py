import csv
import os
from pathlib import Path
import tempfile
import unittest
import process


class CorrectionTests(unittest.TestCase):
    def run_source(self, text):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'archive').mkdir()
            (root / 'data').mkdir()
            (root / 'archive/data.txt').write_text(text)
            previous = os.getcwd()
            try:
                os.chdir(root)
                process.parse()
            finally:
                os.chdir(previous)
            with (root / 'data/data.csv').open() as handle:
                return list(csv.DictReader(handle))

    def test_corrects_only_the_verified_bu52_typo(self):
        rows = self.run_source('BU52_414_414_province_oblast___Ruse__\nBU53_414_414_province_oblast___Ruse__\n')
        self.assertEqual(rows[0], {'region_code':'BU52','region_division':'province oblast','region_name':'Razgrad'})
        self.assertEqual(rows[1]['region_name'], 'Ruse')

    def test_already_correct_source_is_preserved(self):
        self.assertEqual(self.run_source('BU52_414_414_province_oblast___Razgrad__\n')[0]['region_name'], 'Razgrad')

    def test_changed_bu52_source_fails_for_review(self):
        with self.assertRaisesRegex(ValueError, 'BU52'):
            self.run_source('BU52_414_414_province_oblast___Unexpected__\n')
