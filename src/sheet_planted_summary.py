"""Sheet test: gather the planted-proof part files into results/sheet_planted.json (fake data only).

    python -I src/sheet_planted_summary.py
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sheet_core as sc
from loader import ROOT

RESULTS = ROOT / "results"


def main():
    cells = defaultdict(list)
    meta = {}
    for f in sorted(RESULTS.glob("sheet_planted_*_*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        tag = f.stem[len("sheet_planted_"):].rsplit("_", 1)[0]
        cells[tag].extend(d["rows"])
        meta[tag] = {"rho": d["rho"], "sigma": d["sigma"], "shuffles": d["shuffles"]}
    table = {}
    for tag, rows in sorted(cells.items()):
        n = len(rows)
        table[tag] = {"cases": n, **meta[tag],
                      "Holm pass rate": {t: sum(r["holm"][t] for r in rows) / n for t in sc.TESTS},
                      "raw p <= 0.05 rate": {t: sum(r["p"][t] <= 0.05 for r in rows) / n for t in sc.TESTS},
                      "any test passes Holm": sum(any(r["holm"].values()) for r in rows) / n}
    gate = table["sheet_medium"]["Holm pass rate"]
    out = {"what": "sheet test, planted proof on fake leaves (SHEET-PLAN.md). No real comparison was computed.",
           "cells": table,
           "power gate values (medium sheet effect, Holm pass rate)": gate,
           "false alarm (nothing planted, any test passes Holm)": table["null_none"]["any test passes Holm"]}
    (RESULTS / "sheet_planted.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for tag, t in table.items():
        print(f"{tag:22s} n={t['cases']:5d} Holm " + " ".join(f"{k} {v:.3f}" for k, v in t["Holm pass rate"].items())
              + "  raw " + " ".join(f"{k} {v:.3f}" for k, v in t["raw p <= 0.05 rate"].items())
              + f"  any {t['any test passes Holm']:.3f}")


if __name__ == "__main__":
    main()
