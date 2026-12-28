"""PAIRS test, core: do the same two neighbouring words stand side by side again far away?

No manuscript text is read here. Every function takes a text already laid on pages (a list of pages, each a list of
word strings) plus the folded sheet of each page, and returns figures. The figures are NEVER computed on the
manuscript in the proof (see PAIRS-PLAN.draft.md); only src/pairs_ms.py would do that, once, after a published plan.

Candidate figures (all compared with the same reference: words shuffled inside each page, a word moving only to a
slot whose old word had the same first and last sign, so the sign-to-sign link between neighbours is kept):

  types     the reviewer's first try: how many different ordered pairs of neighbouring words occur on two pages
            at least G pages apart that are on different folded sheets. Pairs of identical words, or of words one
            sign apart, are left out.
  tokens    the same, but counting every use of such a pair (a pair used 30 times counts 30, not 1).
  rare      "types", but only pairs whose two words are both outside the text's TOP most common words.
  skip      "types" for words two apart (one word between them) instead of neighbours.
  order     of the unordered word pairs that meet as neighbours on two far-apart pages (either order), the share
            that meet in the same order both times.

The score of a figure is "spreads above the shuffle": (figure - shuffle average) / shuffle spread.
"""
import random
from collections import Counter, defaultdict

import numpy as np

G = 10          # pages apart, at least
TOP = 50        # "rare": leave out pairs that use any of the text's 50 most common words
N_SHUFFLE = 20
FIGURES = ("types", "tokens", "rare", "skip", "order")


def one_edit(a, b):
    if a == b:
        return True
    la, lb = len(a), len(b)
    if abs(la - lb) > 1:
        return False
    if la == lb:
        return sum(x != y for x, y in zip(a, b)) <= 1
    if la > lb:
        a, b, la, lb = b, a, lb, la
    i = 0
    while i < la and a[i] == b[i]:
        i += 1
    return a[i:] == b[i + 1:]


class Text:
    """Integer form of a paged text, with the word classes the shuffle needs."""

    def __init__(self, pages, sheets):
        vocab = {}
        self.pages = [np.array([vocab.setdefault(w, len(vocab)) for w in p], dtype=np.int64) for p in pages]
        self.words = list(vocab)
        self.V = len(vocab)
        self.sheets = list(sheets)
        cls = {}
        self.cls = np.array([cls.setdefault((w[0], w[-1]), len(cls)) for w in self.words], dtype=np.int64)
        c = Counter()
        for p in self.pages:
            c.update(p.tolist())
        top = {w for w, _ in c.most_common(TOP)}
        self.common = np.zeros(self.V, dtype=bool)
        self.common[list(top)] = True
        self._edit = {}

    def near(self, a, b):
        k = (a, b) if a < b else (b, a)
        v = self._edit.get(k)
        if v is None:
            v = one_edit(self.words[a], self.words[b])
            self._edit[k] = v
        return v


def _far(ps, sheets):
    """ps sorted page numbers. True if two of them are G or more apart and on different sheets."""
    if ps[-1] - ps[0] < G:
        return False
    for i, p in enumerate(ps):
        for q in ps[i + 1:]:
            if q - p >= G and sheets[p] != sheets[q]:
                return True
    return False


def _far_pages(ps, sheets):
    """Pages in ps that have a far partner in ps."""
    out = set()
    for i, p in enumerate(ps):
        for q in ps:
            if abs(q - p) >= G and sheets[p] != sheets[q]:
                out.add(p)
                break
    return out


def figures(T, pages=None):
    """All candidate figures for one arrangement of the words (pages: list of int arrays)."""
    pages = T.pages if pages is None else pages
    V, sheets = T.V, T.sheets
    where = defaultdict(set)       # pair key -> pages
    uses = defaultdict(Counter)    # pair key -> page -> count
    where2 = defaultdict(set)
    for pi, ws in enumerate(pages):
        if len(ws) > 1:
            keys = (ws[:-1] * V + ws[1:]).tolist()
            for k in keys:
                where[k].add(pi)
                uses[k][pi] += 1
        if len(ws) > 2:
            for k in (ws[:-2] * V + ws[2:]).tolist():
                where2[k].add(pi)
    types = tokens = rare = 0
    far_keys = set()
    for k, ps in where.items():
        if len(ps) < 2:
            continue
        a, b = divmod(k, V)
        if T.near(a, b):
            continue
        ps = sorted(ps)
        if not _far(ps, sheets):
            continue
        far_keys.add(k)
        types += 1
        if not T.common[a] and not T.common[b]:
            rare += 1
        fp = _far_pages(ps, sheets)
        tokens += sum(n for p, n in uses[k].items() if p in fp)
    skip = 0
    for k, ps in where2.items():
        if len(ps) < 2:
            continue
        a, b = divmod(k, V)
        if T.near(a, b):
            continue
        if _far(sorted(ps), sheets):
            skip += 1
    # order: unordered pairs meeting far apart in any order; share meeting in the same order
    meet = same = 0
    seen = set()
    for k, ps in where.items():
        a, b = divmod(k, V)
        if a == b or T.near(a, b):
            continue
        u = (a, b) if a < b else (b, a)
        if u in seen:
            continue
        seen.add(u)
        kab, kba = u[0] * V + u[1], u[1] * V + u[0]
        pab, pba = where.get(kab, set()), where.get(kba, set())
        allp = sorted(pab | pba)
        if len(allp) < 2 or not _far(allp, sheets):
            continue
        meet += 1
        if kab in far_keys or kba in far_keys:
            same += 1
    order = same / meet if meet else 0.0
    return {"types": types, "tokens": tokens, "rare": rare, "skip": skip, "order": order, "meet": meet}


def shuffle_class(T, rng):
    """Shuffle words inside each page; a word only moves to a slot whose old word had the same first and last sign."""
    out = []
    for ws in T.pages:
        new = ws.copy()
        c = T.cls[ws]
        for k in np.unique(c):
            idx = np.flatnonzero(c == k)
            if len(idx) > 1:
                new[idx] = ws[idx[rng.permutation(len(idx))]]
        out.append(new)
    return out


def shuffle_plain(T, rng):
    return [ws[rng.permutation(len(ws))] for ws in T.pages]


def frozen_share(T):
    """Share of words the class shuffle cannot move to a different word (alone in their class on the page, or all
    words of their class on the page are the same word)."""
    fixed = total = 0
    for ws in T.pages:
        c = T.cls[ws]
        for k in np.unique(c):
            idx = np.flatnonzero(c == k)
            total += len(idx)
            if len(set(ws[idx].tolist())) == 1:
                fixed += len(idx)
    return fixed / max(total, 1)


def score(pages, sheets, n=N_SHUFFLE, seed=7, kind="class"):
    """Figures for the text, the shuffle averages and spreads, and the scores (spreads above the shuffle)."""
    T = Text(pages, sheets)
    rng = np.random.default_rng(seed)
    obs = figures(T)
    shuf = shuffle_class if kind == "class" else shuffle_plain
    null = [figures(T, shuf(T, rng)) for _ in range(n)]
    out = {"words": int(sum(len(p) for p in T.pages)), "types_of_words": T.V}
    for f in FIGURES + ("meet",):
        v = np.array([d[f] for d in null], dtype=float)
        m, s = float(v.mean()), float(v.std(ddof=1))
        out[f] = obs[f]
        out[f + " shuffle mean"] = round(m, 4)
        out[f + " score"] = round((obs[f] - m) / s, 3) if s > 0 else 0.0
    return out
