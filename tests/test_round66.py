"""Self-checks of Round 66 on made-up pages. Reads nothing of the manuscript.

    python -X utf8 -I -m pytest tests/test_round66.py
"""
import random
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import round66_keypages as r66  # noqa: E402

LINES = [["daiin", "ol", "chedy"], ["ol", "shey", "qokal"], ["chor", "daiin", "dy"], ["ykal", "or", "sho"]] * 7


class Sequences(unittest.TestCase):
    def test_sizes_agree_with_the_notes(self):
        self.assertEqual({k: len(v) for k, v in r66.SEQ.items()}, {"57v": 17, "49v": 26, "66r": 33, "76r": 9, "69r": 6})
        for name, last in r66.LINES.items():
            self.assertEqual(len(r66.LINE_OF[name]), len(r66.SEQ[name]))
            self.assertEqual(max(r66.LINE_OF[name]), last)
        self.assertNotIn(11, r66.LINE_OF["66r"])                             # a word stands there, not a single sign

    def test_the_counted_tests_are_as_many_as_we_say(self):
        self.assertEqual(len(r66.every_test()), sum(r66.COUNTED.values()))


class Score(unittest.TestCase):
    def test_fast_count_gives_the_plain_number(self):
        fast, plain, found, best = r66.check()
        self.assertAlmostEqual(fast, plain, places=6)
        self.assertLessEqual(found, best + 1e-9)                             # the search never goes outside the allowed tables

    def test_early_stop(self):
        self.assertLessEqual(r66.early(1.0, lambda k: r66.np.zeros(k))[0], r66.P_MARK)
        p, deals = r66.early(0.0, lambda k: r66.np.zeros(k))
        self.assertEqual((p, deals), (1.0, 200))


class Lines(unittest.TestCase):
    def test_a_planted_rule_is_found_and_a_meaningless_column_is_not(self):
        rng = random.Random(5)
        rows = [[rng.choice(LINES)[i] for i in rng.sample(range(3), 3)] + rng.choice(LINES) for _ in range(26)]
        first = r66.rules(rows)[0]["first sign"]
        self.assertLessEqual(r66.test_taken(rows, first, random.Random(1))["p"], r66.P_MARK)
        self.assertGreater(r66.test_taken(rows, [rng.choice("abcdef") for _ in rows], random.Random(1))["p"], r66.P_MARK)

    def test_one_order_shared_by_every_sequence(self):
        lists = {k: sorted(set(v)) for k, v in r66.SEQ.items()}
        self.assertLessEqual(r66.test_shared(lists, random.Random(1))["p"], r66.P_MARK)


class RealRun(unittest.TestCase):
    def test_refused_without_a_published_plan(self):
        with tempfile.TemporaryDirectory(dir=ROOT / "work") as folder:
            missing = f"{Path(folder).relative_to(ROOT).as_posix()}/none.md"
            self.assertEqual(len(r66.problems(missing)), 1)
            draft = Path(folder) / "draft.md"
            draft.write_text("Status: draft\n", encoding="utf-8")
            self.assertGreaterEqual(len(r66.problems(draft.relative_to(ROOT).as_posix())), 6)
        with mock.patch.object(r66, "problems", lambda: ["no plan"]), self.assertRaises(SystemExit):
            r66.real()

    def test_words_for_the_outcome(self):
        good = {"p": .0004, "aside": .1}
        self.assertEqual(r66.verdict(("order", "a", "b"), good, set()), "lead")
        self.assertEqual(r66.verdict(("order", "a", "b"), {**good, "aside": -.1}, set()), "cannot tell")
        self.assertEqual(r66.verdict(("order", "a", "b"), {"p": .5, "aside": .1}, {("order", "a", "b")}), "nothing")
        self.assertEqual(r66.verdict(("setting", "a", "b"), {"p": None}, {("setting", "a", "b")}), "cannot tell")


if __name__ == "__main__":
    unittest.main()
