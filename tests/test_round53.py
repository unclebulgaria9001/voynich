"""Self-checks of Round 53, with made-up copies in place of the manuscript.

    python -I -m pytest tests/test_round53.py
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

import round53_run as r53  # noqa: E402
import round53_joined as joined  # noqa: E402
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
    def test_both_copies_must_say_the_same(self):
        got = lambda w, d=.06, a=.07: {"all": a, "without": w, "deal": d}  # noqa: E731
        split, order, between, out_of_band = got(.01), got(.06), got(.04), got(.01, a=.3)
        said = [r53.verdict(a, b) for a, b in ((split, split), (order, order), (split, order), (split, between), (out_of_band, out_of_band), (got(.01, .01),) * 2, ({"pairs": 9},) * 2)]
        self.assertEqual(said, ["lead", "nothing", "cannot tell", "cannot tell", "cannot tell", "cannot tell", "cannot tell"])

    def test_the_kinds_were_never_swapped(self):
        c = json.loads((ROOT / "results/round53/check.json").read_text(encoding="utf-8"))
        self.assertEqual((c["fresh books, split"]["nothing"], c["fresh books, order"]["lead"]), (0, 0))

    def test_reading(self):
        line = lambda kind, *w: Bag(kind=kind, words=list(w))  # noqa: E731
        pages = [Bag(leaf="f1", language="", lines=[line("P0", "ab", "c?", "d"), line("Lf", "x")]), Bag(leaf="f8", language="A", lines=[line("P0", "ab")])]
        self.assertEqual(r53.pages_of(pages), [("A", [["ab", "?", "d"]])])


class Run(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory(dir=ROOT / "results/round53")
        inside = Path(self.folder.name).relative_to(ROOT).as_posix()
        self.ways = {w: (c, f"{inside}/{n}.md", n, f"{inside}/{c}.json") for w, (c, _, n, _) in r53.WAYS.items()}
        self.verdict, self.asked = f"{inside}/verdict.json", []

    def tearDown(self):
        self.folder.cleanup()

    def write_plans(self, status="published", leave_out=None):
        prints = [runlog.fingerprint(ROOT / f) for f in r53.FROZEN if f != leave_out]
        for c, plan, name, _ in self.ways.values():
            (ROOT / plan).write_text("\n".join([f"Status: {status}", f"Plan id: {name}", f"Seed: {r53.SEED}", *prints, r53.book.source(c)["fingerprint"]]), encoding="utf-8")

    def run_it(self, way):
        def read(**asked):
            self.asked.append((asked["copy"], r53.r38b.GONE in asked["pages"]))
            return []
        with mock.patch.object(r53.joined, "score", lambda pages: {"pairs": 3000, "all": .07, "without": .06, "deal": .06}), mock.patch.object(r53.r34, "with_page_facts", lambda pages: pages):
            return r53.run_once(way, read=read, start=StandInRun, ways=self.ways, verdict_file=self.verdict)

    def test_refuses_then_runs_once_each(self):
        for told in (None, dict(status="draft"), dict(leave_out="src/round53_joined.py"), dict(leave_out="results/round53/check.json")):
            if told:
                self.write_plans(**told)
            with self.assertRaises(SystemExit):
                self.run_it(r53.FIRST)
        self.write_plans()
        with self.assertRaises(SystemExit):
            self.run_it(r53.SECOND)
        self.assertEqual(self.asked, [])
        self.assertIsInstance(self.run_it(r53.FIRST), str)
        self.assertEqual(self.run_it(r53.SECOND)["verdict"], "nothing")
        for way in (r53.FIRST, r53.SECOND):
            with self.assertRaises(SystemExit):
                self.run_it(way)
        self.assertEqual(self.asked, [("ZL3b", True), ("IT2a", False)])


if __name__ == "__main__":
    unittest.main()
