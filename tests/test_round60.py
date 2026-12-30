"""Self-checks of Round 60, with made-up copies in place of the manuscript.

    python -I -m pytest tests/test_round60.py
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

import round60_run as r60  # noqa: E402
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
        copy = lambda x: {k: {"once": x if x is None else m * x} for k, m in r60.MARKS.items()}  # noqa: E731
        said = [set(r60.verdict(copy(a), copy(b)).values()) for a, b in ((.5, .9), (1.1, 2), (.9, 1.1), (1.1, .9), (None, 2), (1, 1))]
        self.assertEqual(said, [{"nothing"}, {"lead"}, {"cannot tell"}, {"cannot tell"}, {"cannot tell"}, {"nothing"}])

    def test_false_alarms_on_fresh_books(self):
        """One in 500, and that one is told in the plan. Columns and turns are real order: they do set it off, and the plan says so."""
        t = json.loads((ROOT / "results/round60/place_rule.json").read_text(encoding="utf-8"))
        none = [x for x in t["fresh books"] if not x["share of the pages"]]
        real_order = [x for x in none if x["kind"] in r60.trial.PATTERNS or "columns" in x["kind"]]
        self.assertEqual((sum(x["books"] for x in none if x not in real_order), sum(x["over"] for x in none if x not in real_order), t["marks"]), (500, 1, r60.MARKS))
        self.assertGreater(sum(x["over"] for x in real_order), 100)

    def test_the_door_is_put_back(self):
        self.assertIsNotNone(sys.modules["book"])
        self.assertIsNotNone(sys.modules["loader"])

    def test_reading(self):
        line = lambda kind, *w: Bag(kind=kind, words=list(w))  # noqa: E731
        a, b = r60.ORDER[:2]
        got = r60.pages_of([Bag(name=b, leaf="x", lines=[line("P0", "ab", "c?", "d"), line("Lf", "x")]), Bag(name="f8r", leaf="f8", lines=[line("P0", "ab")])])
        self.assertEqual((len(got), got[0][1], got[1][1], sum(len(x[1]) for x in got)), (len(r60.ORDER), [], [["ab", "?", "d"]], 1))
        self.assertFalse([p for p in r60.two.PAGES if p["leaf"] in r60.r38.core.SEALED and p["name"] in r60.ORDER])

    def test_an_empty_page_keeps_the_halves(self):
        pages = r60.two.finished(r60.trial.copy(1), "test")
        self.assertEqual(r60.two.figures(pages, place=True).keys(), r60.two.figures(pages[:5] + [(pages[5][0], [])] + pages[6:], place=True).keys())


class Run(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory(dir=ROOT / "results/round60")
        inside = Path(self.folder.name).relative_to(ROOT).as_posix()
        self.ways = {w: (c, f"{inside}/{n}.md", n, f"{inside}/{c}.json") for w, (c, _, n, _) in r60.WAYS.items()}
        self.verdict, self.asked = f"{inside}/verdict.json", []

    def tearDown(self):
        self.folder.cleanup()

    def write_plans(self, status="published", leave_out=None):
        prints = [runlog.fingerprint(ROOT / f) for f in r60.FROZEN if f != leave_out]
        for c, plan, name, _ in self.ways.values():
            (ROOT / plan).write_text("\n".join([f"Status: {status}", f"Plan id: {name}", f"Seed: {r60.SEED}", *prints, r60.book.source(c)["fingerprint"]]), encoding="utf-8")

    def run_it(self, way):
        def read(**asked):
            self.asked.append((asked["copy"], r60.r38b.GONE in asked["pages"]))
            return []
        with mock.patch.object(r60.two, "figures", lambda pages, place: {k: {"pairs": 3000, "one": 1.0, "order": 0.0, "turn": 0.0, "once": 0.0} for k in r60.two.STREAMS}), mock.patch.object(r60.r34, "with_page_facts", lambda pages: pages):
            return r60.run_once(way, read=read, start=StandInRun, ways=self.ways, verdict_file=self.verdict)

    def test_refuses_then_runs_once_each(self):
        for told in (None, dict(status="draft"), dict(leave_out="src/round60_two_apart.py"), dict(leave_out="results/round60/place_rule.json")):
            if told:
                self.write_plans(**told)
            with self.assertRaises(SystemExit):
                self.run_it(r60.FIRST)
        self.write_plans()
        with self.assertRaises(SystemExit):
            self.run_it(r60.SECOND)
        self.assertEqual(self.asked, [])
        self.assertIsInstance(self.run_it(r60.FIRST), str)
        self.assertEqual(set(self.run_it(r60.SECOND)["verdicts"].values()), {"nothing"})
        for way in (r60.FIRST, r60.SECOND):
            with self.assertRaises(SystemExit):
                self.run_it(way)
        self.assertEqual(self.asked, [("ZL3b", True), ("IT2a", False)])


if __name__ == "__main__":
    unittest.main()
