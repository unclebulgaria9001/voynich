"""Self-checks of Round 59, with made-up copies in place of the manuscript.

    python -I -m pytest tests/test_round59.py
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

import round59_run as r59  # noqa: E402
import round59_letters as letters  # noqa: E402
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


MARKS = {"mark": .788, "mark, at place": .7, "mark, at place, Latin": .75}


class Rule(unittest.TestCase):
    def test_cutting(self):
        cut = lambda w: [letters.cut(w, way) for way in letters.CUTS]  # noqa: E731
        self.assertEqual(cut("qcthiinee"), [list("qcthiinee"), ["q", "cth", "i", "i", "n", "e", "e"], ["q", "cth", "iin", "ee"], ["q", "cth", "iin", "ee"], ["q", "t", "ch", "iin", "ee"]])
        self.assertEqual(letters.cut("ichain", "benches and runs whole"), ["i", "ch", "a", "in"])
        self.assertTrue(all("".join(letters.cut("shabcolikey", w)) == "shabcolikey" for w in letters.CUTS))

    def test_figures(self):
        two = letters.figures([[list("ab"), list("ab")]] * 50, "kept")
        self.assertEqual((two["first"], two["second"]), (1.0, 0.0))
        joined = letters.figures([[list("ab"), list("ab")]] * 50, "ignored")
        self.assertEqual((joined["second"], joined["length"]), (0.0, 4.0))

    def test_the_weaker_copy_counts(self):
        copy = lambda x, y: {w: {"ignored": {"left": x}, "kept": {"at place": y}} for w in letters.CUTS}  # noqa: E731
        low, shape, high = copy(.6, .5), copy(.6, .9), copy(.8, .5)
        said = [set(r59.verdict(a, b, MARKS).values()) for a, b in ((low, low), (low, shape), (shape, low), (low, high), (high, high))]
        self.assertEqual(said, [{letters.SAID[i]} for i in (2, 1, 1, 0, 0)])

    def test_own_shapes_do_not_lower_the_figure_at_place(self):
        words = [list(w) for w in "the quick brown fox jumps over the lazy dog while seven other dogs sleep on".split()] * 9
        shaped = [[c + "s" * (i == 0) + "e" * (i == len(w) - 1) for i, c in enumerate(w)] for w in words]
        self.assertAlmostEqual(letters.at_place(words), letters.at_place(shaped), places=1)

    def test_no_old_book_was_called_wrongly(self):
        c = json.loads((ROOT / "results/round59/marks.json").read_text(encoding="utf-8"))
        self.assertEqual((c["of them under a mark made without that book"], len(c["at place, books wrong under a mark made without them"])), (0, 1))
        self.assertEqual(c["at place, Latin copies under a mark made without that book"], 1)

    def test_reading(self):
        line = lambda kind, *w: Bag(kind=kind, words=list(w))  # noqa: E731
        pages = [Bag(leaf="f1", lines=[line("P0", "ab", "c?", "d"), line("Lf", "x")]), Bag(leaf="f8", lines=[line("P0", "ab")])]
        self.assertEqual(r59.lines_of(pages), [["ab"], ["d"]])


class Run(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory(dir=ROOT / "results/round59")
        inside = Path(self.folder.name).relative_to(ROOT).as_posix()
        self.ways = {w: (c, f"{inside}/{n}.md", n, f"{inside}/{c}.json") for w, (c, _, n, _) in r59.WAYS.items()}
        self.verdict, self.asked = f"{inside}/verdict.json", []

    def tearDown(self):
        self.folder.cleanup()

    def write_plans(self, status="published", leave_out=None):
        prints = [runlog.fingerprint(ROOT / f) for f in r59.FROZEN if f != leave_out]
        for c, plan, name, _ in self.ways.values():
            (ROOT / plan).write_text("\n".join([f"Status: {status}", f"Plan id: {name}", f"Seed: {r59.SEED}", *prints, r59.book.source(c)["fingerprint"]]), encoding="utf-8")

    def run_it(self, way):
        def read(**asked):
            self.asked.append((asked["copy"], r59.r38b.GONE in asked["pages"]))
            return []
        with mock.patch.object(r59, "measure", lambda lines: {w: {s: {"left": .9, "at place": .9} for s in letters.SPACES} for w in letters.CUTS}):
            return r59.run_once(way, read=read, start=StandInRun, ways=self.ways, verdict_file=self.verdict)

    def test_refuses_then_runs_once_each(self):
        for told in (None, dict(status="draft"), dict(leave_out="src/round59_letters.py"), dict(leave_out="results/round59/marks.json")):
            if told:
                self.write_plans(**told)
            with self.assertRaises(SystemExit):
                self.run_it(r59.FIRST)
        self.write_plans()
        with self.assertRaises(SystemExit):
            self.run_it(r59.SECOND)
        self.assertEqual(self.asked, [])
        self.assertIsInstance(self.run_it(r59.FIRST), str)
        self.assertEqual(set(self.run_it(r59.SECOND)["verdicts"].values()), {"cannot tell"})
        for way in (r59.FIRST, r59.SECOND):
            with self.assertRaises(SystemExit):
                self.run_it(way)
        self.assertEqual(self.asked, [("ZL3b", True), ("IT2a", False)])


if __name__ == "__main__":
    unittest.main()
