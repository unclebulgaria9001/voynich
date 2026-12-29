"""Self-checks of the word model, on made-up lines.

    python -I -m pytest tests/test_word_model.py
"""
import json
import random
import re
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace as Bag

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import word_weights as ww  # noqa: E402


def made_up():
    """`ab` `cd` is one word split: often together, narrow, doubted. `ef` `gh` is joined by accident. Everything else is luck."""
    rng, words = random.Random(3), ["ab", "cd", "ef", "gh", "k", "l", "m", "n", "p", "q", "r", "s"]
    lines, wide, unsure = [("f1r", ["abcd", "efgh"])], [[0.0]], [[False]]
    for i in range(600):
        ws = [rng.choice(words) for _ in range(8)]
        if i % 5 == 0:
            ws[2:4] = ["ab", "cd"]
        split = [p == ("ab", "cd") for p in zip(ws, ws[1:])]
        lines.append((f"f{i % 20}r", ws))
        wide.append([rng.gauss(-.5 if s else 0, .1) for s in split])
        unsure.append([s and rng.random() < .5 for s in split])
    return lines, wide, unsure, words


class Model(unittest.TestCase):
    def test_the_branches(self):
        m = ww.model(*made_up())
        lean = {tuple(p[:2]): p[-1] for p in m["one_or_two"]["pairs"]}
        self.assertEqual(lean, {(1, 2): "one", (3, 4): "two"})
        links = {b: {tuple(l[:2]) for l in g["links"]} for b, g in m["graphs"].items()}
        self.assertIn((1, 2), links["two"])
        self.assertNotIn((1, 2), links["one"])

    def test_a_gap_makes_no_neighbours(self):
        _, seen, _ = ww.beside([("f1r", ["a", "?", "b", "c"])], ["a", "b", "c"])
        self.assertEqual(dict(seen), {("b", "c"): 1})

    def test_joining(self):
        self.assertEqual(ww.merged([("f1r", ["x", "a", "b", "b"])], {("a", "b")}), [("f1r", ["x", "ab", "b"])])

    def test_words_and_widths_meet(self):
        wide = {("f1r.4.w1", "f1r.4.w2"): 1.5, ("f1r.4.w2", "f1r.4.w3"): 1.7, ("f1r.4.w3", "f1r.4.w4"): 9.0}
        self.assertEqual(ww.gaps_of("f1r", Bag(number="4", gaps=list(".,.-")), wide), [1.5, None, 1.7, None])

    def test_the_saved_model_holds_no_typed_word(self):
        m = json.loads((ROOT / "weights/model.json").read_text(encoding="utf-8"))
        name = re.compile(r"\d+(\+\d+)?")
        for p in m["one_or_two"]["pairs"]:
            self.assertTrue(all(name.fullmatch(str(x)) for x in p[:3]), p)
            self.assertIn(p[-1], ("one", "two", "cannot tell"))
        for g in m["graphs"].values():
            self.assertTrue(all(name.fullmatch(str(x)) for l in g["links"] for x in l[:2]))

    def test_flair_holds_no_typed_word(self):
        f, m = (json.loads((ROOT / f"weights/{x}.json").read_text(encoding="utf-8")) for x in ("flair", "model"))
        for x in f["openers"]:
            self.assertTrue(isinstance(x[2], int) or x[2] == "rare", x)
            self.assertTrue(x[5] is None or isinstance(x[5], int) or x[5] in ("rare", "not a word"), x)
        self.assertTrue(all(isinstance(x[1], int) or x[1] == "rare" for x in f["rare signs"]))
        self.assertEqual(sum(x[1] for x in m["flair"]["words"]), sum(isinstance(x[2], int) for x in f["openers"]))
        self.assertTrue(all(x["url"].startswith("https://") and x["kind"] in ("idea", "observation", "counted", "tested") for x in m["flair"]["what it could be"]))


if __name__ == "__main__":
    unittest.main()
