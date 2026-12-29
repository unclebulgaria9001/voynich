"""Round 58's writers and its split score, on made-up lines only."""
import json
import random
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round58_clumps as c  # noqa: E402


class Round58(unittest.TestCase):
    def test_reuse_keeps_every_line_as_long_as_it_was(self):
        rng = random.Random(1)
        rows = [(f"p{i // 20}", i, [f"w{rng.randrange(300)}" for _ in range(8)]) for i in range(600)]
        new = c.phrases(rows, .3, random.Random(2), longest=3)
        self.assertEqual([(a, b, len(w)) for a, b, w in rows], [(a, b, len(w)) for a, b, w in new])
        self.assertNotEqual(rows, new)

    def test_dealing_again_keeps_the_scores(self):
        half = [np.arange(5.0), np.arange(5.0, 12)]
        for inside in (False, True):
            got = c.dealt(half, np.random.default_rng(3), inside)
            self.assertEqual([len(q) for q in got], [5, 7])
            self.assertEqual(sorted(np.concatenate(got)), sorted(np.concatenate(half)))

    def test_the_page_says_what_the_check_found(self):
        t = json.loads((ROOT / "results/round58/check.json").read_text(encoding="utf-8"))["table"]
        self.assertEqual([t[k]["in all four"] for k in ("plain", "pairs again", "short phrases", "phrases")], [0, 6, 10, 5])


if __name__ == "__main__":
    unittest.main()
