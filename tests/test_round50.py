"""Self-checks of Round 50, with made-up copies in place of the manuscript.

    python -I -m pytest tests/test_round50.py
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace as Bag
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import round50_run as r50  # noqa: E402
import runlog  # noqa: E402


MARKS, CHECK = (json.loads((ROOT / f"results/round50/{f}.json").read_text(encoding="utf-8")) for f in ("marks", "check"))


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
    marks = {"x": {"mark": .05}, "y": {"mark": .1}}

    def said(self, a, b, passes=True):
        check = {"passes": passes, "message": {"one": {"covered by": ["x"]}, "two": {"covered by": ["x", "y"]}, "none": {"covered by": []}}}
        return r50.verdicts(a, b, self.marks, check)

    def test_both_copies_must_say_the_same(self):
        low, high, gap = {"x": .01, "y": .01}, {"x": .2, "y": .01}, {"x": None, "y": .01}
        self.assertEqual(self.said(low, low), ({"x": "nothing", "y": "nothing"}, {"one": "ruled out", "two": "ruled out", "none": "still open"}))
        self.assertEqual(self.said(high, high), ({"x": "lead", "y": "nothing"}, {"one": "still open", "two": "still open", "none": "still open"}))
        self.assertEqual(self.said(low, high)[0]["x"], "cannot tell")
        self.assertEqual(self.said(gap, gap), ({"x": "cannot tell", "y": "nothing"}, {"one": "still open", "two": "ruled out", "none": "still open"}))

    def test_a_failed_finder_says_nothing_at_all(self):
        low = {"x": .01, "y": .01}
        self.assertEqual(set(self.said(low, low, passes=False)[0].values()), {"cannot tell"})

    def test_reading(self):
        line = lambda kind, *w: Bag(kind=kind, words=list(w))  # noqa: E731
        pages = [Bag(leaf="f1", language="", lines=[line("P0", "ab", "c?", "d"), line("Lf", "x")]), Bag(leaf="f8", language="A", lines=[line("P0", "ab")])]
        self.assertEqual(r50.pages_of(pages), [("", [["ab", "?", "d"]])])


class Run(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory(dir=ROOT / "results/round50")
        inside = Path(self.folder.name).relative_to(ROOT).as_posix()
        self.ways = {w: (c, f"{inside}/{n}.md", n, f"{inside}/{c}.json") for w, (c, _, n, _) in r50.WAYS.items()}
        self.verdict, self.asked = f"{inside}/verdict.json", []

    def tearDown(self):
        self.folder.cleanup()

    def write_plans(self, status="published", leave_out=None):
        prints = [runlog.fingerprint(ROOT / f) for f in r50.FROZEN if f != leave_out]
        for c, plan, name, _ in self.ways.values():
            (ROOT / plan).write_text("\n".join([f"Status: {status}", f"Plan id: {name}", f"Seed: {r50.SEED}", *prints, r50.book.source(c)["fingerprint"]]), encoding="utf-8")

    def run_it(self, way):
        def read(**asked):
            self.asked.append((asked["copy"], r50.r38b.GONE in asked["pages"]))
            return []
        with mock.patch.object(r50.paths, "measures", lambda pages: {m: -1.0 for m in MARKS}), mock.patch.object(r50, "sizes", lambda pages: {}), mock.patch.object(r50.r34, "with_page_facts", lambda pages: pages):
            return r50.run_once(way, read=read, start=StandInRun, ways=self.ways, verdict_file=self.verdict)

    def test_refuses_then_runs_once_each(self):
        for told in (None, dict(status="draft"), dict(leave_out="src/round50_paths.py"), dict(leave_out="results/round50/check.json")):
            if told:
                self.write_plans(**told)
            with self.assertRaises(SystemExit):
                self.run_it(r50.FIRST)
        self.write_plans()
        with self.assertRaises(SystemExit):
            self.run_it(r50.SECOND)
        self.assertEqual(self.asked, [])
        self.assertIsInstance(self.run_it(r50.FIRST), str)
        self.assertEqual(set(self.run_it(r50.SECOND)["paths"].values()), {"nothing" if CHECK["passes"] else "cannot tell"})
        for way in (r50.FIRST, r50.SECOND):
            with self.assertRaises(SystemExit):
                self.run_it(way)
        self.assertEqual(self.asked, [("ZL3b", True), ("IT2a", False)])


if __name__ == "__main__":
    unittest.main()
