"""Word-shape sheet test (SHAPE-PLAN.md): how big is the PUBLISHED sign effect, in made-up-book terms?

Made-up books only. For each kind and strength this prints, in the sheet test's own C1 layout, what the sheet test
published for the real book (SHEET-RESULT.md): the sign value, how many chance-spreads it stands above chance, and
the raw same-sheet-minus-other difference of each sign measure. Published: value 0.378, 3.97 chance-spreads,
start +0.021, end +0.016, signs +0.013, vocab +0.001. Nothing here touches a real page's shapes or signs.

    python -I src/shape_size.py
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import shape_core as hc
import shape_plant as hp
import sheet_core as sc
import sheet_plant as sp
from loader import ROOT

PUBLISHED = {"value": 0.378, "chance-spreads": 3.97, "start": 0.0213, "end": 0.0162, "signs": 0.0129,
             "vocab": 0.0014}
# (kind, strength, habit strength sigma of the leaves). The sheet test used sigma 0.9; the lines with a smaller
# sigma keep the SHARED part the same size as (0.3, 0.9) and make each leaf's own part quieter.
GRID = [("habit", 0.3, 0.9), ("habit", 0.4, 0.9), ("habit", 0.5, 0.9),
        ("habit", 0.4, 0.78), ("habit", 0.45, 0.735), ("habit", 0.5, 0.7),
        ("habitsign", 0.3, 0.9), ("habitsign", 0.4, 0.9), ("habitsign", 0.5, 0.9),
        ("habitsign", 0.4, 0.78), ("habitsign", 0.45, 0.735), ("habitsign", 0.5, 0.7), ("habitsign", 0.6, 0.64),
        ("four", 1.0, 0.9), ("four", 1.5, 0.9), ("form", 1.5, 0.9), ("look", 1.0, 0.9),
        ("swap2", 0.25, 0.9), ("swap2", 0.5, 0.9), ("swaplook", 0.5, 0.9), ("swaplook", 1.0, 0.9),
        ("swapfull", 0.0, 0.9)]
REPS = 60
SEED = 53270000


def main():
    struct = json.loads(hp.STRUCT.read_text(encoding="utf-8"))
    design = sc.build_design(struct["leaves"])
    by = {l["leaf"]: l for l in struct["leaves"]}
    lists = sp.word_lists()
    makers = {s: sp.FieldMaker(lists[s][0]) for s in lists}
    common = hp.common_signs(lists)
    tester = sc.Tester(design)
    pairs = [tuple(p) for p in design["within-block pairs"]]
    look = {p: i for i, p in enumerate(pairs)}
    rows = []
    for gi, (kind, x, sigma) in enumerate(GRID):
        acc = {k: [] for k in ("value", "chance-spreads", "shape chance-spreads", "start", "end", "signs", "vocab")}
        for rep in range(REPS):
            seed = SEED + 7919 * rep + 104729 * gi
            rng = np.random.default_rng(seed)
            book = hp.make_book(kind, x, 0.0, design, by, lists, makers, common, rng, sigma)
            mats, raw = hc.Book(book, design, seed + 1).matrices({"sign": hc.SIGN_MEASURES,
                                                                  "shape value": hc.SHAPE_MEASURES})
            res = hc.c1_tests(tester, mats, 300, seed + 2)
            acc["value"].append(res["sign"]["observed"])
            acc["chance-spreads"].append(res["sign"]["observed"] / res["sign"]["null_sd"])
            acc["shape chance-spreads"].append(res["shape value"]["observed"] / res["shape value"]["null_sd"])
            for m in hc.SIGN_MEASURES:
                d = []
                for c in design["C1 pairs"]:
                    a, b = c["pair"]
                    d.append(raw[m][look[(a, b)]] - np.mean([raw[m][look[tuple(o)]] for o in c["others"]]))
                acc[m].append(np.mean(d))
        row = {"kind": kind, "strength": x, "sigma": sigma, **{k: round(float(np.median(v)), 4) for k, v in acc.items()}}
        rows.append(row)
        print(row)
    out = {"what": "size of the sign effect in made-up books, to set the reference strength (no real page used)",
           "published (SHEET-RESULT.md)": PUBLISHED, "reps": REPS, "medians": rows}
    (ROOT / "results/shape_size.json").write_text(json.dumps(out, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
