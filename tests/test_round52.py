"""Self-checks of Round 52, with made-up copies in place of the manuscript.

    python -I -m pytest tests/test_round52.py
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

import round52_run as r52  # noqa: E402
import round52_strips as strips  # noqa: E402
import round52_trial as trial  # noqa: E402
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
    def test_both_copies_must_be_under_the_mark(self):
        got = lambda x: {"alike": {"1500": dict.fromkeys(strips.STRIPS, .5) | {strips.STRIPS[-1]: x}}}  # noqa: E731
        low, high, none = got(0.0), got(.3), {"alike": {}}
        said = [r52.verdict(a, b) for a, b in ((low, low), (low, high), (high, low), (low, none), (none, none))]
        self.assertEqual(said, ["nothing", "cannot tell", "cannot tell", "cannot tell", "cannot tell"])

    def test_the_mark_held_on_new_books(self):
        self.assertTrue(json.loads((ROOT / "results/round52/check.json").read_text(encoding="utf-8"))["holds"])

    def test_habits_go_and_word_order_stays(self):
        empty, order = (strips.score(trial.habit_book(1, k)[0], (1500,))["alike"]["1500"] for k in (0, 1))
        self.assertGreater(empty["as Round 51"], .1)
        self.assertLess(empty[strips.STRIPS[-1]], r52.MARK)
        self.assertGreater(order[strips.STRIPS[-1]], r52.MARK)

    def test_one_apart(self):
        self.assertEqual([strips.one_apart(a, b) for a, b in (("abc", "abc"), ("abc", "abd"), ("abc", "ab"), ("abc", "xbd"), ("abc", "a"))], [True, True, True, False, False])

    def test_reading(self):
        line = lambda kind, *w: Bag(kind=kind, words=list(w))  # noqa: E731
        pages = [Bag(leaf="f1", language="", lines=[line("P0", "ab", "c?", "d"), line("Lf", "x")]), Bag(leaf="f8", language="A", lines=[line("P0", "ab")])]
        self.assertEqual(r52.pages_of(pages), [("A", [["ab", "?", "d"]])])


class Run(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory(dir=ROOT / "results/round52")
        inside = Path(self.folder.name).relative_to(ROOT).as_posix()
        self.ways = {w: (c, f"{inside}/{n}.md", n, f"{inside}/{c}.json") for w, (c, _, n, _) in r52.WAYS.items()}
        self.verdict, self.asked = f"{inside}/verdict.json", []

    def tearDown(self):
        self.folder.cleanup()

    def write_plans(self, status="published", leave_out=None):
        prints = [runlog.fingerprint(ROOT / f) for f in r52.FROZEN if f != leave_out]
        for c, plan, name, _ in self.ways.values():
            (ROOT / plan).write_text("\n".join([f"Status: {status}", f"Plan id: {name}", f"Seed: {r52.SEED}", *prints, r52.book.source(c)["fingerprint"]]), encoding="utf-8")

    def run_it(self, way):
        def read(**asked):
            self.asked.append((asked["copy"], r52.r38b.GONE in asked["pages"]))
            return []
        with mock.patch.object(r52.strips, "score", lambda pages, levels: {"pairs": 3000, "alike": {"1500": dict.fromkeys(strips.STRIPS, 0.0)}}), mock.patch.object(r52.r34, "with_page_facts", lambda pages: pages):
            return r52.run_once(way, read=read, start=StandInRun, ways=self.ways, verdict_file=self.verdict)

    def test_refuses_then_runs_once_each(self):
        for told in (None, dict(status="draft"), dict(leave_out="src/round52_strips.py"), dict(leave_out="results/round52/mark.json")):
            if told:
                self.write_plans(**told)
            with self.assertRaises(SystemExit):
                self.run_it(r52.FIRST)
        self.write_plans()
        with self.assertRaises(SystemExit):
            self.run_it(r52.SECOND)
        self.assertEqual(self.asked, [])
        self.assertIsInstance(self.run_it(r52.FIRST), str)
        self.assertEqual(self.run_it(r52.SECOND)["verdict"], "nothing")
        for way in (r52.FIRST, r52.SECOND):
            with self.assertRaises(SystemExit):
                self.run_it(way)
        self.assertEqual(self.asked, [("ZL3b", True), ("IT2a", False)])


if __name__ == "__main__":
    unittest.main()
