"""Exercise each installed skill independently, using only local fixtures."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"
HEADERS = "shot_id,source,in_seconds,out_seconds\n"


class SelectsTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.source = self.root / "茶 1.mov"
        self.source.touch()
        self.csv = self.root / "selects.csv"
        self.cut = self.root / "cut.json"
        self.csv.write_text(HEADERS + "a,茶 1.mov,0,3\n", encoding="utf-8-sig")
        self.cut.write_text(json.dumps(dict(fps=30, shots=[
            dict(id="a", source=self.source.name, in_seconds=0, frames=90, start=0)
        ])), encoding="utf-8")

    def invoke(self, skill, *args, expected=0):
        script = "check_cut.py" if skill == "vlog-edit" else "check_selects.py"
        target = self.root / skill / ".agents/skills" / skill
        if not target.exists():
            shutil.copytree(ROOT / "skills" / skill, target)
        result = subprocess.run([sys.executable, str(target / "scripts" / script), *args],
                                cwd=target, capture_output=True, text=True)
        self.assertEqual(result.returncode, expected, result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result.stdout

    def both(self, code):
        self.invoke("vlog-opening", self.root, self.csv, expected=code)
        return self.invoke("vlog-edit", self.cut, "--selects", self.csv,
                           "--media-root", self.root, expected=code)

    def test_independent_installations(self):
        self.assertEqual(json.loads(self.both(0))["selects"]["a"]["status"], "full")

    def test_csv_contract(self):
        for text in (HEADERS, HEADERS + 'a,茶 1.mov,0,1,extra\n',
                     HEADERS + 'a,茶 1.mov,0,1\na,茶 1.mov,1,2\n',
                     'shot_id,source,in_seconds,out_seconds,source\na,x,0,1,茶 1.mov\n',
                     HEADERS + 'a,"茶 1.mov,0,1\n',
                     HEADERS + 'a,茶 1.mov,0,NaN\n',
                     HEADERS + 'a,茶 1.mov,3,2\n',
                     HEADERS + 'a,missing.mov,0,1\n',
                     HEADERS + 'a,../茶 1.mov,0,1\n'):
            with self.subTest(text=text):
                self.csv.write_text(text, encoding="utf-8")
                self.both(2)

    def test_breakfast(self):
        def check(*args):
            return json.loads(self.invoke("vlog-edit", *args, "--selects",
                                          EXAMPLES / "breakfast-selects.csv"))
        baseline = EXAMPLES / "breakfast-before.json"
        before = check(baseline)["selects"]
        self.assertEqual(before["grinder"]["status"], "absent")
        self.assertEqual(before["reply"]["status"], "partial")
        self.assertEqual(before["reply"]["missing_source_seconds"], [["48/5", "53/5"]])
        after = check(EXAMPLES / "breakfast-after.json", "--append-only", baseline)
        self.assertEqual(after["delta_seconds"], "2")
        self.assertTrue(all(s["status"] == "full" for s in after["selects"].values()))

    def report(self, segments):
        shots = []
        start = 0
        for index, (at, frames, rate, kind) in enumerate(segments):
            shots.append(dict(id=str(index), start=start, frames=frames, rate=rate,
                              source=self.source.name, in_seconds=at, kind=kind))
            start += frames
        self.cut.write_text(json.dumps(dict(fps=30, shots=shots)), encoding="utf-8")
        return json.loads(self.invoke("vlog-edit", self.cut, "--selects", self.csv))["selects"]["a"]

    def test_repeated_ranges_and_freezes(self):
        result = self.report([(0, 30, 1, "video"), (0, 30, 1, "video"),
                              (1, 30, 1, "freeze"), (2, 30, 1, "video")])
        self.assertEqual(result["missing_source_seconds"], [["1", "2"]])
        self.assertEqual(len(result["uses"]), 3)

    def test_split_coverage_and_speed(self):
        result = self.report([(2, 60, 2, "video"), (0, 120, "1/2", "video")])
        self.assertEqual(result["status"], "full")
        self.assertEqual(result["uses"][0]["program_seconds"], ["0", "1/2"])
        self.assertEqual(result["uses"][1]["program_seconds"], ["2", "6"])

    def test_end_is_exclusive(self):
        result = self.report([(3, 60, 1, "video"), (2, 60, 1, "still")])
        self.assertEqual(result["status"], "absent")
