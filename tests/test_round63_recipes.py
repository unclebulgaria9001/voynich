"""Round trip of the practice books of src/round63_recipes.py: one tiny book of each kind, read back with its own true table.
Made-up books only. Run from the repository folder:  python -m unittest tests.test_round63_recipes"""
import copy
import json
import random
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
sys.dont_write_bytecode = True

import round63_recipes as r  # noqa: E402

sc = r.sc


class TinyBooks(unittest.TestCase):
    """A page shape of 8 pages in each writing style, so each book takes a fraction of a second."""

    @classmethod
    def setUpClass(cls):
        pages = json.loads(sc.LAYOUT.read_text(encoding="utf-8"))["pages"]
        small = [p for p in pages if p["language"] != "B"][:8] + [p for p in pages if p["language"] == "B"][:8]
        cls.tmp = tempfile.TemporaryDirectory()
        path = Path(cls.tmp.name) / "layout.json"
        path.write_text(json.dumps({"pages": small}), encoding="utf-8")
        cls.real_layout, cls.real_recipes, cls.real_write = sc.LAYOUT, r.RECIPES, sc.write
        full = sc.LAYOUT

        memo = {}

        def write(*a, **k):
            """The scribe's stock of word parts (the 'twin' pass) is written on the whole page shape, as in a real book; on 16 pages his
            commonest words would all become signs and he would hardly find a word that says nothing. It depends only on the start
            number, so it is written once. The book itself is tiny."""
            if k.get("keep") is None:
                return cls.real_write(*a, **k)
            if a[0] not in memo:
                sc.LAYOUT, got = full, {"A": [], "B": []}
                try:
                    cls.real_write(*a, **{**k, "keep": got})
                finally:
                    sc.LAYOUT = path
                memo[a[0]] = got
            for s in "AB":
                k["keep"][s].extend(memo[a[0]][s])
        sc.write = write
        sc.LAYOUT = path
        r.RECIPES = copy.deepcopy(r.RECIPES)

    @classmethod
    def tearDownClass(cls):
        sc.LAYOUT, r.RECIPES, sc.write = cls.real_layout, cls.real_recipes, cls.real_write
        cls.tmp.cleanup()

    def check(self, kind, order="latin"):
        seed = 12345
        d = r.make_book(kind, seed, order, .5, tiny_letters=8000)
        units, text = r.read_back(d)
        self.assertGreater(len(units), 300)
        self.assertEqual(text, d["hidden"])
        self.assertEqual(units, r.in_order({(p, l): c for p, l, c in (d.get("carries of the true words") or d["carries"])}))
        rng = random.Random(f"r1400 {kind} {seed}")
        key, said, stream = r.build(kind, r.latin_words(d["how"]["text"], rng, 8000), rng)
        if order == "latin":
            want = " ".join(said) + " " if kind in ("SP1", "SP2") else "".join(said)
            self.assertTrue(want.startswith(text.replace(".", " ")))
            self.assertEqual(stream[:len(units)], units)
        for s in "AB":                                            # the table the search counts with: first letters, no nulls or spaces
            self.assertTrue(all(x in r.LETTERS for x in d["table"][s].values()))
            for c, letter in d["table"][s].items():
                self.assertEqual(letter, d["unit letters"][d["table full"][s][c]][0])
        stats = r.truth_stats(d)
        self.assertTrue(0 <= stats["ceiling by words"] <= 1)
        return d, stats

    def test_every_kind(self):
        for kind in r.KINDS:
            with self.subTest(kind=kind):
                d, stats = self.check(kind)
                types = set(d["unit types"][u] for _p, _l, ws in (d.get("carries of the true words") or d["carries"]) for w in ws for u in w)
                if kind in ("U2", "U3"):
                    self.assertTrue({"doubled letter", "syllable", "short word or shorthand mark"} <= types)
                    self.assertGreater(stats["share of letters in many-letter units"], 0)
                if kind in ("SP1", "SP2"):
                    self.assertIn("space", types)
                if kind in ("L1", "U1", "SP1", "SP2"):
                    self.assertEqual(stats["share of letters in many-letter units"] > 0, kind == "L1")
                if kind == "SP2":
                    self.assertIn("sentence end", types)
                if kind == "U4":
                    self.assertTrue(d["two-stroke signs"]["A"])
                if kind == "P1":
                    self.assertLess(stats["ceiling by words"], .5)

    def test_shuffled_twin(self):
        d, _ = self.check("U2", "shuffled")
        self.assertEqual(d["how"]["order"], "shuffled")


if __name__ == "__main__":
    unittest.main()
