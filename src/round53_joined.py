"""Round 53: does the rest that Round 52 left come from words that stand now as one, now as two?

    score(pages) -> figures      pages: [(style, [words of a line, ...])], "?" is a gap

A pair of common words is "joined" when the two written together are also a word of the same book.
    all          Round 52's last score, at 1,500 pairs in each half
    without      the same with every joined pair left out
    deal         the same with as many other pairs left out, picked by chance among pairs about as common (middle of DEALS)
    share        share of the pairs that chance expects in joined ones, which says how much was left out
    more         how many times more often than expected joined pairs stand side by side, all pairs of the book
    more, deal   the same for the pairs picked by chance
"""
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round36_finder_text as T  # noqa: E402
import round52_strips as S  # noqa: E402

LEVEL, DRAWS, DEALS, SEED = 1500, 10, 15, 20261253
BAND, LOW, HIGH = (.045, .11), .035, .045         # fixed on books 1 to 60 of each kind, before books 61 to 120 were made


def says(g):
    """What one typed copy says about "split words make the rest": lead, nothing or cannot tell."""
    if not BAND[0] <= g.get("all", 0) <= BAND[1]:
        return "cannot tell"
    if g["without"] < LOW and g["deal"] >= LOW:
        return "lead"
    return "nothing" if g["without"] >= HIGH else "cannot tell"


def ready(pages):
    """The common words' pairs in the two halves, and what Round 52 knows about the words."""
    count = Counter(w for _, ls in pages for ws in ls for w in ws if w != "?")
    top = [w for w, _ in count.most_common(S.SIZE)]
    at, turn, halves, pairs = {w: i for i, w in enumerate(top)}, Counter(), ([], []), []
    for k, (style, lines) in enumerate(pages):
        half = halves[turn[style] % 2]
        turn[style] += 1
        for ws in lines:
            for j, (x, y) in enumerate(zip(ws, ws[1:])):
                if "?" not in (x, y):
                    pairs.append((x, y))
                    if x in at and y in at:
                        half.append((at[x], at[y], k, 0 if j == 0 else 2 if j == len(ws) - 2 else 1))
    tie, sp = S.sign_tie(pairs, at), [tuple(T.spell(w)) for w in top]
    ends = lambda i: (np.array([w[i] for w in sp])[:, None] == np.unique([w[i] for w in sp])[None]).astype(float)  # noqa: E731
    return dict(halves=[np.array(h).reshape(-1, 4) for h in halves], L=ends(-1), F=ends(0), tie=np.array([[tie(x, y) for y in top] for x in top]),
                far=~np.array([[S.one_apart(a, b) for b in sp] for a in sp]), joined=np.array([[x + y in count for y in top] for x in top]))


def tables(r, d):
    n = len(d["far"])
    C = np.zeros((n, n))
    np.add.at(C, (r[:, 0], r[:, 1]), 1)
    pool = S.by_group(r, np.zeros(len(r), int), n)
    return C, S.by_group(r, np.unique(r[:, 2], return_inverse=True)[1], n) * S.ratio(None, S.by_group(r, r[:, 3], n), pool) * d["tie"]


def left(C, E, d, keep):
    e = S.fitted(C * keep, E * keep, d["L"], d["F"])
    return np.clip((C * keep - e) / np.sqrt(e + 1), -4, 4)


def alike(A, B):
    return float((A * B).sum() / np.sqrt((A ** 2).sum() * (B ** 2).sum()))


def dealt(E, d, rng):
    """As many pairs as the joined ones, picked by chance among pairs that chance expects about as often."""
    out, (i, j) = np.zeros_like(d["joined"]), np.nonzero(d["far"])
    order = np.argsort(-E[i, j], kind="stable")
    for part in np.array_split(order, max(1, len(order) // 50)):
        got = rng.permutation(d["joined"][i[part], j[part]])
        out[i[part], j[part]] = got
    return out


def score(pages):
    d = ready(pages)
    most = min(map(len, d["halves"]))
    if most < LEVEL:
        return {"pairs": most}
    rng, far, J = np.random.default_rng(SEED), d["far"], d["joined"]
    full = tables(np.concatenate(d["halves"]), d)
    E = S.fitted(full[0] * far, full[1] * far, d["L"], d["F"])
    deals = [dealt(E, d, rng) for _ in range(DEALS)]
    more = lambda M: float((full[0] * far * M).sum() / max(1e-9, (E * M).sum()))  # noqa: E731
    got = {"all": [], "without": [], "deal": []}
    for t in range(DRAWS):
        halves = [tables(h[rng.choice(len(h), LEVEL, replace=False)], d) for h in d["halves"]]
        for name, keep in (("all", far), ("without", far & ~J), ("deal", far & ~deals[t])):
            got[name].append(alike(*(left(C, e, d, keep) for C, e in halves)))
    dm = [more(M) for M in deals]
    out = {k: float(np.mean(v)) for k, v in got.items()}
    out.update({"share": float((E * J).sum() / E.sum()), "more": more(J & far), "more, deal": float(np.median(dm)), "deals at or over": sum(x >= more(J & far) for x in dm)})
    return {"pairs": most, **{k: round(v, 4) for k, v in out.items()}}
