"""Row-label test: gather the planted proof's part files into results/rowlab_planted.json (fake pages only).

Power of each question = share of fake cases called a "lead" under the full rule (Holm over all nine tests).
The power gate for the real run uses each question's own plant at the strong effect:
  row        the lower of begin-strong and end-strong
  page       page-strong
  neighbour  copy-strong

    python -I src/rowlab_planted_summary.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rowlab_core as rl
from loader import ROOT

RESULTS = ROOT / "results"


def main():
    cells = {}
    for f in sorted(RESULTS.glob("rowlab_planted_*_*_*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        key = f"{d['cell']}_{d['strength']}"
        cells.setdefault(key, {"rate": d["rate"], "cases": [], "files": []})
        cells[key]["cases"].extend(d["cases"])
        cells[key]["files"].append(f.name)
    table = {}
    for key, c in cells.items():
        n = len(c["cases"])
        table[key] = {
            "rate": c["rate"], "cases": n, "files": c["files"],
            "lead share": {fam: round(sum(x["lead"][fam] for x in c["cases"]) / n, 4) for fam in rl.FAMILIES.values()},
            "any question lead share": round(sum(any(x["lead"].values()) for x in c["cases"]) / n, 4),
            "p<=0.05 share": {t: round(sum(x["p"][t] <= 0.05 for x in c["cases"]) / n, 4) for t in rl.TESTS},
            "Holm pass share": {t: round(sum(x["passes_holm"][t] for x in c["cases"]) / n, 4) for t in rl.TESTS},
        }
    power = {"R": min(table["begin_strong"]["lead share"]["row"], table["end_strong"]["lead share"]["row"]),
             "P": table["page_strong"]["lead share"]["page"],
             "N": table["copy_strong"]["lead share"]["neighbour"]}
    out = {"what": "row-label test, planted proof on fake recipe pages (ROWLAB-PLAN.md)",
           "power at the strong effect (question's own plant)": power,
           "false alarm (null, any question lead)": table["null_none"]["any question lead share"],
           "cells": table}
    (RESULTS / "rowlab_planted.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("power gate:", power, " false alarm:", out["false alarm (null, any question lead)"])
    for key in sorted(table):
        t = table[key]
        print(f"{key:16s} n={t['cases']:5d} " + " ".join(f"{f}={v:.3f}" for f, v in t["lead share"].items())
              + f"  any={t['any question lead share']:.3f}")


if __name__ == "__main__":
    main()
