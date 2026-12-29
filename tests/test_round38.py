"""Self-checks of Round 38, with made-up copies in place of the manuscript.

    python -I -m pytest tests/test_round38.py
"""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import round38_core as core  # noqa: E402
import round38_run as r38  # noqa: E402
import runlog  # noqa: E402
from loader import Line, Page  # noqa: E402


def got(answer="message", way="running text", channel="a", flag=True, score=None):
    score = {"message": 3, "cannot tell": 1.5, "no message": 0}[answer] if score is None else score
    return {"answer": answer, "score from": way, "best channel": channel, "outside what I was trained on": flag, "score": score}


class StandInRun:
    def __init__(self, **told):
        self.told = told

    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False

    def result(self, path):
        return ROOT / path


class Verdict(unittest.TestCase):
    def test_the_two_copies_must_agree(self):
        t = core.together
        self.assertEqual(t(got(), got()), "lead")
        self.assertEqual(t(got(), got("cannot tell")), "cannot tell")
        self.assertEqual(t(got(), got("no message")), "cannot tell")
        self.assertEqual(t(got("no message"), got("no message")), "nothing")
        self.assertEqual(t(got("no message"), got("cannot tell")), "cannot tell")
        self.assertEqual(t(got("no message"), got("cannot tell", score=.9)), "nothing")       # the middle is under the limit

    def test_a_channel_counts_only_in_a_familiar_book_and_the_same_channel(self):
        h = "hidden channels"
        self.assertEqual(core.together(got(way=h), got(way=h)), "cannot tell")
        self.assertEqual(core.together(got(way=h, flag=False), got(way=h, flag=False)), "lead")
        self.assertEqual(core.together(got(way=h, flag=False), got(way=h, flag=False, channel="b")), "cannot tell")
        self.assertEqual(core.together(got(), got(way=h)), "lead")              # the running text carries it


class Ready(unittest.TestCase):
    def test_labels_sealed_leaves_and_unreadable_words_are_out(self):
        def page(leaf):
            p = Page(leaf + "r", leaf, "A", "1", "herbal", "", "1", [])
            p.lines = [Line(p.name, "1", "L0", ["x"], [], "herbal", "", "1"), Line(p.name, "2", "P0", ["ab", "c?", "d"], [], "herbal", "", "1", True, True)]
            return p
        shape, book = core.ready([page("f1"), page("f48")])
        self.assertEqual(book, [[["ab", "d"]]])
        self.assertEqual(shape[0]["lines"], [("2", 2, True, True)])


class Round38(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory(dir=ROOT / "results/round38")
        inside = Path(self.folder.name).relative_to(ROOT).as_posix()
        self.ways = {w: (c, f"{inside}/{n}.md", n, f"{inside}/{c}.json") for w, (c, _, n, _) in r38.WAYS.items()}
        self.verdict, self.asked = f"{inside}/verdict.json", []

    def tearDown(self):
        self.folder.cleanup()

    def write_plans(self, status="published", leave_out=None):
        prints = [runlog.fingerprint(ROOT / f) for f in r38.FROZEN if f != leave_out]
        for c, plan, name, _ in self.ways.values():
            (ROOT / plan).write_text("\n".join([f"Status: {status}", f"Plan id: {name}", f"Seed: {r38.SEED}", *prints, r38.book.source(c)["fingerprint"]]), encoding="utf-8")

    def run_it(self, way):
        def read(**asked):
            self.asked.append(asked["copy"])
            return []
        with mock.patch.object(core, "look", lambda pages, name: got("no message")):
            return r38.run_once(way, read=read, start=StandInRun, ways=self.ways, verdict_file=self.verdict)

    def test_refuses_then_runs_once_each(self):
        first, second = r38.WAYS
        for told in (None, dict(status="draft"), dict(leave_out="src/round36_finder.py"), dict(leave_out="results/round38/proof.json")):
            if told:
                self.write_plans(**told)
            with self.assertRaises(SystemExit):
                self.run_it(first)
        self.write_plans()
        with self.assertRaises(SystemExit):
            self.run_it(second)
        self.assertEqual(self.asked, [])
        self.assertIsInstance(self.run_it(first), str)
        self.assertEqual(self.run_it(second)["verdict"], "nothing")
        self.assertEqual(json.loads((ROOT / self.verdict).read_text(encoding="utf-8"))["verdict"], "nothing")
        for way in (first, second):
            with self.assertRaises(SystemExit):
                self.run_it(way)
        self.assertEqual(self.asked, ["ZL3b", "IT2a"])


if __name__ == "__main__":
    unittest.main()
