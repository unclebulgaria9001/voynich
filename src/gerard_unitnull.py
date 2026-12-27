"""Gerard proving ground: claim A re-scored with a chance test that moves whole texts, not single labels.

Why (added after the run, see GERARD-PROOF.md and results/gerard_check_vii.json): the recipe test deals label words
one by one among units. When the same label word repeats inside a unit (37% of rule-L1 labels repeat a word already
on their printed page), the labels really move together, so that chance test is too narrow: with the text shuffled
(a true nothing) 3 runs in 10 gave p at or under 0.05. Here the statistic is the same (share of labels found, exact
word, in their own unit's text), but the chance test hands each unit another unit's text:
  A_chap: chapter texts moved among the labelled chapters; A_row: chapter texts moved among the chapters of the same
  block; A_page: page texts moved among the labelled printed pages. 999 moves. Found if p <= 0.05 / 7.

Run:  cd C:/projects/voynich && python -I src/gerard_unitnull.py
Writes results/gerard_unitnull.json.
"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import gerard_core as gc     # noqa: E402

N = 999


def score(units, groups, rng):
    """units: list of (label words, text words). groups: list of index lists inside which texts are moved."""
    types = sorted({w for labs, _t in units for w in labs})
    tid = {w: k for k, w in enumerate(types)}
    sets = [set(t) for _l, t in units]
    H = np.array([[w in v for v in sets] for w in types], dtype=bool) if types else np.zeros((0, len(units)), bool)
    ty = np.array([tid[w] for labs, _t in units for w in labs])
    slot = np.array([u for u, (labs, _t) in enumerate(units) for _ in labs])
    obs = H[ty, slot].mean()
    null = np.empty(N)
    for s in range(N):
        perm = np.arange(len(units))
        for g in groups:
            g = np.asarray(g)
            perm[g] = g[rng.permutation(len(g))]
        null[s] = H[ty, perm[slot]].mean()
    p = float((1 + np.sum(null >= obs - 1e-12)) / (1 + N))
    return {"observed": round(float(obs), 4), "null_mean": round(float(null.mean()), 4), "p": round(p, 4),
            "found": bool(p <= 0.05 / 7)}


def main():
    book = gc.Herbal()
    out = {}
    for step in gc.STEPS:
        deg = gc.Degrader(book, step)
        out[step] = {}
        for rule in gc.RULES:
            ct, pt, labels = deg.build(rule)
            rng = np.random.default_rng([gc.SEED, 50, gc.STEPS.index(step), gc.RULES.index(rule)])
            by_ch, by_pg = {}, {}
            for i, _j, p, w in labels:
                by_ch.setdefault(i, []).append(w)
                by_pg.setdefault(p, []).append(w)
            chs = [i for i in sorted(by_ch) if ct[i]]
            a_chap = score([(by_ch[i], ct[i]) for i in chs], [list(range(len(chs)))], rng)
            units, groups = [], []
            for blk in book.blocks:
                groups.append(list(range(len(units), len(units) + len(blk))))
                units += [(by_ch.get(i, []), ct[i]) for i in blk]
            a_row = score(units, groups, rng)
            pgs = [p for p in sorted(by_pg) if pt.get(p)]
            a_page = score([(by_pg[p], pt[p]) for p in pgs], [list(range(len(pgs)))], rng)
            out[step][rule] = {"A_chap": a_chap, "A_row": a_row, "A_page": a_page}
        print(step, {r: {k: (v["observed"], v["null_mean"], v["p"]) for k, v in d.items()}
                     for r, d in out[step].items()}, flush=True)
    (ROOT / "results" / "gerard_unitnull.json").write_text(json.dumps(out, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
