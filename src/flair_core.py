"""FLAIR-PLAN.md steps 3 and 4: the statistics, in one place, so the proof on made-up books (src/flair_proof.py) and the
one-time real run (src/flair_real.py) use exactly the same code. Nothing here opens the typed text.

Family 1 (letters): letters_test(). Family 2 (single signs): r1(), r2(), pairs_test() for R3 and R4.
"""
import json
import sys
from math import comb
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from flair_power import MIN_BODY, SHAPES, prepare  # the plan's own fitting step and constants, unchanged

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / "results"
SEED = 27122026
RING = 17
TOL = 1e-9
RARE_PLACES = [5, 6, 10, 13, 14, 16, 17]     # ring places whose typed sign, in all four copies, is not among the book's
#                                              20 commonest signs; counted from the typed text without 57v and 66r and
#                                              re-counted and checked by rare_places() in flair_proof.py / flair_real.py
FLOOR = 0.01


def read(name):
    return json.loads((RES / name).read_text(encoding="utf-8"))


def marks():
    """Used paragraphs (structure + agreed shape) and the column's rows, from the merged file."""
    m = read("flair_merged.json")
    info = {(q["page"], q["n"]): q for q in read("flair_plan_structure.json")["paragraphs"]}
    paras, shapes = [], []
    for r in m["letters"]["paragraphs"]:
        if r["used"]:
            q = info[r["page"], r["n"]]
            assert q["body_words"] >= MIN_BODY and q["style"] in ("A", "B")
            paras.append(q)
            shapes.append(SHAPES.index(r["shape"]))
    return paras, np.array(shapes), m["signs"]["column"]


# ---------------------------------------------------------------------------------------------- family 1
def _permute(shapes, cells, k, rng):
    lab = np.repeat(shapes[None, :], k, 0)
    for c in cells:
        if len(set(shapes[c])) > 1:
            lab[:, c] = rng.permuted(lab[:, c], axis=1)
    return lab


def _numbers(grams, groups, lab):
    """The plan's number for each row of lab: mean likeness of same-shape pairs minus that of different-shape pairs."""
    k = len(lab)
    same_sum, same_n, all_sum, all_n = np.zeros(k), np.zeros(k), 0.0, 0.0
    for G, ii in zip(grams, groups):
        L = lab[:, ii]
        for s in range(5):
            H = (L == s).astype(float)
            c = H.sum(1)
            same_sum += ((H @ G) * H).sum(1) - H @ np.diag(G)
            same_n += c * (c - 1)
        n = len(ii)
        all_sum += G.sum() - np.trace(G)
        all_n += n * (n - 1)
    diff_n = all_n - same_n
    ok = (same_n > 0) & (diff_n > 0)
    out = np.zeros(k)
    out[ok] = same_sum[ok] / same_n[ok] - (all_sum - same_sum[ok]) / diff_n[ok]
    return out


def _setup(X, paras, by_letter):
    let = [("L", q["stratum"], q["letter"]) for q in paras]
    fst = [("F", q["stratum"], q["n"] == 1) for q in paras]
    if by_letter:                                    # the plan's power table used this re-fitted form for the guard
        Dv, cells = prepare(X, paras, [(q["page"], q["letter"]) for q in paras], [fst])
    else:
        Dv, cells = prepare(X, paras, [(q["page"],) for q in paras], [let, fst])
    strata = {}
    for i in sorted(i for c in cells for i in c):
        strata.setdefault(paras[i]["stratum"], []).append(i)
    groups = [np.array(v) for v in strata.values() if len(v) > 2]
    return Dv, cells, groups, [Dv[g] @ Dv[g].T for g in groups]


def _p(grams, groups, shapes, cells, shuffles, rng):
    obs = _numbers(grams, groups, shapes[None, :])[0]
    ge = done = 0
    while done < shuffles:
        k = min(500, shuffles - done)
        ge += int((_numbers(grams, groups, _permute(shapes, cells, k, rng)) >= obs - TOL).sum())
        done += k
    return float(obs), (1 + ge) / (1 + shuffles)


