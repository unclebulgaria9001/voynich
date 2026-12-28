"""Self-checks of Round 37, with made-up books in place of the manuscript.

    python -I -m pytest tests/test_round37.py

No page of the manuscript is read: the door and the run recorder are replaced by stand-ins.
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import numpy as np  # noqa: E402
import round37_core as core  # noqa: E402
import round37_proof as proof  # noqa: E402
import round37_run as r37  # noqa: E402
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


class Forms(unittest.TestCase):
    def test_each_form_is_found_and_nothing_else(self):
        text = core.Text([["ab", "xyz"], ["abcdefg", "qq", "wr"], ["mnopk"], ["ae", "cde"]])
        for word, form in (("xyz", 0), ("mnopq", 1), ("abzzzz", 2), ("xyzkkk", 3), ("wtttr", 4), ("bcd", 5), ("qqwr", 6), ("vvcde", 7),
                           ("xyzvv", 8)):
            self.assertTrue(text.forms(word)[form], (word, core.FORMS[form]))
        self.assertFalse(any(text.forms("hhjjhhjj")))

    def test_no_split_over_a_line_end(self):
        self.assertFalse(core.Text([["abc"], ["def"]]).forms("abcdef")[6])

    def test_a_rare_find_counts_more_and_own_text_is_out_of_its_rate(self):
        hits = np.zeros((2, 10, 9), bool)
        hits[0, 0, 0], hits[1, :, 0] = True, True
        s = core.score(hits)
        self.assertAlmostEqual(s[0, 0], np.log(10))
        self.assertEqual(s[1].max(), 0)

    def test_signs(self):
        self.assertEqual([len(core.signs(w)) for w in ("ch", "ckho", "shol")], [1, 2, 3])


class Judging(unittest.TestCase):
    marks = {t: dict(cases=10, size=.1, nothing=t != "ALIKE") for t in core.TESTS}

    def judged(self, **one):
        got = {t: dict(p=.5, size=0., cases=20) for t in core.TESTS}
        got["GATHER"].update(one)
        return {t: v["verdict"] for t, v in core.judge(got, self.marks).items()}

    def test_verdicts(self):
        self.assertEqual(self.judged(p=.001, size=.2)["GATHER"], "lead")
        self.assertEqual(self.judged(p=.02, size=.2)["GATHER"], "cannot tell")       # fails the correction for five tests
        self.assertEqual(self.judged(p=.001, size=.05)["GATHER"], "cannot tell")     # too small
        self.assertEqual(self.judged(p=.001, size=.2, cases=9)["GATHER"], "cannot tell")
        self.assertEqual(self.judged()["GATHER"], "nothing")
        self.assertEqual(self.judged()["ALIKE"], "cannot tell")                      # not allowed to say nothing

    def test_holm(self):
        got = core.holm({"a": .01, "b": .04, "c": .5})
        self.assertEqual([round(got[k], 3) for k in "abc"], [.03, .08, .5])


class Round37(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory(dir=ROOT / "results/round37")
        inside = Path(self.folder.name).relative_to(ROOT).as_posix()
        self.plan, self.results, self.asked = f"{inside}/plan.md", (f"{inside}/a.json", f"{inside}/b.json"), []

    def tearDown(self):
        self.folder.cleanup()

    def write_plan(self, status="published", leave_out=None, marks=True, seed=core.SEED):
        prints = [runlog.fingerprint(ROOT / f) for f in r37.FROZEN if f != leave_out] + [r37.book.source("ZL3b")["fingerprint"]]
        (ROOT / self.plan).write_text("\n".join([f"Status: {status}", "Plan id: ROUND37", f"Seed: {seed}", *(r37.mark_lines() if marks else []),
                                                 *prints]), encoding="utf-8")

    def run_it(self, pages=()):
        def read(**asked):
            self.asked.append(asked)
            return list(pages)
        return r37.run_once(read=read, start=StandInRun, plan=self.plan, results=self.results, shuffles=1000)

    def test_refuses_and_reads_nothing(self):
        for told in (None, dict(status="draft"), dict(leave_out="src/round37_core.py"), dict(leave_out="results/round37/proof.json"),
                     dict(marks=False), dict(seed=1)):
            if told:
                self.write_plan(**told)
            with self.assertRaises(SystemExit):
                self.run_it()
        self.assertEqual(self.asked, [])

    def test_a_planted_book_runs_once_and_stores_no_word(self):
        m = proof.Maker(7, "skribe")
        m.hide("split", .8)
        self.write_plan()
        got = self.run_it(m.pages())
        self.assertEqual(got["verdicts"]["BESIDE"], "lead")
        self.assertEqual({k: v for k, v in self.asked[0].items() if k in r37.READS}, r37.READS)
        with self.assertRaises(SystemExit):
            self.run_it(m.pages())
        self.assertEqual(len(self.asked), 1)
        stored = "".join((ROOT / f).read_text(encoding="utf-8") for f in self.results)
        words = {w for ws in m.words.values() for w in ws if len(w) > 4}
        self.assertFalse([w for w in words if f'"{w}"' in stored])
        links = json.loads((ROOT / self.results[1]).read_text(encoding="utf-8"))["links"]["BESIDE"]
        self.assertRegex(links[0]["label"], r"^f\w+\.\w+\.w\d+$")

    def test_no_sealed_leaf_is_asked_for_or_measured(self):
        self.assertFalse([p for p in r37.PAGES if p[:-1] in core.SEALED])
        pages = proof.Maker(3, "none").pages()
        pages[0].leaf = "f48"
        self.assertEqual(len(core.Book(pages).pages), len(pages) - 1)

    def test_words_close_to_the_label_are_left_out(self):
        for i, labels, text in core.rows(core.Book(proof.Maker(4, "none").pages())):
            self.assertTrue(labels and text)
        lay = {p["name"]: p for p in proof.fr.layout()}
        book = core.Book(proof.Maker(4, "none").pages())
        whole = sum(l["count"] for p in lay.values() if p["section"] == "pharmaceutical" for l in p["lines"] if l["kind"][0] == "P")
        self.assertLess(sum(len(ws) for r in core.rows(book) for ws in r[2]), whole)


if __name__ == "__main__":
    unittest.main()
