"""Self-checks of Round 48, with made-up copies in place of the manuscript.

    python -I -m pytest tests/test_round48.py
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import round48_run as r48  # noqa: E402
import runlog  # noqa: E402


class StandInRun:
    def __init__(self, **told):
        self.told = told

    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False

    def result(self, path):
        return ROOT / path


class Rule(unittest.TestCase):
    def test_the_higher_copy_decides_and_nothing_is_ever_a_lead(self):
        said = [tuple(r48.verdict(a, b).values()) for a, b in ((0, .5), (0, .53), (4.9, -1), (5, 0), (30, 40))]
        self.assertEqual(said, [("nothing", "nothing"), ("nothing", "cannot tell"), ("nothing", "cannot tell"), ("cannot tell",) * 2, ("cannot tell",) * 2])

    def test_the_marks_held(self):
        p = json.loads((ROOT / "results/round48/proof.json").read_text(encoding="utf-8"))
        self.assertTrue(p["plain mark holds"])
        self.assertEqual(sum(k["under 5.0"] for k in p["plain kinds"].values()), 0)


class Run(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory(dir=ROOT / "results/round48")
        inside = Path(self.folder.name).relative_to(ROOT).as_posix()
        self.ways = {w: (c, f"{inside}/{n}.md", n, f"{inside}/{c}.json") for w, (c, _, n, _) in r48.WAYS.items()}
        self.verdict, self.asked = f"{inside}/verdict.json", []

    def tearDown(self):
        self.folder.cleanup()

    def write_plans(self, status="published", leave_out=None):
        prints = [runlog.fingerprint(ROOT / f) for f in r48.FROZEN if f != leave_out]
        for c, plan, name, _ in self.ways.values():
            (ROOT / plan).write_text("\n".join([f"Status: {status}", f"Plan id: {name}", f"Seed: {r48.SEED}", *prints, r48.book.source(c)["fingerprint"]]), encoding="utf-8")

    def run_it(self, way):
        def read(**asked):
            self.asked.append((asked["copy"], r48.r38b.GONE in asked["pages"]))
            return []
        with mock.patch.object(r48.rb48, "running", lambda pages: 1.0), mock.patch.object(r48.r34, "with_page_facts", lambda pages: pages):
            return r48.run_once(way, read=read, start=StandInRun, ways=self.ways, verdict_file=self.verdict)

    def test_refuses_then_runs_once_each(self):
        for told in (None, dict(status="draft"), dict(leave_out="src/round36_finder.py"), dict(leave_out="results/round48/proof.json")):
            if told:
                self.write_plans(**told)
            with self.assertRaises(SystemExit):
                self.run_it(r48.FIRST)
        self.write_plans()
        with self.assertRaises(SystemExit):
            self.run_it(r48.SECOND)
        self.assertEqual(self.asked, [])
        self.assertIsInstance(self.run_it(r48.FIRST), str)
        self.assertEqual(self.run_it(r48.SECOND)["scores"], [1.0, 1.0])
        for way in (r48.FIRST, r48.SECOND):
            with self.assertRaises(SystemExit):
                self.run_it(way)
        self.assertEqual(self.asked, [("ZL3b", True), ("IT2a", False)])


if __name__ == "__main__":
    unittest.main()
