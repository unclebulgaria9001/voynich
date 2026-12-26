"""NEIGHREP step 1: the book's own target values and the page bootstrap that sets the "matches" tolerance.
FIRST ("explore") HALF ONLY, Currier B. Run before any comparison text is made.

    python -I src/neighrep_book.py      -> results/neighrep_book.json

Reproduces FAVOURITES.md (1,000 within-page shuffles, favourites_plan seed "shuffle") and then resamples the 36 pages
with replacement (2,000 draws, seed 20261226) to get the 2.5% to 97.5% spread of each measure.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import favourites_run as fr
import neighrep_common as nc
from loader import glyphs

BOOT = 2000

meta = nc.book_meta()
t = fr.Text(meta, glyphs)
rng = np.random.default_rng(fr.SEEDS["shuffle"])
r, f, rep, near = nc.measures(t, t.tok)
pg = t.pg[1:]
P = t.P
rep_p = np.bincount(pg[rep], minlength=P).astype(float)
near_p = np.bincount(pg[near], minlength=P).astype(float)
adj_p = t.adj_pairs
sh_rep = np.zeros(P); sh_near = np.zeros(P)
tot_r = []
for d in range(1000):
    tok = fr.within_page(t, rng)
    rr, ff, srep, snear = nc.measures(t, tok)
    sh_rep += np.bincount(pg[srep], minlength=P); sh_near += np.bincount(pg[snear], minlength=P)
    tot_r.append(rr)
sh_rep /= 1000; sh_near /= 1000
published = fr.json.loads((nc.RESULTS / "favourites_book_B_explore.json").read_text(encoding="utf-8"))["order"]

b = np.random.default_rng(nc.SEED)
draws = {"raw_rate": [], "ratio": [], "near_rate": [], "near_ratio": []}
for _ in range(BOOT):
    k = b.integers(0, P, P)
    a = adj_p[k].sum()
    draws["raw_rate"].append(rep_p[k].sum() / a)
    draws["ratio"].append(rep_p[k].sum() / sh_rep[k].sum())
    draws["near_rate"].append(near_p[k].sum() / a)
    draws["near_ratio"].append(near_p[k].sum() / sh_near[k].sum())
out = {"half": "explore (first) only, Currier B, 36 pages",
       "book": {"raw_rate": float(r), "shuffle_rate": float(np.mean(tot_r)), "ratio": float(r / np.mean(tot_r)),
                "near_rate": float(f), "near_shuffle_rate": float(sh_near.sum() / adj_p.sum()),
                "near_ratio": float(near_p.sum() / sh_near.sum()), "repeats": int(rep.sum()),
                "pairs": int(t.adj.sum()), "words": int(t.N)},
       "published_FAVOURITES": {"B1": published["B1_repeat_prev"], "F2": published["F2_near_adjacent"]},
       "bootstrap": {"draws": BOOT, "seed": nc.SEED,
                     **{k: {"p2.5": float(np.percentile(v, 2.5)), "p97.5": float(np.percentile(v, 97.5)),
                            "median": float(np.median(v))} for k, v in draws.items()}},
       "bootstrap_draws": {k: [round(float(x), 6) for x in v] for k, v in draws.items()}}
nc.save(nc.RESULTS / "neighrep_book.json", out)
print({k: v for k, v in out["book"].items()})
print("published B1", published["B1_repeat_prev"]["observed"], published["B1_repeat_prev"]["ratio"],
      "F2", published["F2_near_adjacent"]["observed"], published["F2_near_adjacent"]["ratio"])
for k in draws:
    print(k, out["bootstrap"][k])
