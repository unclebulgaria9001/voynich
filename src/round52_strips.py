"""Round 52: how alike are the two halves' word maps once the known habits are taken out, one after another? Made-up books only.

    score(pages) -> {level: {strip: how alike}}      pages: [(style, [words of a line, ...])], "?" is a gap

The strips add up, in this order. The first is Round 51's own score.
    as Round 51        chance knows how common each word is in the half, and the touching signs
    inside pages       chance is worked out page by page, so that styles, sections and topics can't make a pattern
    no twins           a word beside itself is left out
    place              chance also knows which words like the first two and the last two places of a line
    two signs          chance also knows how well the last two signs of a word go with the first two of the next, learned from pairs
                       that hold a word outside the 100 commonest
    no look-alikes     pairs of words one sign apart are left out
"""
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round36_finder_text as T  # noqa: E402

SIZE, DRAWS, SEED, LEVELS = 100, 5, 20261252, (1000, 1500, 3000)
STRIPS = ("as Round 51", "inside pages", "no twins", "place", "two signs", "no look-alikes")


def one_apart(a, b):
    if abs(len(a) - len(b)) > 1:
        return False
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) <= 1
    a, b = sorted((a, b), key=len)
    return any(a == b[:i] + b[i + 1:] for i in range(len(b)))


def ratio(top, want, have):
    return np.divide(want, have, out=np.ones_like(want, dtype=float), where=have > 0)


def fitted(C, E, L, F):
    """Scale E until its rows, columns and touching-sign sums are those of C."""
    for _ in range(60):
        E = E * np.divide(C.sum(1, keepdims=True), h := E.sum(1, keepdims=True), out=np.zeros_like(h), where=h > 0)
        E = E * np.divide(C.sum(0, keepdims=True), h := E.sum(0, keepdims=True), out=np.zeros_like(h), where=h > 0)
        want, h = L.T @ C @ F, L.T @ E @ F
        E = E * (L @ np.divide(want, h, out=np.zeros_like(h), where=h > 0) @ F.T)
    return E


def by_group(rows, g, n):
    """Chance worked out inside each group and added up."""
    k = g.max() + 1
    R, K = np.zeros((k, n)), np.zeros((k, n))
    np.add.at(R, (g, rows[:, 0]), 1)
    np.add.at(K, (g, rows[:, 1]), 1)
    return (R / np.maximum(1, R.sum(1, keepdims=True))).T @ K


def sign_tie(pairs, at):
    """How much more often than chance each last-two-signs goes with each first-two-signs, from pairs with a word outside the common ones."""
    end, start, both = Counter(), Counter(), Counter()
    for x, y in pairs:
        if not (x in at and y in at):
            a, b = tuple(T.spell(x))[-2:], tuple(T.spell(y))[:2]
            end[a] += 1
            start[b] += 1
            both[a, b] += 1
    n = max(1, sum(end.values()))
    return lambda x, y: (both[a := tuple(T.spell(x))[-2:], b := tuple(T.spell(y))[:2]] + 3) / (end[a] * start[b] / n + 3)


def score(pages, levels=LEVELS):
    top = [w for w, _ in Counter(w for _, ls in pages for ws in ls for w in ws if w != "?").most_common(SIZE)]
    at, n = {w: i for i, w in enumerate(top)}, len(top)
    turn, halves, pairs = Counter(), ([], []), []
    for k, (style, lines) in enumerate(pages):
        half = halves[turn[style] % 2]
        turn[style] += 1
        for ws in lines:
            for j, (x, y) in enumerate(zip(ws, ws[1:])):
                if "?" not in (x, y):
                    pairs.append((x, y))
                    if x in at and y in at:
                        half.append((at[x], at[y], k, 0 if j == 0 else 2 if j == len(ws) - 2 else 1))
    halves = [np.array(h).reshape(-1, 4) for h in halves]
    tie = sign_tie(pairs, at)
    S = np.array([[tie(x, y) for y in top] for x in top])
    sp = [tuple(T.spell(w)) for w in top]
    near = np.array([[one_apart(a, b) for b in sp] for a in sp])
    L = (np.array([w[-1] for w in sp])[:, None] == np.unique([w[-1] for w in sp])[None]).astype(float)
    F = (np.array([w[0] for w in sp])[:, None] == np.unique([w[0] for w in sp])[None]).astype(float)
    most, rng, out = min(map(len, halves)), np.random.default_rng(SEED), {}
    for level in levels:
        if level > most:
            break
        got = {s: [] for s in STRIPS}
        for _ in range(DRAWS):
            Z = {s: [] for s in STRIPS}
            for h in halves:
                r = h[rng.choice(len(h), level, replace=False)]
                C = np.zeros((n, n))
                np.add.at(C, (r[:, 0], r[:, 1]), 1)
                pool = by_group(r, np.zeros(level, int), n)
                page = by_group(r, np.unique(r[:, 2], return_inverse=True)[1], n)
                place = ratio(None, by_group(r, r[:, 3], n), pool)
                off, far = ~np.eye(n, dtype=bool), ~near
                for s, E, keep in (("as Round 51", pool, None), ("inside pages", page, None), ("no twins", page, off), ("place", page * place, off),
                                   ("two signs", page * place * S, off), ("no look-alikes", page * place * S, far)):
                    c, e = (C, E) if keep is None else (C * keep, E * keep)
                    e = fitted(c, e, L, F)
                    Z[s].append(np.clip((c - e) / np.sqrt(e + 1), -4, 4))
            for s, (A, B) in Z.items():
                got[s].append(float((A * B).sum() / np.sqrt((A ** 2).sum() * (B ** 2).sum())))
        out[str(level)] = {s: round(float(np.mean(v)), 4) for s, v in got.items()}
    return {"pairs": most, "alike": out}
