"""Plants-come-twice test: sum up the planted proof (fake books only) into results/twice_planted.json.

Step 1, which tests are counted: each of the six candidate tests is judged on its own plant at the strong setting
(Q2_words: vocab, Q2_form: form, Q2_length: length, Q1_*: language), with Holm over all six and its nearness gate
clear. A test whose power there is under 0.6 cannot give a "lead" and is left out of the counted family: the real
run does not compute it.
Step 2: power and false alarms with Holm over the counted family only, using the fixed reading rules
(twice_core.verdicts).

    python -I src/twice_planted_summary.py
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import twice_core as tc
from loader import ROOT

RESULTS = ROOT / "results"
OWN = {"Q2_words": "vocab", "Q2_form": "form", "Q2_length": "length",
       "Q1_words": "language", "Q1_form": "language", "Q1_length": "language"}
ORDER = ["null/none"] + [f"{c}/{s}" for c in ("vocab", "form", "length", "other", "language")
                         for s in ("strong", "medium", "weak")] + ["common/none", "near_short/none", "near_long/none"]


def as_res(case):
    return {t: {"p": p} for t, p in case["p"].items()}


def main():
    cells = defaultdict(list)
    for f in sorted(RESULTS.glob("twice_planted_*_*_*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        cells[f"{d['cell']}/{d['strength']}"] += d["cases"]

    def would_lead(case, t, family):
        r = as_res(case)
        passed = tc.holm({k: r[k]["p"] for k in family})
        return passed[t] and r[f"gate_{t.split('_', 1)[1]}"]["p"] > tc.GATE_ALPHA

    # step 1: membership, Holm over all six
    power6 = {t: sum(would_lead(c, t, tc.ALL_TESTS) for c in cells[f"{OWN[t]}/strong"]) / len(cells[f"{OWN[t]}/strong"])
              for t in tc.ALL_TESTS}
    family = [t for t in tc.ALL_TESTS if power6[t] >= tc.POWER_GATE]
    # step 2: final family
    power = {t: sum(would_lead(c, t, family) for c in cells[f"{OWN[t]}/strong"]) / len(cells[f"{OWN[t]}/strong"])
             for t in family}
    table = {}
    for cell in ORDER:
        cs = cells.get(cell, [])
        if not cs:
            continue
        n = len(cs)
        verd = [tc.verdicts(as_res(c), family, power)["verdicts"] for c in cs]
        row = {"cases": n}
        for q in ("Q1", "Q2"):
            for word in ("lead", "nothing", "cannot tell"):
                row[f"{q} {word}"] = round(sum(v[q] == word for v in verd) / n, 4)
        row["any question lead"] = round(sum(any(v[q] == "lead" for q in ("Q1", "Q2")) for v in verd) / n, 4)
        row["raw p <= 0.05, each candidate test"] = {t: round(sum(c["p"][t] <= 0.05 for c in cs) / n, 4)
                                                     for t in tc.ALL_TESTS}
        row["gate tripped, each family"] = {f: round(sum(c["p"][f"gate_{f}"] <= tc.GATE_ALPHA for c in cs) / n, 4)
                                           for f in tc.FAMILIES}
        row["each counted test would lead"] = {t: round(sum(would_lead(c, t, family) for c in cs) / n, 4)
                                               for t in family}
        table[cell] = row
    null = table["null/none"]
    out = {"what": "plants-come-twice test, planted proof on fake books (TWICE-PLAN.md). No real test page read.",
           "own plant of each candidate test": OWN,
           "step 1: power at strong with Holm over all six candidates": power6,
           "counted family": family,
           "power at the strong effect (each test's own plant)": power,
           "false alarm (null, any question lead)": null["any question lead"],
           "cells": table}
    (RESULTS / "twice_planted.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("step 1 power (Holm over 6):", power6)
    print("counted family:", family)
    print("power (Holm over family):", power)
    for cell, row in table.items():
        print(f"{cell:18s} n {row['cases']:5d}  Q1 lead {row['Q1 lead']:.3f}  Q2 lead {row['Q2 lead']:.3f}  "
              f"Q2 cannot tell {row['Q2 cannot tell']:.3f}  gates {row['gate tripped, each family']}")


if __name__ == "__main__":
    main()
