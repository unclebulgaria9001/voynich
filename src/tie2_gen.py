"""TIE2: made-up texts with a known cause of the tie "ends in y, then starts with q".

The only thing taken from the manuscript is its shape: the Currier B paragraph lines of the OPEN pages, read
through loader.load(), give (1) the length of every line, in order, and (2) how often each word stands first in
a line, last in a line, and elsewhere. No pair of neighbouring manuscript words is counted here, and the
TIE2 statistic is never computed on the manuscript in this file.

Kinds of made-up text (all have the manuscript's line lengths and word frequencies by place in the line):
  none        no link: words drawn on their own (by place in the line), with the background habits only
  chosen      after a word ending in y, words starting with q are picked K times more often
  hard        as chosen, but every q word has its own pull: K times a random factor (spread SIGMA on a log scale)
  changed     words are drawn without the y pull; then after a word ending in y, a word starting with o gets
              q put in front, with chance RATE (1.0, 0.5, 0.2). The words underneath are first "un-q'd" by a
              share M (q+B counts moved to B) so the surface link matches the manuscript's published size.
  mixture     half the extra y-then-q pairs come from changing, half from choosing
"Background habits", the same in every kind, copy the published sizes of other pairs (TIE.md): after n, words
starting with o are 1.4 times as likely; after n, l or r, words starting with q are 0.6 times as likely.
"""
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import numpy as np

from loader import glyphs, load

TARGET_RATIO = 1219 / 725        # TIE.md, Currier B second half: y-then-q seen, against chance
SIGMA = 0.7
ENDS = ("y", "n", "l", "r", "other")


def shape():
    """Line lengths and word counts by place, Currier B paragraph text, open pages only (commas split)."""
    lines = [[tuple(glyphs(w)) for w in l.words]
             for p in load() if p.language == "B"
             for l in p.lines if l.kind[0] == "P" and l.words]
    lengths = [len(l) for l in lines]
    first, mid, last = Counter(), Counter(), Counter()
    for l in lines:
        first[l[0]] += 1
        if len(l) > 1:
            last[l[-1]] += 1
            mid.update(l[1:-1])
    return lengths, first, mid, last


class Maker:
    def __init__(self, lengths, first, mid, last):
        self.lengths = np.array(lengths)
        vocab = sorted(set(first) | set(mid) | set(last))
        self.vocab = vocab
        self.index = {w: i for i, w in enumerate(vocab)}
        self.base = {k: np.array([c[w] for w in vocab], dtype=float) for k, c in
                     (("first", first), ("mid", mid), ("last", last))}
        self.front = np.array([w[0] for w in vocab], dtype=object)
        self.end_class = np.array([ENDS.index(w[-1]) if w[-1] in ENDS[:-1] else 4 for w in vocab])
        self.is_q = self.front == "q"
        self.is_o = self.front == "o"
        # families inside the vocabulary: q+B and B both present
        self.pairs = [(self.index[w], self.index[w[1:]]) for w in vocab
                      if len(w) >= 2 and w[0] == "q" and w[1:] in self.index]

    def unq(self, m):
        """Word counts with a share m of every q+B moved to its B (m below 0: share -m of B moved to q+B)."""
        out = {}
        for k, c in self.base.items():
            c = c.copy()
            for qi, bi in self.pairs:
                if m >= 0:
                    move = m * c[qi]
                    c[qi] -= move
                    c[bi] += move
                else:
                    move = -m * c[bi]
                    c[bi] -= move
                    c[qi] += move
            out[k] = c
        return out

    def pulls(self, K=1.0, word_noise=None):
        """Pull on every word after each ending class: array (5 endings, vocab)."""
        g = np.ones((5, len(self.vocab)))
        g[1, self.is_o] *= 1.4
        for e in (1, 2, 3):
            g[e, self.is_q] *= 0.6
        y = np.where(self.is_q, K, 1.0)
        if word_noise is not None:
            y = y * np.where(self.is_q, word_noise, 1.0)
        g[0] *= y
        return g

    def make(self, rng, K=1.0, rate=0.0, m=0.0, sigma=0.0):
        """One text: list of lines of sign tuples."""
        counts = self.unq(m) if m else self.base
        noise = np.exp(sigma * rng.standard_normal(len(self.vocab))) if sigma else None
        g = self.pulls(K, noise)
        cum = {}
        for place in ("mid", "last"):
            p = counts[place][None, :] * g
            cum[place] = np.cumsum(p / p.sum(1, keepdims=True), axis=1)
        p0 = counts["first"] / counts["first"].sum()
        L = self.lengths
        words = np.full((len(L), L.max()), -1)
        words[:, 0] = np.searchsorted(np.cumsum(p0), rng.random(len(L)) * 0.999999999)
        for k in range(1, L.max()):
            rows = np.flatnonzero(L > k)
            prev_end = self.end_class[words[rows, k - 1]]
            place_last = L[rows] == k + 1
            u = rng.random(len(rows)) * 0.999999999
            for place, sel in (("last", place_last), ("mid", ~place_last)):
                for e in range(5):
                    r = sel & (prev_end == e)
                    if r.any():
                        words[rows[r], k] = np.searchsorted(cum[place][e], u[r])
        lines = []
        for i, n in enumerate(L):
            line = [self.vocab[j] for j in words[i, :n]]
            if rate:
                for k in range(1, n):
                    if line[k - 1][-1] == "y" and line[k][0] == "o" and rng.random() < rate:
                        line[k] = ("q",) + line[k]
            lines.append(line)
        return lines


def ratio(maker, seeds, **kw):
    from tie2_core import link_ratio
    return float(np.mean([link_ratio(maker.make(np.random.default_rng(s), **kw)) for s in seeds]))


def tune(maker, name, fixed, low, high, target=TARGET_RATIO, seeds=(9001, 9002), steps=12):
    """Bisection on one setting so that the mean y-then-q ratio of two tuning texts hits the target.
    The ratio must rise with the setting. Returns (value, ratio reached)."""
    r_low, r_high = ratio(maker, seeds, **{**fixed, name: low}), ratio(maker, seeds, **{**fixed, name: high})
    if r_high < target:
        return high, r_high
    if r_low > target:
        return low, r_low
    for _ in range(steps):
        mid = (low + high) / 2
        if ratio(maker, seeds, **{**fixed, name: mid}) < target:
            low = mid
        else:
            high = mid
    v = (low + high) / 2
    return v, ratio(maker, seeds, **{**fixed, name: v})
