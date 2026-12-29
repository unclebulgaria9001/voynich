"""Made-up text only. Which habits with no message make the Round 51 two-halves score rise?
The score below is a copy of the logic in voynich-public src/round51_trial.py and round51_signs.py (read, not imported)."""
import sys, json
from collections import Counter
import numpy as np

SIZE, DRAWS, LEVEL = 100, 5, 1500

def beyond_signs(C, last, first):
    L = (np.asarray(last)[:, None] == np.unique(last)[None]).astype(float)
    F = (np.asarray(first)[:, None] == np.unique(first)[None]).astype(float)
    E = np.ones_like(C)
    for _ in range(60):
        for want, ax in ((C.sum(1, keepdims=True), 1), (C.sum(0, keepdims=True), 0)):
            h = E.sum(ax, keepdims=True)
            E = E * np.divide(want, h, out=np.zeros_like(h), where=h > 0)
        want, h = L.T @ C @ F, L.T @ E @ F
        E = E * (L @ np.divide(want, h, out=np.zeros_like(h), where=h > 0) @ F.T)
    return C, E

def z_of(C, E):
    return np.clip((C - E) / np.sqrt(E + 1), -4, 4)

def halves(pages, how="turn"):
    turn, out = Counter(), ([], [])
    for k, (style, lines, strata) in enumerate(pages):
        if how == "turn":
            out[turn[style] % 2].append((lines, strata)); turn[style] += 1
        elif how == "leaf":                       # both sides of a leaf go to the same half
            out[(k // 2) % 2].append((lines, strata))
    return out

def score(pages, how="turn", strat=None, no_diag=False, level=LEVEL, seed=1, way=None):
    """strat: None (as Round 51), 'style', 'page' or 'place': chance is worked out inside each group and added up."""
    top = [w for w, _ in Counter(w for _, ls, _ in pages for ws in ls for w in ws).most_common(SIZE)]
    at = {w: i for i, w in enumerate(top)}
    last, first = [w[-1] for w in top], [w[0] for w in top]
    H = []
    for h in halves(pages, how):
        rows = []
        for pi, (lines, strata) in enumerate(h):
            for ws in lines:
                for j, (x, y) in enumerate(zip(ws, ws[1:])):
                    if x in at and y in at:
                        g = 0 if strat is None else strata["style"] if strat == "style" else strata["page"] if strat == "page" else (0 if j == 0 else 2 if j == len(ws) - 2 else 1)
                        rows.append((at[x], at[y], g))
        H.append(np.array(rows).reshape(-1, 3))
    n = min(map(len, H))
    if n < level:
        return None, n
    rng, got = np.random.default_rng(seed), []
    for _ in range(DRAWS):
        G = []
        for h in H:
            s = h[rng.choice(len(h), level, replace=False)]
            Ct, Et = np.zeros((SIZE, SIZE)), np.zeros((SIZE, SIZE))
            for g in np.unique(s[:, 2]):
                C = np.zeros((SIZE, SIZE)); q = s[s[:, 2] == g]
                np.add.at(C, (q[:, 0], q[:, 1]), 1)
                C, E = beyond_signs(C, last, first)
                Ct += C; Et += E
            Z = z_of(Ct, Et)
            if no_diag:
                np.fill_diagonal(Z, 0)
            if way == "one way":                 # only what depends on which word comes first
                Z = (Z - Z.T) / 2
            G.append(Z)
        A, B = G
        got.append(float((A * B).sum() / np.sqrt((A ** 2).sum() * (B ** 2).sum())))
    return float(np.mean(got)), n

# ---------- the made-up writer ----------
ST1, ST2, EN1, EN2 = "qodcstky", "aeio", "ynlrsm", "aide"

def vocab(rng, V=2000):
    fam = rng.integers(0, V // 4, V)
    words = [ST1[rng.choice(8, p=[.2, .2, .15, .15, .1, .1, .05, .05])] + ST2[rng.integers(4)] + f"{fam[i]}x{i}" + EN2[rng.integers(4)] + EN1[rng.choice(6, p=[.35, .2, .15, .15, .1, .05])] for i in range(V)]
    p = 1 / np.arange(1, V + 1) ** 1.0
    return words, p / p.sum(), fam

def book(seed, pages=200, lines=20, width=9, two_sign=0., one_sign=1., sty=0., sec=0., leaf=0., page=0., repeat=0., family=0., place=1., glue=0., glue_n=10, order=0.):
    rng = np.random.default_rng(seed)
    words, p, fam = vocab(rng)
    V = len(words)
    e2 = np.array([EN2.index(w[-2]) * 6 + EN1.index(w[-1]) for w in words]); s2 = np.array([ST1.index(w[0]) * 4 + ST2.index(w[1]) for w in words])
    T1 = rng.normal(0, 1, (6, 8)); T2 = rng.normal(0, 1, (24, 32))
    T = one_sign * T1[e2 % 6][:, None].repeat(32, 1)[:, :] * 0  # placeholder, built below
    tab = one_sign * T1[np.arange(24) % 6][:, np.arange(32) // 4] + two_sign * T2          # (last two signs, first two signs)
    a_sty, a_sec = rng.normal(0, 1, (2, V)), rng.normal(0, 1, (5, V))
    own = (rng.random((SIZE, SIZE)) < .1) * order                                        # a true habit between whole words (stands in for a message)
    firsts, lasts = rng.choice(SIZE, 8, replace=False), rng.choice(SIZE, 8, replace=False)
    gl = rng.choice(SIZE, (glue_n, 2), replace=False) if glue else np.zeros((0, 2), int)
    glue_to = {int(a): int(b) for a, b in gl}
    members = {}
    for i in range(V):
        members.setdefault(fam[i], []).append(i)
    out, cache = [], {}
    for k in range(pages):
        style = 0 if k < pages * .35 else 1
        section = (0 if k < pages * .25 else 1) if style == 0 else (2 if k < pages * .55 else 3 if k < pages * .8 else 4)
        lw = p * np.exp(sty * a_sty[style] + sec * a_sec[section])
        if leaf:
            lw = lw * np.exp(leaf * np.random.default_rng(seed * 7919 + k // 2).normal(0, 1, V))
        if page:
            lw = lw * np.exp(page * rng.normal(0, 1, V))
        lw = lw / lw.sum()
        ls = []
        for _ in range(lines):
            ws, prev = [], None
            for j in range(width):
                if prev is not None and prev in glue_to and rng.random() < glue:
                    i = glue_to[prev]
                elif prev is not None and rng.random() < repeat:
                    i = prev
                elif prev is not None and rng.random() < family:
                    i = int(rng.choice(members[fam[prev]]))
                else:
                    w = lw.copy()
                    if prev is not None:
                        w = w * np.exp(tab[e2[prev], s2])
                        if order and prev < SIZE:
                            w[:SIZE] = w[:SIZE] * (1 + own[prev])
                    if place != 1.:
                        if j == 0: w[firsts] *= place
                        if j == width - 1: w[lasts] *= place
                    c = np.cumsum(w)
                    i = int(np.searchsorted(c, rng.random() * c[-1]))
                ws.append(i); prev = i
            ls.append([words[i] for i in ws])
        out.append(("AB"[style], ls, {"style": style, "page": k}))
    return out

def trial(name, n=5, how="turn", strat=None, no_diag=False, way=None, **kw):
    got = [score(book(1000 + s, **kw), how=how, strat=strat, no_diag=no_diag, way=way) for s in range(n)]
    v = [g[0] for g in got if g[0] is not None]
    r = {"writer": name, "books": len(v), "lowest": round(min(v), 3), "middle": round(float(np.median(v)), 3), "highest": round(max(v), 3), "pairs in a half": int(np.median([g[1] for g in got]))}
    print(json.dumps(r), flush=True)
    return r

if __name__ == "__main__":
    part = sys.argv[1]
    if part == "a":
        trial("nothing at all (words drawn alone)")
        trial("one-sign tie only (the habit Round 51 takes out)", one_sign=1.)
        trial("true word habit (stands in for a message)", order=3.)
        for g in (.3, .6, 1.):
            trial(f"two-sign tie, strength {g}", two_sign=g)
    if part == "b":
        for s in (.3, .6, 1., 1.5):
            trial(f"two writing styles with different word rates, spread {s}", sty=s)
        for s in (.6, 1.):
            trial(f"five sections with different word rates, spread {s}", sec=s)
        for s in (.6, 1., 1.5):
            trial(f"styles spread {s}, chance worked out inside each style", sty=s, strat="style")
        trial("sections spread 1, chance worked out inside each page", sec=1., strat="page")
        trial("true word habit, chance worked out inside each page", order=3., strat="page")
    if part == "c":
        for r in (.01, .02, .04):
            trial(f"repeats the word before, {r}", repeat=r)
        trial("repeats 0.04, repeats left out of the score", repeat=.04, no_diag=True)
        for f in (.02, .05, .1):
            trial(f"writes a look-alike of the word before, {f}", family=f)
        for b in (3., 10.):
            trial(f"8 words like the line start and 8 the line end, {b} times", place=b)
        trial("the same at 10 times, chance worked out by place in the line", place=10., strat="place")
        for q in (.1, .3):
            trial(f"10 fixed pairs (a split word, or a favourite pair), {q}", glue=q)
    if part == "d":
        for s in (.6, 1.):
            trial(f"each leaf has its own word rates, spread {s}, pages dealt in turn", leaf=s)
            trial(f"each leaf has its own word rates, spread {s}, whole leaves dealt", leaf=s, how="leaf")
            trial(f"each page has its own word rates, spread {s}, pages dealt in turn", page=s)
    if part == "e":
        for name, kw in (("true word habit", dict(order=3.)), ("styles 1.5", dict(sty=1.5)), ("sections 1", dict(sec=1.)), ("repeats 0.04", dict(repeat=.04)),
                         ("look-alikes 0.1", dict(family=.1)), ("two-sign tie 0.6", dict(two_sign=.6)), ("fixed pairs 0.3", dict(glue=.3))):
            trial(name + ", one-way part only", n=4, way="one way", **kw)
    if part == "f":
        mix = dict(sty=1., sec=.6, repeat=.02, family=.05, two_sign=.3, glue=.1, leaf=.6)
        trial("all the habits at once, mild, no message", n=4, **mix)
        trial("the same, chance inside each page, repeats left out", n=4, strat="page", no_diag=True, **mix)
        trial("the same, one-way part only", n=4, way="one way", **mix)
        trial("the same, chance inside each page, repeats left out, one-way part", n=4, strat="page", no_diag=True, way="one way", **mix)
        trial("true word habit, chance inside each page, repeats left out, one-way part", n=4, strat="page", no_diag=True, way="one way", order=3.)
