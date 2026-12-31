"""Self-checks of Round 67 on made-up lines. Reads nothing of the manuscript.

    python -X utf8 -I -m pytest tests/test_round67.py
"""
import random
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import round67_margin as r67  # noqa: E402

WORDS = ["daiin", "chol", "qokeedy", "shedy", "otar", "okaiin", "cheol", "ykar", "dar", "sheey", "qotal", "lchey"]


def lines(n, rng):
    return [[rng.choice(WORDS) for _ in range(rng.randrange(3, 8))] for _ in range(n)]


class Parts(unittest.TestCase):
    def test_places(self):
        self.assertEqual([r67.word_at(["a", "b", "c"], p) for p in r67.PLACES], ["a", "b", "c"])
        self.assertIsNone(r67.word_at(["a"], "second word"))

    def test_agreeing_lines(self):
        self.assertEqual(r67.agreeing(["a", "a", "b", "c", None], [1, 1, 1, 2, 2]), 1)
        self.assertEqual(r67.agreeing(["a"] * 4, [1, 2, 3, 4]), 0)


class TestA(unittest.TestCase):
    def test_planted_found_and_meaningless_not(self):
        rng = random.Random(3)
        labels = list("abcdefgh" * 4)[:26]
        L = lines(26, rng)
        for ws, x in zip(L, labels):
            ws[0] = {"a": "okedy", "b": "shol", "c": "daram", "d": "cthor", "e": "kaiin", "f": "ytey", "g": "lkar", "h": "sain"}[x]
        self.assertLessEqual(r67.test_a(L, labels, random.Random(1))["p"], r67.P_MARK)
        self.assertGreater(r67.test_a(lines(26, rng), labels, random.Random(1))["p"], r67.P_MARK)


class RealRun(unittest.TestCase):
    def test_refused_without_a_published_plan(self):
        with tempfile.TemporaryDirectory(dir=ROOT / "work") as folder:
            draft = Path(folder) / "draft.md"
            draft.write_text("Status: draft\n", encoding="utf-8")
            self.assertGreaterEqual(len(r67.problems(draft.relative_to(ROOT).as_posix())), 4)
        with mock.patch.object(r67, "problems", lambda: ["no plan"]), self.assertRaises(SystemExit):
            r67.real()

    def test_words_for_the_outcome(self):
        self.assertEqual(r67.verdict({"p": .001}, False), "lead")
        self.assertEqual(r67.verdict({"p": .5}, True), "nothing")
        self.assertEqual(r67.verdict({"p": .5}, False), "cannot tell")
        self.assertEqual(r67.verdict({"p": None}, True), "cannot tell")


if __name__ == "__main__":
    unittest.main()
