"""FLAIR-PLAN.md family 1: quick power and false-alarm estimates on MADE-UP books only.

The made-up books copy the real structure (results/flair_plan_structure.json: paragraphs, pages, sheets, strata,
typed opener letter, body length). Body words are drawn from each style's pooled word list with random habits.
Drawn shapes are invented here, because the real ones have not been seen. No real paragraph is scored.

    python -I src/flair_power.py --reps 60
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT
from sheet_plant import FieldMaker, word_lists

STRUCT = ROOT / "results" / "flair_plan_structure.json"
OUT = ROOT / "results" / "flair_power.json"
SEED = 27122026
SIGMA = 0.9
MIN_BODY = 15
SHAPES = ["plain", "stretched", "doubled", "ornate", "not tall"]
MIX = {"even": [0.55, 0.17, 0.10, 0.18], "skewed": [0.80, 0.08, 0.04, 0.08]}
W = {"mild": (0.20, 0.20, 0.05, 0.05), "nasty": (0.15, 0.25, 0.15, 0.15)}   # habit shares: sheet, page, letter, first


def features(fm, words, top):
    """V x 63 matrix: for each word, its first sign, last sign and all signs over 20 common signs + the rest."""
    idx = {g: i for i, g in enumerate(top)}
    M = np.zeros((len(words), 63))
    for i, w in enumerate(words):
        M[i, idx.get(w[0], 20)] += 1
        M[i, 21 + idx.get(w[-1], 20)] += 1
        for g in w:
            M[i, 42 + idx.get(g, 20)] += 1
    return M


def draw_shapes(paras, mix, rng, tied):
    """Invented shapes. tied=True: shape leans on the sheet, on being first on the page, on length and on letter."""
    base = np.array(MIX[mix])
    sheet_lean = {}
    out = []
    for q in paras:
        if q["letter"] == "other":
            out.append(4)
            continue
        p = base.copy()
        if tied:
            lean = sheet_lean.setdefault(q["sheet"], rng.dirichlet(base * 6))
            lean2 = sheet_lean.setdefault(q["page"], rng.dirichlet(base * 6))
            p = 0.4 * p + 0.3 * lean + 0.3 * lean2
            if q["n"] == 1:
                p[3] *= 3.0
            if q["body_words"] > 40:
                p[1] *= 2.0
            if q["letter"] in ("p", "f"):
                p[2] *= 2.0
        out.append(int(rng.choice(4, p=p / p.sum())))
    return np.array(out)


def make_book(paras, shapes, lists, makers, feats, rho_shape, swap, rng, world="mild"):
    """Made-up body sign counts for every paragraph: n x 63."""
    X = np.zeros((len(paras), 63))
    W_SHEET, W_PAGE, W_LETTER, W_FIRST = W[world]
    for style in ("A", "B"):
        mine = [i for i, q in enumerate(paras) if q["style"] == style]
        if not mine:
            continue
        fm, (words, f), M = makers[style], lists[style], feats[style]
        D = fm.dims()
        z = {}

        def field(key):
            if key not in z:
                z[key] = rng.standard_normal(D)
            return z[key]
        logf = np.log(f)
        own_w = 1.0 - W_SHEET - W_PAGE - W_LETTER - W_FIRST - rho_shape
        for i in mine:
            q = paras[i]
            h = (np.sqrt(own_w) * rng.standard_normal(D) + np.sqrt(W_SHEET) * field(("s", q["sheet"]))
                 + np.sqrt(W_PAGE) * field(("p", q["page"])) + np.sqrt(W_LETTER) * field(("l", q["stratum"], q["letter"]))
                 + np.sqrt(W_FIRST) * field(("f", q["stratum"], q["n"] == 1)))
            if rho_shape:
                h = h + np.sqrt(rho_shape) * field(("g", q["stratum"], int(shapes[i])))
            lp = logf + SIGMA * fm.to_words(h)
            p = np.exp(lp - lp.max())
            c = rng.multinomial(q["body_words"], p / p.sum())
            x = c @ M
            if swap and shapes[i] in (1, 2, 3):
                a, b = swap[style][shapes[i] - 1]            # one pair of common signs trades places
                for off in (0, 21, 42):
                    x[[off + a, off + b]] = x[[off + b, off + a]]
            X[i] = x
    return X


def prepare(X, paras, cell_keys, extra):
    """Shares with the cell mean (and any extra yes/no columns) taken out by least squares; each of the three
    blocks scaled by its own spread. Uses no shape."""
    S = np.concatenate([X[:, o:o + 21] / np.maximum(X[:, o:o + 21].sum(1, keepdims=True), 1) for o in (0, 21, 42)], 1)
    cells = {}
    for i, k in enumerate(cell_keys):
        cells.setdefault(k, []).append(i)
    cols = {}
    for keys in [cell_keys] + extra:
        for i, k in enumerate(keys):
            cols.setdefault(k, len(cols))
    A = np.zeros((len(paras), len(cols)))
    for keys in [cell_keys] + extra:
        for i, k in enumerate(keys):
            A[i, cols[k]] = 1.0
    Dv = S - A @ np.linalg.lstsq(A, S, rcond=None)[0]
    live = [np.array(ii) for ii in cells.values() if len(ii) > 1]
    keep = np.zeros(len(paras), bool)
    for ii in live:
        keep[ii] = True
    Dv[~keep] = 0.0
    for o in (0, 21, 42):
        rms = np.sqrt((Dv[:, o:o + 21] ** 2).sum() / max(1, keep.sum()))
        Dv[:, o:o + 21] /= rms if rms > 0 else 1.0
    return Dv, live


def statistic(grams, groups, lab):
    """Mean likeness of same-shape pairs minus mean likeness of different-shape pairs, inside each stratum."""
    same_sum = same_n = all_sum = all_n = 0.0
    for G, ii in zip(grams, groups):
        H = np.eye(5)[lab[ii]]
        n = len(ii)
        same_sum += np.einsum("ig,ij,jg->", H, G, H) - np.trace(G)
        cnt = H.sum(0)
        same_n += (cnt * (cnt - 1)).sum()
        all_sum += G.sum() - np.trace(G)
        all_n += n * (n - 1)
    diff_n = all_n - same_n
    if same_n == 0 or diff_n == 0:
        return 0.0
    return same_sum / same_n - (all_sum - same_sum) / diff_n


def test(X, paras, shapes, cellmode, shuffles, rng):
    let = [("L", q["stratum"], q["letter"]) for q in paras]
    fst = [("F", q["stratum"], q["n"] == 1) for q in paras]
    if cellmode == "sheet_letter":
        keys, extra = [(q["stratum"], q["sheet"], q["letter"]) for q in paras], []
    elif cellmode == "sheet_letter_first":
        keys, extra = [(q["stratum"], q["sheet"], q["letter"], q["n"] == 1) for q in paras], []
    elif cellmode == "page_letter":
        keys, extra = [(q["page"], q["letter"]) for q in paras], [fst]
    else:                                                   # "page": letter and position taken out by fitting
        keys, extra = [(q["page"],) for q in paras], [let, fst]
    Dv, cells = prepare(X, paras, keys, extra)
    live = np.array(sorted(i for c in cells for i in c))
    strata = {}
    for i in live:
        strata.setdefault(paras[i]["stratum"], []).append(i)
    groups = [np.array(v) for v in strata.values() if len(v) > 2]
    grams = [Dv[ii] @ Dv[ii].T for ii in groups]
    obs = statistic(grams, groups, shapes)
    ge = 0
    lab = shapes.copy()
    for _ in range(shuffles):
        for c in cells:
            lab[c] = shapes[rng.permutation(c)]
        ge += statistic(grams, groups, lab) >= obs
    mixed = sum(len(c) for c in cells if len(set(shapes[c])) > 1)
    return (1 + ge) / (1 + shuffles), mixed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reps", type=int, default=60)
    ap.add_argument("--shuffles", type=int, default=199)
    ap.add_argument("--only", default="")
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    paras_all = [q for q in json.loads(STRUCT.read_text(encoding="utf-8"))["paragraphs"]
                 if q["body_words"] >= MIN_BODY and q["style"] in ("A", "B")]
    lists = word_lists()
    makers = {s: FieldMaker(lists[s][0]) for s in lists}
    orders = json.loads((ROOT / "data/salt/salt_structure.json").read_text(encoding="utf-8"))["orders"]
    feats = {s: features(makers[s], lists[s][0], orders[s]["freq"]) for s in lists}
    cells_plan = [
        # name, mix, world, rho of the shape habit, swap, cell, share kept
        ("no effect, nasty, cell sheet+letter", "even", "nasty", 0.0, False, "sheet_letter", 0.75),
        ("no effect, nasty, cell sheet+letter+first", "even", "nasty", 0.0, False, "sheet_letter_first", 0.75),
        ("no effect, nasty, cell page+letter", "even", "nasty", 0.0, False, "page_letter", 0.75),
        ("no effect, nasty, cell page", "even", "nasty", 0.0, False, "page", 0.75),
        ("no effect, nasty, skewed, cell page", "skewed", "nasty", 0.0, False, "page", 0.75),
        ("no effect, mild, cell page", "even", "mild", 0.0, False, "page", 0.75),
        ("shape habit 0.10, even, cell page", "even", "mild", 0.10, False, "page", 0.75),
        ("shape habit 0.10, even, cell page+letter", "even", "mild", 0.10, False, "page_letter", 0.75),
        ("shape habit 0.20, even, cell page", "even", "mild", 0.20, False, "page", 0.75),
        ("shape habit 0.20, even, cell page+letter", "even", "mild", 0.20, False, "page_letter", 0.75),
        ("shape habit 0.20, skewed, cell page", "skewed", "mild", 0.20, False, "page", 0.75),
        ("shape habit 0.40, skewed, cell page", "skewed", "mild", 0.40, False, "page", 0.75),
        ("shape habit 0.20, even, half kept, cell page", "even", "mild", 0.20, False, "page", 0.50),
        ("two common signs trade places, even, cell page", "even", "mild", 0.0, True, "page", 0.75),
        ("two common signs trade places, skewed, cell page", "skewed", "mild", 0.0, True, "page", 0.75),
    ]
    if a.only:
        cells_plan = [c for i, c in enumerate(cells_plan) if str(i) in a.only.split(",")]
    out = {"what": "made-up books only; invented shapes; see FLAIR-PLAN.md", "reps": a.reps, "shuffles": a.shuffles,
           "paragraphs with body of 15+ words": len(paras_all), "cells": []}
    t0 = time.time()
    for ci, (name, mix, world, rho, swap, cellmode, kept) in enumerate(cells_plan):
        ps, mixed = [], []
        for rep in range(a.reps):
            rng = np.random.default_rng([SEED, sum(map(ord, name)), rep])
            keep = rng.random(len(paras_all)) < kept            # stands for pages and paragraphs lost to matching
            paras = [q for q, k in zip(paras_all, keep) if k]
            shapes = draw_shapes(paras, mix, rng, True)
            sw = None
            if swap:
                sw = {s: [tuple(rng.choice(6, 2, replace=False)) for _ in range(3)] for s in ("A", "B")}
            X = make_book(paras, shapes, lists, makers, feats, rho, sw, rng, world)
            seen = shapes.copy()                                 # 5 in 100 agreed labels are still wrong
            wrong = (rng.random(len(seen)) < 0.05) & (seen < 4)
            seen[wrong] = rng.integers(0, 4, wrong.sum())
            p, m = test(X, paras, seen, cellmode, a.shuffles, rng)
            ps.append(p)
            mixed.append(m)
        ps = np.array(ps)
        row = {"cell": name, "p<=0.05": float((ps <= 0.05).mean()), "p<=0.01": float((ps <= 0.01).mean()),
               "paragraphs in mixed cells, mean": float(np.mean(mixed))}
        out["cells"].append(row)
        print(row, round(time.time() - t0), "s", flush=True)
        OUT.with_name(f"flair_power{a.tag}.json").write_text(json.dumps(out, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
