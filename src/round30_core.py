"""Round 30, far word pairs: the one figure, worked out fast. Reads nothing.

The figure is "tokens" of src/pairs_core.py, not changed: count every use of a pair of neighbouring words on a page that
has the same pair, in the same order, on a page at least 10 pages away and on another folded sheet. Pairs of the same word,
or of two words one sign apart, are left out. The score is how many spreads the count sits above the same count after
shuffling: a word may only move inside its page, to a place whose old word had the same first and last letter
(the first letter of "ch" is c). The harder score is the same with the first two and the last two letters held.

pairs_core.figures works out five figures and is slow; this file works out only the one, with arrays, so that 200 shuffles
can be used in place of 20. `python -I src/round30_proof.py check` shows that both give the same count.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np  # noqa: E402

from pairs_core import G, one_edit  # noqa: E402

SHUFFLES, SEED = 200, 30
NOTHING, LEAD, HARDER = 5.3, 12.4, 4.0    # the marks; settled in the plan


class Book:
    def __init__(self, pages, sheets):
        """pages: a list of pages, each a list of words, in book order. sheets: the folded sheet of each page."""
        assert len(pages) == len(sheets)
        number = {}
        self.word = np.array([number.setdefault(w, len(number)) for p in pages for w in p], dtype=np.int64)
        self.names = list(number)
        self.V = len(number)
        self.page = np.repeat(np.arange(len(pages)), [len(p) for p in pages])
        self.P = len(pages)
        self.pairs_at = np.flatnonzero(self.page[:-1] == self.page[1:])
        s = np.array([str(x) for x in sheets])
        n = np.arange(self.P)
        self.far = ((np.abs(n[:, None] - n[None, :]) >= G) & (s[:, None] != s[None, :])).astype(np.float32)
        self._near = {}
        self.hold(1)

    def hold(self, letters):
        """What the shuffle holds still: the page, and the first and last `letters` letters of the word in each place."""
        kinds = {}
        kind = np.array([kinds.setdefault((w[:letters], w[-letters:]), len(kinds)) for w in self.names], dtype=np.int64)
        self.group = self.page * len(kinds) + kind[self.word]
        self.places = np.argsort(self.group, kind="stable")

    def near(self, key):
        v = self._near.get(key)
        if v is None:
            v = self._near[key] = one_edit(self.names[key // self.V], self.names[key % self.V])
        return v

    def count(self, word):
        keys, at = np.unique(word[self.pairs_at] * self.V + word[self.pairs_at + 1], return_inverse=True)
        used = np.flatnonzero(np.bincount(at) > 1)                       # a pair used once cannot come back
        used = used[[not self.near(int(k)) for k in keys[used]]] if len(used) else used
        row = np.full(len(keys), -1)
        row[used] = np.arange(len(used))
        ok = row[at] >= 0
        table = np.zeros((len(used), self.P), dtype=np.float32)
        np.add.at(table, (row[at][ok], self.page[self.pairs_at][ok]), 1)
        return int((table * ((table > 0).astype(np.float32) @ self.far > 0)).sum())

    def shuffled(self, rng):
        new = np.empty_like(self.word)
        new[self.places] = self.word[np.lexsort((rng.random(len(self.word)), self.group))]
        return new

    def cannot_move(self):
        """Share of words whose place can only ever get the same word again."""
        fixed = 0
        for part in np.split(self.word[self.places], np.flatnonzero(np.diff(self.group[self.places])) + 1):
            fixed += len(part) * (len(np.unique(part)) == 1)
        return fixed / len(self.word)


def against_shuffle(b, letters, shuffles, seed):
    b.hold(letters)
    rng = np.random.default_rng(seed)
    seen = b.count(b.word)
    null = np.array([b.count(b.shuffled(rng)) for _ in range(shuffles)], dtype=float)
    mean, spread = float(null.mean()), float(null.std(ddof=1))
    return {"count": seen, "shuffled count": round(mean, 2), "spread": round(spread, 3),
            "score": round((seen - mean) / spread, 3) if spread else 0.0, "cannot move": round(b.cannot_move(), 3)}


def score(pages, sheets, shuffles=SHUFFLES, seed=SEED):
    b = Book(pages, sheets)
    first = against_shuffle(b, 1, shuffles, seed)
    harder = against_shuffle(b, 2, shuffles, seed)
    return {"words": len(b.word), "different words": b.V, "pages": b.P, **first, **{f"harder {k}": v for k, v in harder.items() if k != "count"}}


def verdict(first, harder):
    """Nothing: the first score is low. Lead: the first is high and the harder one is too. Else: cannot tell."""
    return "nothing" if first <= NOTHING else "lead" if first >= LEAD and harder >= HARDER else "cannot tell"
