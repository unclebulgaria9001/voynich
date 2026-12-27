"""Word-shape sheet test (SHAPE-PLAN.md): gather the confirm-stage part files into results/shape_planted.json and
apply the fixed rule: the wrong conclusion at most 5% in every gate kind, the right one at least 60%.

Made-up books only. Marks come from src/shape_core.py (P_HIGH, P_LOW).

    python -I src/shape_planted_summary.py
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import shape_core as hc
from loader import ROOT

RESULTS = ROOT / "results"
# (kind, x, y, sigma) -> (plain name, group, the right conclusion, the wrong conclusion, counted in the rule?)
HI, LO = "more than a swap", "no shape effect"
CELLS = [
    (("null", 0, 0, 0.9), "No sheet effect", "nothing shared", LO, HI, True),
    (("null", 0, 0, 0.7), "No sheet effect, quieter leaves", "nothing shared", LO, HI, True),
    (("swap2", 0.25, 0, 0.9), "Small swap: a quarter of the sheets trade two common signs", "swap", LO, HI, True),
    (("swap2", 0.25, 0, 0.7), "The same, quieter leaves", "swap", LO, HI, True),
    (("swaplook", 1, 0, 0.9), "Small swap of look-alike signs on every sheet", "swap", LO, HI, True),
    (("swapfull", 0, 0, 0.9), "Full swap: every sheet its own mixed alphabet", "swap", LO, HI, True),
    (("habitsign", 0.5, 0, 0.7), "Habit in signs only, at the reference size", "habit", HI, LO, True),
    (("habit", 0.45, 0, 0.735), "General habit (signs and words), at the reference size", "habit", HI, LO, True),
    (("both", 0.25, 0.45, 0.735), "Both: reference habit and a small swap on a quarter of the sheets", "both", HI, LO,
     True),
    (("both", 0.12, 0.25, 0.8), "Both at about half size each", "outside the rule", HI, LO, False),
    (("habit", 0.3, 0, 0.9), "General habit at the sheet test's own 'medium'", "outside the rule", HI, LO, False),
    (("habitsign", 0.3, 0, 0.9), "Habit in signs only at the sheet test's 'medium'", "outside the rule", HI, LO, False),
    (("four", 1.5, 0, 0.9), "Habit in the four known spelling choices only", "outside the rule", HI, LO, False),
    (("look", 1, 0, 0.9), "Preference between look-alike signs only (swap-like by nature)", "outside the rule", LO,
     HI, False),
]


def main():
    table, ok = [], True
    for (kind, x, y, sigma), name, group, right, wrong, gate in CELLS:
        rows = []
        for f in sorted(RESULTS.glob(f"shape_planted_confirm_{kind}_{x:g}_{y:g}_{sigma:g}_*.json")):
            d = json.loads(f.read_text(encoding="utf-8"))
            assert d["shape value"] == hc.SHAPE_VALUE and d["shuffles"] == 1000
            rows += d["rows"]
        assert len({r["rep"] for r in rows}) == len(rows) >= 100, (kind, len(rows))
        p = np.array([r["p"]["shape value"] for r in rows])
        calls = [hc.read_rule(v) for v in p]
        rate = {c: float(np.mean([k == c for k in calls])) for c in (HI, LO, "cannot tell")}
        zs = np.array([r["obs"]["sign"] / r["sd"]["sign"] for r in rows])
        zh = np.array([r["obs"]["shape value"] / r["sd"]["shape value"] for r in rows])
        row = {"kind": kind, "x": x, "y": y, "sigma": sigma, "name": name, "group": group, "books": len(rows),
               "sign value, median": round(float(np.median([r["obs"]["sign"] for r in rows])), 3),
               "sign chance-spreads, median": round(float(np.median(zs)), 2),
               "shape chance-spreads, median": round(float(np.median(zh)), 2),
               "ratio shape/sign chance-spreads, 5th 50th 95th": [round(float(v), 2) for v in
                                                                   np.percentile(zh / np.maximum(zs, 0.5), [5, 50, 95])],
               "shape chance-spreads, 5th 50th 95th": [round(float(v), 2) for v in np.percentile(zh, [5, 50, 95])],
               "rates": {k: round(v, 3) for k, v in rate.items()},
               "right conclusion": right, "right rate": round(rate[right], 3),
               "wrong conclusion": wrong, "wrong rate": round(rate[wrong], 3), "counted in the rule": gate}
        if gate:
            row["meets the rule"] = bool(rate[wrong] <= 0.05 and rate[right] >= 0.60)
            ok = ok and row["meets the rule"]
        table.append(row)
        print(f"{name[:62]:62s} n={len(rows):4d} sign {row['sign chance-spreads, median']:5.2f} "
              f"shape {row['shape chance-spreads, median']:5.2f}  more-than-swap {rate[HI]:.3f}  "
              f"no-shape {rate[LO]:.3f}  cannot-tell {rate['cannot tell']:.3f}  "
              f"{'' if not gate else ('OK' if row['meets the rule'] else 'FAILS')}")
    out = {"what": "word-shape sheet test, planted proof on made-up books (confirm stage)",
           "shape value": hc.SHAPE_VALUE, "measures": hc.SHAPE_MEASURES,
           "marks": {"P_HIGH": hc.P_HIGH, "P_LOW": hc.P_LOW}, "shuffles per book": 1000,
           "rule": "wrong conclusion at most 5% and right conclusion at least 60% in every kind counted in the rule",
           "passes the rule": bool(ok), "cells": table}
    (RESULTS / "shape_planted.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("passes the rule:", ok)


if __name__ == "__main__":
    main()
