"""Round 17 wheel search: sum up the planted proof (fake wheels only) into results/wheel_planted.json.

A fake case counts as "a lead" by the frozen rule: family chance value at most 0.05/4 = 0.0125 (the strictest Holm
step over the four counted families A, C, E, F) and order-shuffle check at most 0.05. The check was worked out only
for cases with a family chance value at most 0.05, which covers every case that could pass.
A family is kept for the real run only if its power at the reference setting (cell sub_ref: substitution of a
randomly chosen list, copying noise, one label wrong) is at least 0.6.

    python -I src/wheel_planted_summary.py
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import wheel_core as cc
import wheel_plant as cp
from loader import ROOT

RESULTS = ROOT / "results"
LEAD_P = cc.ALPHA / len(cc.HOLM_SET)


def main():
    cells = defaultdict(list)
    for f in sorted(RESULTS.glob("wheel_planted_*_*_*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        cells[(d["family"], d["cell"])] += d["cases"]
    out = {"what": "round 17 wheel search, planted proof summary (fake wheels only)", "lead rule":
           f"family p <= {LEAD_P} and check p <= {cc.CHECK_MARK}", "cells": {}}
    power = {}
    for (fam, cell), cases in sorted(cells.items()):
        n = len(cases)
        lead = sum(1 for c in cases if c["family_p"] <= LEAD_P and c["check_p"] is not None
                   and c["check_p"] <= cc.CHECK_MARK)
        p05 = sum(1 for c in cases if c["family_p"] <= 0.05)
        fam_only = sum(1 for c in cases if c["family_p"] <= LEAD_P)
        best_lists = defaultdict(int)
        out["cells"][f"{fam}/{cell}"] = {"setting": cp.CELLS[cell], "cases": n, "lead": lead,
                                         "lead rate": round(lead / n, 3),
                                         "family p <= 0.0125 (before the check)": round(fam_only / n, 3),
                                         "family p <= 0.05": round(p05 / n, 3)}
        if cell == "sub_ref":
            power[fam] = round(lead / n, 3)
    out["power at the reference setting (sub_ref)"] = power
    need = [f"{f}/{c}" for f in cc.FAMILIES for c in ("sub_ref", "null_decoy", "null_like", "scrambled")]
    out["cells still to run"] = [k for k in need if k not in out["cells"]]
    out["proof complete"] = not out["cells still to run"]
    false = {f: {c: out["cells"].get(f"{f}/{c}", {"lead rate": None})["lead rate"] for c in ("null_decoy", "null_like")}
             for f in cc.FAMILIES}
    out["false leads per family"] = false
    out["false-lead bar"] = cc.FALSE_BAR
    kept = sorted(f for f, v in power.items() if v >= cc.POWER_BAR
                  and None not in false[f].values() and max(false[f].values()) <= cc.FALSE_BAR)
    out["families kept for the real run"] = kept
    out["families fixed at cannot tell"] = {**cc.NOT_RUN, **{f: "power under the bar, too many false leads, or proof not finished"
                                                             for f in cc.FAMILIES if f not in kept}}
    (RESULTS / "wheel_planted.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for k, v in out["cells"].items():
        print(f"{k:22s} {v['cases']:4d}  lead {v['lead rate']:.3f}  p<=0.05 {v['family p <= 0.05']:.3f}")
    print("proof complete:", out["proof complete"], "still to run:", out["cells still to run"])
    print("power:", power, "kept:", out["families kept for the real run"])


if __name__ == "__main__":
    main()
