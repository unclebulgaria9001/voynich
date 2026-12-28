"""Self-checks of Round 34, with made-up books in place of the manuscript.

    python -I -m pytest tests/test_round34.py

No page of the manuscript is read: the door and the run recorder are replaced by stand-ins.
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import round34_books as rb  # noqa: E402
import round34_core as core  # noqa: E402
import round34_run as r34  # noqa: E402
import runlog  # noqa: E402

SMALL = dict(shuffles=1000, pours=300)


class StandInRun:
    """Takes the place of runlog.start: keeps what it was told, writes no record."""

    def __init__(self, **told):
        self.told = told

    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False

    def result(self, path):
        return ROOT / path


class Round34(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory(dir=ROOT / "results/round34")
        inside = Path(self.folder.name).relative_to(ROOT).as_posix()
        self.plan, self.result, self.asked = f"{inside}/plan.md", f"{inside}/result.json", []

    def tearDown(self):
        self.folder.cleanup()

    def write_plan(self, status="published", leave_out=None, marks=True):
        prints = [runlog.fingerprint(ROOT / f) for f in r34.FROZEN if f != leave_out] + [r34.book.source("IT2a")["fingerprint"]]
        (ROOT / self.plan).write_text("\n".join([f"Status: {status}", "Plan id: ROUND34", *(r34.mark_lines() if marks else []), *prints]),
                                      encoding="utf-8")

    def run_it(self, pages=()):
        def read(**asked):
            self.asked.append(asked)
            return list(pages)
        return r34.run_once(read=read, start=StandInRun, plan=self.plan, result=self.result, **SMALL)

    def test_refuses_and_reads_nothing(self):
        for told in (None, dict(status="draft"), dict(leave_out="src/round34_core.py"), dict(leave_out="results/round34/proof.json"),
                     dict(marks=False)):
            if told:
                self.write_plan(**told)
            with self.assertRaises(SystemExit):
                self.run_it()
        self.assertEqual(self.asked, [])

    def test_a_planted_book_runs_once_and_stores_no_word(self):
        book = rb.plant(rb.bare(101), 101)
        self.write_plan()
        got = self.run_it(rb.typed(book, (0.01,) * 3, "test"))
        self.assertGreaterEqual(list(got["verdicts"].values()).count("lead"), 8)
        self.assertEqual(self.asked, [dict(purpose="test", why=self.plan, **r34.READS)])
        with self.assertRaises(SystemExit):
            self.run_it()
        self.assertEqual(len(self.asked), 1)
        text = set()

        def walk(x):
            if isinstance(x, dict):
                text.update(x)
                for v in x.values():
                    walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)
            elif isinstance(x, str):
                text.add(x)
        walk(json.loads((ROOT / self.result).read_text(encoding="utf-8")))
        self.assertFalse(text & {w for ws in book.values() for w in ws if len(w) > 1})

    def test_a_bare_book_has_none_of_the_habits(self):
        got = r34.answer(rb.typed(rb.bare(102), (0, 0, 0), "test"), **SMALL)["verdicts"]
        self.assertLessEqual(list(got.values()).count("lead"), 1)

    def test_stops_when_a_leaf_is_missing(self):
        self.write_plan()
        with self.assertRaises(SystemExit):
            self.run_it(p for p in rb.typed(rb.bare(102), (0, 0, 0), "test") if p.leaf != "f69")
        self.assertFalse((ROOT / self.result).exists())

    def test_the_sealed_leaves_are_dropped(self):
        pages = rb.typed(rb.bare(102), (0, 0, 0), "test")
        sealed = rb.fr.Page("f8r", "f8", "B", "1", "herbal", "A", "1", [])
        self.assertEqual([p.name for p in core.with_page_facts([sealed] + pages[:2])], [p.name for p in pages[:2]])

    def test_the_rule(self):
        sizes = {h: 1.0 for h in core.HABITS}

        def said(size, p, floor=True):
            got = {h: {"size": 1.0, "p": 0.0001, "floor met": True} for h in core.HABITS}
            got["T7"] = {"size": size, "p": p, "floor met": floor}
            return core.judge(got, sizes)["T7"]["verdict"]
        self.assertEqual([said(1, 0.001), said(0.5, 0.04), said(0.49, 0.001), said(0.49, 0.06), said(-1, 0.9), said(0.8, 0.06), said(1, 0.001, False)],
                         ["lead", "lead", "cannot tell", "nothing", "nothing", "cannot tell", "cannot tell"])

    def test_first_copy_sizes_are_the_published_ones(self):
        s = core.first_copy_sizes()
        self.assertEqual((round(s["P3"], 4), s["P4"], s["LINK"]), (0.4472, 21.14, 0.2467))

    def test_typing_without_mistakes_changes_nothing(self):
        book = rb.bare(103)
        typed = {(p.name, l.number): l.words for p in rb.typed(book, (0, 0, 0), 1) for l in p.lines}
        self.assertEqual(typed, book)

    def test_the_door_is_the_only_way_in(self):
        for name in ("round34_run", "round34_places"):
            self.assertNotIn("loader import", (ROOT / f"src/{name}.py").read_text(encoding="utf-8"))
        self.assertIn("real=True", (ROOT / "src/round34_run.py").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
