"""Self-checks of the one run of Round 30, with made-up books in place of the manuscript.

    python -I -m pytest tests/test_round30.py

No page of the manuscript is read: the door and the run recorder are replaced by stand-ins.
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import round30_core as core  # noqa: E402
import round30_run as r30  # noqa: E402
import runlog  # noqa: E402


class StandInRun:
    """Takes the place of runlog.start: keeps what it was told, writes no record."""

    def __init__(self, **told):
        self.told, self.files = told, []

    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False

    def result(self, path):
        self.files.append(path)
        return ROOT / path


class Round30(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory(dir=ROOT / "results/round30")
        inside = Path(self.folder.name).relative_to(ROOT).as_posix()
        self.plan, self.result = f"{inside}/plan.md", f"{inside}/result.json"
        self.asked = []

    def tearDown(self):
        self.folder.cleanup()

    def write_plan(self, status="published", leave_out=None):
        prints = [runlog.fingerprint(ROOT / f) for f in r30.FROZEN if f != leave_out] + [r30.book.source("ZL3b")["fingerprint"]]
        (ROOT / self.plan).write_text(f"# Try\n\nStatus: {status}\nPlan id: ROUND30\n\n{core.NOTHING} or less, {core.LEAD} or more, "
                                      f"{core.HARDER} or more\n" + "\n".join(prints), encoding="utf-8")

    def door(self, maker, drop=0):
        """A stand-in for book.read that hands over a made-up book, cut to the open pages."""
        names = {p["page"] for p in r30.rb.shape()}
        pages = [p for p in r30.rb.fr.load_book(maker, 1) if p.name in names]

        def read(**asked):
            self.asked.append(asked)
            return pages[drop:]
        return read

    def run_it(self, maker, drop=0):
        return r30.run_once(read=self.door(maker, drop), start=StandInRun, plan=self.plan, result=self.result)

    def test_refuses_without_a_published_plan(self):
        with self.assertRaises(SystemExit):
            self.run_it("latin")
        self.write_plan(status="draft")
        with self.assertRaises(SystemExit):
            self.run_it("latin")
        self.write_plan(leave_out="src/round30_core.py")
        with self.assertRaises(SystemExit):
            self.run_it("latin")
        self.assertEqual(self.asked, [])               # nothing was read

    def test_known_books_get_the_right_verdict_and_only_one_run(self):
        self.write_plan()
        got = self.run_it("latin")
        self.assertEqual(got["verdict"], "lead")
        self.assertEqual(self.asked, [dict(purpose="test", why=self.plan, **r30.READS)])
        with self.assertRaises(SystemExit):            # a second run
            self.run_it("latin")
        self.assertEqual(len(self.asked), 1)

    def test_the_result_file_holds_no_word_of_the_book(self):
        self.write_plan()
        self.run_it("latin")
        kept = json.loads((ROOT / self.result).read_text(encoding="utf-8"))
        text = {k: v for k, v in kept.items() if isinstance(v, str)}
        self.assertEqual(set(text), {"plan", "plan fingerprint", "verdict"})
        self.assertIn(text["verdict"], ("lead", "nothing", "cannot tell"))

    def test_stops_when_the_pages_are_not_the_proof_pages(self):
        self.write_plan()
        with self.assertRaises(SystemExit):
            self.run_it("latin", drop=1)
        self.assertFalse((ROOT / self.result).exists())

    def test_the_door_is_the_only_way_in(self):
        text = (ROOT / "src/round30_run.py").read_text(encoding="utf-8")
        self.assertNotIn("loader import", text)
        self.assertIn("real=True", text)

    def test_verdicts(self):
        for first, harder, said in ((5.3, 50, "nothing"), (-9, 0, "nothing"), (5.31, 50, "cannot tell"), (12.39, 50, "cannot tell"),
                                    (12.4, core.HARDER, "lead"), (99, core.HARDER - 0.1, "cannot tell")):
            self.assertEqual(core.verdict(first, harder), said)


if __name__ == "__main__":
    unittest.main()
