"""Self-checks of Round 43, with made-up books in place of the manuscript. No page of the manuscript is read.

    python -I -m pytest tests/test_round43.py
"""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import round43_core as core  # noqa: E402
import round43_proof as proof  # noqa: E402
import round43_run as r43  # noqa: E402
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


class Measures(unittest.TestCase):
    def test_in_order(self):
        self.assertEqual(core.in_order("abc", "xaybzc"), 1)
        self.assertAlmostEqual(core.in_order("abc", "cba"), 1 / 3)

    def test_front_and_back_need_two_plants(self):
        self.assertEqual(core.front_back("abyz", ["abq", "ryz"]), 1)
        self.assertEqual(core.front_back("abyz", ["abqyz"]), .5)      # one plant word can give the front or the back, not both
        self.assertEqual(core.front_back("abyz", ["aq", "rz"]), 0)

    def test_rows_have_a_jar_and_a_plant_and_no_sealed_leaf(self):
        pages = proof.r37.Maker(3, "none").pages()
        rs = core.rows(pages)
        self.assertEqual(len(rs), 29)
        self.assertTrue(all(j and p for _, j, p in rs))
        for p in pages:
            p.leaf = "f48"
        self.assertEqual(core.rows(pages), [])

    def test_the_jar_words_only_move_inside_their_page(self):
        """A piece that all rows of one page share cannot give a lead."""
        pages = proof.r37.Maker(3, "none").pages()
        for k, p in enumerate(q for q in pages if q.section == "pharmaceutical"):
            for l in p.lines:
                if l.kind[0] == "L":
                    l.words = ["xyzv"[k % 4] * 2 + w for w in l.words]
        self.assertGreater(core.measure(pages, 2000)["SHARE"]["p"], .01)


class Lists(unittest.TestCase):
    def seen(self, test, plant, *how):
        ps = []
        for seed in (2, 3, 4):
            m = proof.r37.Maker(seed, "skribe")
            plant(m, *how)
            ps.append(core.measure(m.pages(), 2000)[test]["p"])
        return sorted(ps)[1]

    def test_a_planted_recipe_joining_word_and_number_are_seen(self):
        self.assertLess(self.seen("RECIPE", proof.tell, "plain", .5), .01)
        self.assertLess(self.seen("JOIN", proof.listed, "joining word", 1.), .01)
        self.assertLess(self.seen("AMOUNT", proof.listed, "number words", 1.), .01)


class Round43(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory(dir=ROOT / "results/round43")
        inside = Path(self.folder.name).relative_to(ROOT).as_posix()
        self.plan, self.result, self.asked = f"{inside}/plan.md", f"{inside}/a.json", []

    def tearDown(self):
        self.folder.cleanup()

    def write_plan(self, status="published", leave_out=None, marks=True, seed=core.SEED):
        prints = [runlog.fingerprint(ROOT / f) for f in r43.FROZEN if f != leave_out] + [r43.book.source("ZL3b")["fingerprint"]]
        (ROOT / self.plan).write_text("\n".join([f"Status: {status}", "Plan id: ROUND43", f"Seed: {seed}", *(r43.mark_lines() if marks else []),
                                                 *prints]), encoding="utf-8")

    def run_it(self, pages=()):
        def read(**asked):
            self.asked.append(asked)
            return list(pages)
        return r43.run_once(read=read, start=StandInRun, plan=self.plan, result=self.result, shuffles=2000)

    def test_refuses_and_reads_nothing(self):
        for told in (None, dict(status="draft"), dict(leave_out="src/round43_core.py"), dict(leave_out=r43.PROOF), dict(marks=False), dict(seed=1)):
            if told:
                self.write_plan(**told)
            with self.assertRaises(SystemExit):
                self.run_it()
        self.assertEqual(self.asked, [])

    def test_a_planted_book_runs_once_and_stores_no_word(self):
        m = proof.r37.Maker(7, "skribe")
        proof.plant(m, "front and back", 1.)
        self.write_plan()
        got = self.run_it(m.pages())
        self.assertEqual(got["verdicts"]["BUILD"], "lead")
        with self.assertRaises(SystemExit):
            self.run_it(m.pages())
        self.assertEqual(len(self.asked), 1)
        stored = (ROOT / self.result).read_text(encoding="utf-8")
        self.assertFalse([w for ws in m.words.values() for w in ws if len(w) > 4 and f'"{w}"' in stored])


if __name__ == "__main__":
    unittest.main()