def letters_test(X, paras, shapes, shuffles, rng, refit=False):
    Dv, cells, groups, grams = _setup(X, paras, False)
    obs, p_page = _p(grams, groups, shapes, cells, shuffles, rng)
    fine = {}
    for i in sorted(i for c in cells for i in c):
        fine.setdefault((paras[i]["page"], paras[i]["letter"]), []).append(i)
    fine = [np.array(v) for v in fine.values() if len(v) > 1]
    _, p_letter = _p(grams, groups, shapes, fine, shuffles, rng)
    # how much of the number comes from pairs on different pages (it is a sum over pairs, so it splits exactly)
    same_n = diff_n = 0
    parts = []
    page = np.array([hash_page(q["page"]) for q in paras])
    for G, ii in zip(grams, groups):
        s = shapes[ii][:, None] == shapes[ii][None, :]
        off = ~np.eye(len(ii), dtype=bool)
        near = page[ii][:, None] == page[ii][None, :]
        same_n += int((s & off).sum())
        diff_n += int((~s).sum())
        parts.append((G, s, off, near))
    across = within = 0.0
    n_near = 0
    for G, s, off, near in parts:
        w = np.where(s, 1 / max(same_n, 1), -1 / max(diff_n, 1)) * off
        within += float((G * w * near).sum())
        across += float((G * w * ~near).sum())
        n_near += int((near & off).sum())
    out = {"number": obs, "p page shuffle": p_page, "p same-letter shuffle": p_letter,
           "part from pairs on different pages": across, "part from pairs on one page": within,
           "share from pairs on different pages": across / obs if abs(obs) > 1e-12 else None,
           "share of pairs that are on different pages": 1 - n_near / (same_n + diff_n),
           "paragraphs in the pairs": int(sum(len(g) for g in groups)),
           "paragraphs that can move, page shuffle": int(sum(len(c) for c in cells if len(set(shapes[c])) > 1)),
           "paragraphs that can move, same-letter shuffle": int(sum(len(c) for c in fine if len(set(shapes[c])) > 1))}
    if refit:
        _, c2, g2, gr2 = _setup(X, paras, True)
        out["p same-letter shuffle, re-fitted form"] = _p(gr2, g2, shapes, c2, shuffles, rng)[1]
    return out


_PAGES = {}


def hash_page(name):
    return _PAGES.setdefault(name, len(_PAGES))


def count_signs(words, top):
    """One body or line as 63 counts: first signs, last signs, all signs, each over 20 common signs and the rest."""
    idx = {g: i for i, g in enumerate(top)}
    x = np.zeros(63)
    for w in words:
        x[idx.get(w[0], 20)] += 1
        x[21 + idx.get(w[-1], 20)] += 1
        for g in w:
            x[42 + idx.get(g, 20)] += 1
    return x


# ---------------------------------------------------------------------------------------------- family 2
def tail(n, k, r):
    return sum(comb(n, j) * r ** j * (1 - r) ** (n - j) for j in range(k, n + 1))


def r1(places, used, rate, rare=RARE_PLACES):
    """places: ring places of each sign ([] = not a ring shape). Only signs both lookers place alike are counted."""
    n = int(sum(used))
    k = sum(1 for p, u in zip(places, used) if u and p and set(p) <= set(rare))
    r = max(rate, FLOOR)
    return {"signs": n, "rare ring shapes": k, "chance rate": r, "p": tail(n, k, r)}


def next_door(places):
    n = len(places)
    A = np.zeros((n, n), dtype=int)
    for i in range(n):
        for j in range(n):
            if places[i] and places[j]:
                A[i, j] = min(min((x - y) % RING, (y - x) % RING) for x in places[i] for y in places[j]) == 1
    return A


