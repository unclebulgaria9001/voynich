"""Gerard proving ground: second look at a surprise. Under step vii (text shuffled, a true nothing), the page form of
claim A with rule L3 passed. Is that one unlucky shuffle, or does the chance test run too small p values when the
same label word repeats on one unit (labels moving together in the book, but one by one in the shuffle)?

Run:  cd C:/projects/voynich && python -I src/gerard_check_vii.py
Ten different text shuffles (seeds 1 to 10), 500 label shuffles each, for A_chap and A_page under rules L1 and L3.
Writes results/gerard_check_vii.json.
"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import gerard_core as gc     # noqa: E402

book = gc.Herbal()
out = {}
for rule in ("L1", "L3"):
    res = {"A_chap": [], "A_page": []}
    for seed in range(1, 11):
        ct, pt, labels = gc.Degrader(book, "vii", seed=seed).build(rule)
        chap, _rows, pages, _b = gc.recipe_books(book, ct, pt, labels, np.random.default_rng(seed))
        rng = np.random.default_rng([seed, 99])
        res["A_chap"].append(round(gc.test_A_typed(chap, 500, rng)["p"], 4))
        res["A_page"].append(round(gc.test_A_typed(pages, 500, rng)["p"], 4))
    res["share of p at or under 0.05"] = {k: sum(p <= 0.05 for p in v) / len(v) for k, v in res.items()}
    # how much do label words repeat inside one unit?
    by_pg = {}
    for _i, _j, p, w in labels:
        by_pg.setdefault(p, []).append(w)
    rep = sum(len(v) - len(set(v)) for v in by_pg.values()) / sum(len(v) for v in by_pg.values())
    res["share of label words that repeat a word already on the same printed page"] = round(rep, 3)
    out[rule] = res
    print(rule, res, flush=True)
(ROOT / "results" / "gerard_check_vii.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
