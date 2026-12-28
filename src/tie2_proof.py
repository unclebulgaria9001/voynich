"""TIE2: prove the chosen-or-changed statistic on made-up texts only, and fix its pass marks.

    python -I src/tie2_proof.py            # writes results/tie2_proof.json

The manuscript gives only its shape (line lengths, word counts by place in the line; see tie2_gen.shape).
The statistic is computed on made-up texts only. It is NOT computed on the manuscript here.

Steps
1. Tune each kind's one setting on two tuning texts (seeds 9001, 9002) so the y-then-q link matches TIE.md's
   published Currier B size (1,219 seen against 725 by chance, a ratio of 1.68).
2. Make 40 texts of each kind. Seeds 1-20 are the CALIBRATION half, seeds 21-40 the TEST half.
3. On the calibration half only, fix the pass marks:
     "lead: changed"          the statistic is above the highest value of any calibration text with no change
                              (kinds none, chosen, hard)
     "nothing: looks chosen"  the statistic is below the lowest value of any calibration text with a change
                              (changed at 100%, 50%, 20%, and mixture)
     "cannot tell"            in between. (If the two marks cross, both are set to their midpoint.)
   Each of four versions of the statistic gets marks this way; the main version is the one that, on the
   calibration half, calls the most change texts "lead" (ties broken by fewest "cannot tell" on chosen texts).
4. Apply the frozen marks to the TEST half, untouched until then, and report error rates.
5. A sweep of change strengths (10% to 100%) and of mixture shares, test seeds only, for the smallest strength
   the test can see.
"""
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import numpy as np

from loader import ROOT
from tie2_core import link_ratio, pooled_score, score
from tie2_gen import SIGMA, TARGET_RATIO, Maker, ratio, shape, tune

OUT = ROOT / "results/tie2_proof.json"
CAL, TEST = range(1, 21), range(21, 41)
NO_CHANGE = ("none", "chosen", "hard")
CHANGE = ("changed100", "changed50", "changed20", "mixture")
VERSIONS = {
    "strata": lambda x: score(x),                                   # 4 line strata, all endings
    "strata, no n l r": lambda x: score(x, drop_ends=("n", "l", "r")),
    "middle only": lambda x: score(x, strata=(0,)),
    "no strata": lambda x: pooled_score(x),
}


def settings(mk):
    s = {"none": {}}
    K, r = tune(mk, "K", {}, 1.0, 6.0)
    s["chosen"] = {"K": K}
    K, r = tune(mk, "K", {"sigma": SIGMA}, 0.5, 6.0)
    s["hard"] = {"K": K, "sigma": SIGMA}
    for rate in (1.0, 0.75, 0.5, 0.3, 0.2, 0.1):
        m, r = tune(mk, "m", {"rate": rate}, -0.9, 1.0)
        s[f"changed{int(rate * 100)}"] = {"rate": rate, "m": m}
    base = ratio(mk, (9001, 9002))
    for share in (0.25, 0.5, 0.75):
        # the change alone gives `share` of the extra ratio; choosing tops it up to the target
        part = base + share * (TARGET_RATIO - base)
        rate, _ = tune(mk, "rate", {}, 0.0, 1.0, target=part)
        K, _ = tune(mk, "K", {"rate": rate}, 1.0, 6.0)
        s["mixture" if share == 0.5 else f"mixture{int(share * 100)}"] = {"rate": rate, "K": K}
    return s, base


def measure(mk, kw, seed):
    x = mk.make(np.random.default_rng(seed), **kw)
    out = {"ratio": round(link_ratio(x), 3)}
    for name, f in VERSIONS.items():
        r = f(x)
        out[name] = {k: (round(v, 2) if isinstance(v, float) else v) for k, v in r.items()}
    return out


def marks(cal, version):
    hi = max(r[version]["dll"] for k in NO_CHANGE for r in cal[k])
    lo = min(r[version]["dll"] for k in CHANGE for r in cal[k])
    if lo > hi:
        lo = hi = (lo + hi) / 2
    return round(hi, 1), round(lo, 1)


def verdict(v, hi, lo):
    return "lead" if v > hi else ("nothing" if v < lo else "cannot tell")


def tally(rows, version, hi, lo):
    calls = [verdict(r[version]["dll"], hi, lo) for r in rows]
    return {c: calls.count(c) for c in ("lead", "cannot tell", "nothing")}


def main():
    t0 = time.time()
    mk = Maker(*shape())
    s, base = settings(mk)
    print("settings", json.dumps(s), "no-pull ratio", round(base, 3), flush=True)
    main_kinds = NO_CHANGE + CHANGE
    cal = {k: [measure(mk, s[k], seed) for seed in CAL] for k in main_kinds}
    print("calibration done", round(time.time() - t0), "s", flush=True)

    fixed = {v: marks(cal, v) for v in VERSIONS}

    def goodness(v):
        hi, lo = fixed[v]
        found = sum(tally(cal[k], v, hi, lo)["lead"] for k in CHANGE)
        unsure = sum(tally(cal[k], v, hi, lo)["cannot tell"] for k in ("chosen", "hard"))
        return (found, -unsure)

    main_version = max(VERSIONS, key=goodness)
    print("marks", fixed, "main", main_version, flush=True)

    test = {k: [measure(mk, s[k], seed) for seed in TEST] for k in main_kinds}
    sweep_kinds = ["changed10", "changed30", "changed75", "mixture25", "mixture75"]
    sweep = {k: [measure(mk, s[k], seed) for seed in TEST] for k in sweep_kinds}
    print("test done", round(time.time() - t0), "s", flush=True)

    def summary(rows, v):
        vals = np.array([r[v]["dll"] for r in rows])
        return {"mean": round(float(vals.mean()), 1), "low": round(float(vals.min()), 1),
                "high": round(float(vals.max()), 1)}

    report = {"settings": s, "no-pull ratio": round(base, 3), "target ratio": round(TARGET_RATIO, 3),
              "marks (lead above, nothing below)": fixed, "main version": main_version, "versions": {}}
    for v in VERSIONS:
        hi, lo = fixed[v]
        block = {}
        for k in main_kinds:
            block[k] = {"calibration": {**summary(cal[k], v), **tally(cal[k], v, hi, lo)},
                        "test": {**summary(test[k], v), **tally(test[k], v, hi, lo)}}
        for k in sweep_kinds:
            block[k] = {"test": {**summary(sweep[k], v), **tally(sweep[k], v, hi, lo)}}
        report["versions"][v] = block
    hi, lo = fixed[main_version]
    parts = {}
    for k in main_kinds + tuple(sweep_kinds):
        rows = test[k] if k in test else sweep[k]
        parts[k] = {"ratio mean": round(float(np.mean([r["ratio"] for r in rows])), 3),
                    "pairs mean": round(float(np.mean([r[main_version]["pairs"] for r in rows]))),
                    "families mean": round(float(np.mean([r[main_version]["bodies"] for r in rows]))),
                    "total part mean": round(float(np.mean([r[main_version]["total"] for r in rows])), 1),
                    "form part mean": round(float(np.mean([r[main_version]["form"] for r in rows])), 1)}
    report["main version, test half, details"] = parts
    report["raw"] = {"calibration": cal, "test": test, "sweep": sweep}
    OUT.write_text(json.dumps(report, indent=1) + "\n", encoding="utf-8", newline="\n")
    for k in main_kinds + tuple(sweep_kinds):
        b = report["versions"][main_version][k]
        print(k, json.dumps(b), json.dumps(parts[k]), flush=True)
    print("done", round(time.time() - t0), "s")


if __name__ == "__main__":
    main()