def r2(places, shuffles, rng):
    """Neighbours in the column that are next-door on the ring. A sign the lookers place differently is [] (never
    next-door to anything) but keeps its place in the column and is shuffled with the rest."""
    A = next_door(places)
    n = len(places)
    obs = int(A[np.arange(n - 1), np.arange(1, n)].sum())
    P = rng.permuted(np.repeat(np.arange(n)[None, :], shuffles, 0), axis=1)
    null = A[P[:, :-1], P[:, 1:]].sum(1)
    return {"next-door neighbours": obs, "neighbour pairs": n - 1, "shuffled mean": float(null.mean()),
            "p": (1 + int((null >= obs).sum())) / (1 + shuffles)}


def same_diff(a, b):
    """Pairs both lookers call the same shape, and pairs both call different. Anything else is left out."""
    a, b = np.array(a), np.array(b)
    sa, sb = a[:, None] == a[None, :], b[:, None] == b[None, :]
    off = ~np.eye(len(a), dtype=bool)
    return sa & sb & off, ~sa & ~sb & off


def pairs_test(G, a, b, shuffles, rng):
    """Mean of G over same-sign pairs minus mean over different-sign pairs; signs shuffled among the lines."""
    S, D = same_diff(a, b)
    ns, nd = S.sum(), D.sum()
    W = S / ns - D / nd
    obs = float((G * W).sum())
    n = len(G)
    ge, done = 0, 0
    while done < shuffles:
        k = min(1000, shuffles - done)
        P = rng.permuted(np.repeat(np.arange(n)[None, :], k, 0), axis=1)
        ge += int(((W[P[:, :, None], P[:, None, :]] * G).sum((1, 2)) >= obs - TOL).sum())
        done += k
    return {"number": obs, "same pairs": int(ns // 2), "different pairs": int(nd // 2), "p": (1 + ge) / (1 + shuffles)}


def line_likeness(X):
    """R3: family 1's likeness on lines of one page: shares, page average out, each set scaled by its own spread."""
    S = np.concatenate([X[:, o:o + 21] / np.maximum(X[:, o:o + 21].sum(1, keepdims=True), 1) for o in (0, 21, 42)], 1)
    D = S - S.mean(0)
    for o in (0, 21, 42):
        rms = np.sqrt((D[:, o:o + 21] ** 2).sum() / len(D))
        D[:, o:o + 21] /= rms if rms > 0 else 1.0
    return D @ D.T


def first_same(first):
    f = np.array(first)
    return (f[:, None] == f[None, :]).astype(float)


def line_rows(column):
    """The signs used for R3 and R4: agreed on the ring and beside the same line for both lookers."""
    return [r for r in column if r["used"] and r["line"] is not None]


def rare_places(pages, glyphs):
    """From the typed text without folios 57v and 66r: the book rate of the ring's rare shapes, and which places are rare.
    The typed ring and the lookers' ring share the one shape that comes twice (places 4 and 12), so they line up one way."""
    from collections import Counter
    c, alone = Counter(), Counter()
    for p in pages:
        if p.name in ("f57v", "f66r"):
            continue
        for l in p.lines:
            for w in l.words:
                g = glyphs(w)
                c.update(g)
                if len(g) == 1:
                    alone.update(g)
    top = {g for g, _ in sorted(c.items(), key=lambda t: (-t[1], t[0]))[:20]}
    ring = next(l for p in pages if p.name == "f57v" for l in p.lines if len(l.words) == 4 * RING).words
    copies = [ring[i:i + RING] for i in range(0, 4 * RING, RING)]
    assert all([i + 1 for i in range(RING) if cp.count(cp[i]) > 1] == [4, 12] for cp in copies)
    signs = [{glyphs(cp[i])[0] for cp in copies} for i in range(RING)]
    places = [i + 1 for i in range(RING) if not signs[i] & top]
    rare = set().union(*(signs[i - 1] for i in places))
    return {"places": places, "rate in the book": sum(c[g] for g in rare) / sum(c.values()), "signs counted": sum(c.values()),
            "rate among signs standing alone": sum(alone[g] for g in rare) / sum(alone.values()),
            "signs standing alone": sum(alone.values())}
