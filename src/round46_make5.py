"""Round 46, the fifth no-message method: the fourth (src/round46_make4.py), with a careful hand. Reads no page and no word list of the manuscript.

    python -X utf8 -I src/round46_make5.py 1 out.tsv        # one book, start number 1: page, line, words

What changed, after Round 59: the fourth method put stray signs anywhere in a word, so his signs followed each other too loosely. Now he thinks of
"tries" strays and takes one that looks right to him: the more often he has already written each sign after the one before it, the more he likes it.
"care" says how much that counts (0 is the fourth method). There is no table of sign pairs anywhere: he learns them from his own writing.
"""
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import round46_make as one  # noqa: E402
import round46_make4 as four  # noqa: E402

rows, save = four.rows, four.save
SETTINGS = {**four.SETTINGS, "care": 1.0, "tries": 12}


def write(seed, settings=None, cut=None):
    S = dict(settings or SETTINGS)
    care, tries = S.pop("care"), S.pop("tries")
    seen, before = Counter(), Counter()

    def pairs(w):
        g = ["^", *one.signs("".join(w)), "$"]
        return list(zip(g, g[1:]))

    def learn(w):
        for a, b in pairs(w):
            seen[a, b] += 1
            before[a] += 1

    def likes(w):
        p = 1.0
        for a, b in pairs(w):
            p *= (seen[a, b] + .02) / (before[a] + 1)
        return p

    def stray(w, rng):
        learn(w)
        if not care:
            return one.stray(w, rng)
        ways = [one.stray(w, rng) for _ in range(tries)]
        got = rng.choices(ways, [likes(x) ** care for x in ways])[0]
        return got

    old, four.stray = four.stray, stray
    try:
        return four.write(seed, S, cut)
    finally:
        four.stray = old


if __name__ == "__main__":
    save(write(int(sys.argv[1])), sys.argv[2])
