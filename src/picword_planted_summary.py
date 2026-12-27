"""Round 17, families E and F: sum up the planted proofs into results/picword_planted.json.

A case is "a lead" if its chance value is at most 0.05/4 = 0.0125 (strictest Holm step over A, C, E, F).
Reference settings for the power bar (fixed before the full proof ran): family F "medium" (5 in 100 words carry a
word shared by pages with a shared plant genus); family E "word_all" (one planted word on every thing page).

    python -I src/picword_planted_summary.py
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT

RESULTS = ROOT / "results"
LEAD_P = 0.05 / 4
REFERENCE = {"F": "medium", "E": "word_all"}


def collect(pattern):
    cells = defaultdict(list)
    for f in sorted(RESULTS.glob(pattern)):
        d = json.loads(f.read_text(encoding="utf-8"))
        cells[d["cell"]] += d["cases"]
    return cells


def main():
    out = {"what": "families E and F, planted proof summary", "lead rule": f"p <= {LEAD_P}", "cells": {}}
    power = {}
    for fam, pat in (("F", "picword_pairsproof_*_*.json"), ("E", "picword_drawnproof_*_*.json")):
        for cell, cases in sorted(collect(pat).items()):
            n = len(cases)
            lead = sum(1 for c in cases if c["p"] <= LEAD_P)
            p05 = sum(1 for c in cases if c["p"] <= 0.05)
            out["cells"][f"{fam}/{cell}"] = {"cases": n, "lead rate": round(lead / n, 3),
                                             "p <= 0.05": round(p05 / n, 3)}
            if cell == REFERENCE[fam]:
                power[fam] = round(lead / n, 3)
    out["reference settings"] = REFERENCE
    out["power at the reference setting"] = power
    (RESULTS / "picword_planted.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for k, v in out["cells"].items():
        print(f"{k:18s} {v['cases']:4d} lead {v['lead rate']:.3f}  p<=0.05 {v['p <= 0.05']:.3f}")
    print("power:", power)


if __name__ == "__main__":
    main()
