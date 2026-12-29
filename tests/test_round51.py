"""Self-checks of Round 51, with made-up copies in place of the manuscript.

    python -I -m pytest tests/test_round51.py
"""
import json
import random
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace as Bag
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import round51_run as r51  # noqa: E402
import round51_signs as signs  # noqa: E402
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
    def test_both_copies_must_be_under_their_own_mark(self):
        low, high, none = {"alike": {"400": .5, "1000": 0.0}}, {"alike": {"400": 0.0, "1000": .3}}, {"alike": {}}
        said = [r51.verdict(a, b) for a, b in ((low, low), (low, high), (high, low), (low, none), (none, none))]
        self.assertEqual(said, ["nothing", "cannot tell", "cannot tell", "cannot tell", "cannot tell"])

    def test_the_marks_held_on_books_not_scored_before(self):
        got = json.loads((ROOT / "results/round51/check.json").read_text(encoding="utf-8"))
        self.assertTrue(all(x["holds"] for x in got.values()))

    def test_the_habit_between_signs_alone_gives_nothing(self):
        signs.test()

    def test_reading(self):
        line = lambda kind, *w: Bag(kind=kind, words=list(w))  # noqa: E731
        pages = [Bag(leaf="f1", language="", lines=[line("P0", "ab", "c?", "d"), line("Lf", "x")]), Bag(leaf="f8", language="A", lines=[line("P0", "ab")])]
        self.assertEqual(r51.pages_of(pages), [("A", [["ab", "?", "d"]])])

    def test_every_book_is_scored_at_the_same_numbers_of_pairs(self):
        rng, words = random.Random(1), [a + z for a in "abcdefghij" for z in "klmnopqrst"]
        pages = [("A", [[rng.choice(words) for _ in range(9)] for _ in range(12)]) for _ in range(20)]
        got = r51.trial.score(pages)
        self.assertEqual((got["pairs"], list(got["alike"])), (960, ["400", "700"]))
        self.assertLess(abs(got["alike"]["700"]), .05)


class Run(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory(dir=ROOT / "results/round51")
        inside = Path(self.folder.name).relative_to(ROOT).as_posix()
        self.ways = {w: (c, f"{inside}/{n}.md", n, f"{inside}/{c}.json") for w, (c, _, n, _) in r51.WAYS.items()}
        self.verdict, self.asked = f"{inside}/verdict.json", []

    def tearDown(self):
        self.folder.cleanup()

    def write_plans(self, status="published", leave_out=None):
        prints = [runlog.fingerprint(ROOT / f) for f in r51.FROZEN if f != leave_out]
        for c, plan, name, _ in self.ways.values():
            (ROOT / plan).write_text("\n".join([f"Status: {status}", f"Plan id: {name}", f"Seed: {r51.SEED}", *prints, r51.book.source(c)["fingerprint"]]), encoding="utf-8")

    def run_it(self, way):
        def read(**asked):
            self.asked.append((asked["copy"], r51.r38b.GONE in asked["pages"]))
            return []
        with mock.patch.object(r51.trial, "score", lambda pages: {"pairs": 1100, "alike": {"1000": 0.0}}), mock.patch.object(r51.r34, "with_page_facts", lambda pages: pages):
            return r51.run_once(way, read=read, start=StandInRun, ways=self.ways, verdict_file=self.verdict)

    def test_refuses_then_runs_once_each(self):
        for told in (None, dict(status="draft"), dict(leave_out="src/round51_trial.py"), dict(leave_out="results/round51/marks.json")):
            if told:
                self.write_plans(**told)
            with self.assertRaises(SystemExit):
                self.run_it(r51.FIRST)
        self.write_plans()
        with self.assertRaises(SystemExit):
            self.run_it(r51.SECOND)
        self.assertEqual(self.asked, [])
        self.assertIsInstance(self.run_it(r51.FIRST), str)
        self.assertEqual(self.run_it(r51.SECOND)["verdict"], "nothing")
        for way in (r51.FIRST, r51.SECOND):
            with self.assertRaises(SystemExit):
                self.run_it(way)
        self.assertEqual(self.asked, [("ZL3b", True), ("IT2a", False)])


if __name__ == "__main__":
    unittest.main()
