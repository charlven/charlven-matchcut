import json
import sys
import tempfile
import unittest
from pathlib import Path
from fractions import Fraction

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'skills/vlog-edit/scripts'))
from check_cut import check_revision, read_cut


class CheckCut(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'cut.json'
        self.original = read_cut(ROOT / 'examples/breakfast-before.json')
        self.data = json.loads((ROOT / 'examples/breakfast-after.json').read_text())
        self.rows = self.data['shots']

    def cut(self, root=None):
        self.path.write_text(json.dumps(self.data))
        return read_cut(self.path, root)

    def test_extension(self):
        self.assertEqual(check_revision(self.original, self.cut()), (['grinder'], ['reply']))

    def test_fraction(self):
        self.data['fps'] = '30000/1001'
        self.assertEqual(self.cut()[2]['quiet'].end, 5+Fraction(1001,500))

    def test_shift_loses_first_syllable(self):
        self.rows[2]['in_seconds'] = '8.11'
        with self.assertRaises(ValueError):
            check_revision(self.original, self.cut())

    def test_shorter_hold(self):
        self.rows[-1]['frames'] = 40
        with self.assertRaises(ValueError):
            check_revision(self.original, self.cut())

    def test_missing(self):
        self.rows.pop()
        with self.assertRaises(ValueError):
            check_revision(self.original, self.cut())

    def test_order(self):
        self.rows.reverse()
        start = 0
        for r in self.rows:
            r['start'] = start
            start += r['frames']
        with self.assertRaisesRegex(ValueError, 'reordered'):
            check_revision(self.original, self.cut())

    def test_invalid_input(self):
        for k,v in [('frames',False),('id','reply'),('start',1),('source','../a'),
                    ('in_seconds','nan'),('rate','1/0')]:
            with self.subTest(k=k):
                original = self.rows[0].copy()
                self.rows[0][k] = v
                with self.assertRaises((ValueError, ZeroDivisionError)):
                    self.cut()
                self.rows[0] = original

    def test_same_length_replacement(self):
        self.rows[0]['source'] = 'wrong.mov'
        with self.assertRaises(ValueError):
            check_revision(self.original, self.cut())

    def test_duplicate_json_field(self):
        self.path.write_text('{"fps":30,"fps":60,"shots":[]}')
        with self.assertRaisesRegex(ValueError, "duplicate JSON field"):
            read_cut(self.path)

    def test_different_fps(self):
        self.data['fps'] = 24
        with self.assertRaisesRegex(ValueError, 'frame rate changed'):
            check_revision(self.original, self.cut())

    def test_symlink_escape(self):
        root = self.path.parent / 'media'
        root.mkdir()
        try:
            (root / 'kitchen.mov').symlink_to(self.path)
        except OSError as exc:
            self.skipTest(f"Cannot create a symlink here: {exc}")
        with self.assertRaisesRegex(ValueError, 'quiet'):
            self.cut(root.resolve())
