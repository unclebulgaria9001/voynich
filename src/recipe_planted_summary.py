"""Recipe-label test: gather the planted-proof part files into results/recipe_planted.json.

    python -I src/recipe_planted_summary.py
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recipe_core as rc
from loader import ROOT

RESULTS = ROOT / "results"
CLAIM_CELL = {"A": "A", "B": "B", "C": "C", "D": "D"}


def main():
    cells = defaultdict(list)
    meta = {}
    for f in sorted(RESULTS.glob("recipe_planted_*_*.json")):
        if "_x" in f.stem:                         # design-stage files (match rule comparison), kept apart
            continue
        d = json.loads(f.read_text(encoding="utf-8"))
        key = f'{d["cell"]}_{d["strength"]}'
        cells[key].extend(d["cases"])
        meta[key] = {"rate": d["rate"], "shuffles": d["shuffles"], "match": d.get("match")}
    table = {}
    for key, cases in sorted(cells.items()):
        n = len(cases)
        table[key] = {
            "cases": n, **meta[key],
            "claim lead": {c: round(sum(x["lead"][c] for x in cases) / n, 3) for c in "ABCD"},
            "any claim lead": round(sum(any(x["lead"].values()) for x in cases) / n, 3),
            "test p<=0.05": {t: round(sum(1 for x in cases if x["p"][t] is not None and x["p"][t] <= 0.05) / n, 3)
                             for t in rc.TESTS},
            "test passes Holm": {t: round(sum(x["passes_holm"][t] for x in cases) / n, 3) for t in rc.TESTS},
        }
    power = {c: table.get(f"{CLAIM_CELL[c]}_strong", {}).get("claim lead", {}).get(c) for c in "ABCD"}
    out = {"cells": table,
           "power at the strong effect (claim's own plant)": power,
           "power gate": rc.POWER_GATE,
           "claims below the gate (cannot tell by rule)": [c for c, p in power.items() if p is None or p < rc.POWER_GATE],
           "false alarm (any claim called a lead, nothing planted)": table.get("null_none", {}).get("any claim lead"),
           "null cases": table.get("null_none", {}).get("cases")}
    (RESULTS / "recipe_planted.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(f'{"cell":16s} {"n":>4s}  ' + "  ".join(f"lead {c}" for c in "ABCD") + "  any")
    for key, t in table.items():
        print(f'{key:16s} {t["cases"]:4d}  ' + "  ".join(f'{t["claim lead"][c]:6.2f}' for c in "ABCD")
              + f'  {t["any claim lead"]:.3f}')
    print("power at strong:", power, "false alarm:", out["false alarm (any claim called a lead, nothing planted)"])


if __name__ == "__main__":
    main()
