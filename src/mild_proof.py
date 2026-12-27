"""The mild salt (MILD-PLAN.md): the planted proof, whole procedure repeated on made-up books. No real page is scored.

    python -I src/mild_proof.py --stage choose --reps 60 --part null       (or: power, limit)
    python -I src/mild_proof.py --stage confirm --reps 200 --part null
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mild_core as mc
import mild_plant as mp

SEED = {"choose": 20270000, "confirm": 20280000}
REFILLS = 99
REF = dict(K=3, half=False, size=1.0, share=0.4, copied=0.1)
POWER = {
    "reference": REF,
    "K2": {**REF, "K": 2}, "K4": {**REF, "K": 4},
    "K2 half": {**REF, "K": 2, "half": True}, "K3 half": {**REF, "half": True}, "K4 half": {**REF, "K": 4, "half": True},
    "K3 small": {**REF, "size": 0.5}, "K3 more copying": {**REF, "copied": 0.3},
    "K3 all sheet": {**REF, "share": 0.9},
    "K3 all sheet, double": {**REF, "share": 0.9, "size": 2.0},
    "K2 all sheet, double": {**REF, "K": 2, "share": 0.9, "size": 2.0},
    "by page, K3": {**REF, "own": 0.3}, "by page, K2": {**REF, "K": 2, "own": 0.3},
    "by page, K4": {**REF, "K": 4, "own": 0.3}, "by page, K3 half": {**REF, "half": True, "own": 0.3},
}


def oracle_scale(mk, cfg, rng, n=120):
    """What a test told everything would know: how the sheet part shows in the lean, and the noise size per sheet."""
    Z, Y = [], []
    for _ in range(n):
        y, I, z = mk.book("smooth", rng, **cfg)
        Y.append(sheet_lean(mk, y, I))
        Z.append(z)
    Y, Z = np.array(Y), np.array(Z)
    st = mk.skel["sheet_style"]
    beta = np.array([(Y[:, st == s] * Z[:, st == s]).sum((0, 1)) / (Z[:, st == s] ** 2).sum((0, 1)) for s in (0, 1)])[st]
    V = ((Y - beta * Z) ** 2).mean(0)
    return beta, V, Y


def sheet_lean(mk, y, I):
    Y, _, _ = mc.to_sheets(y, I, mk.skel, mk.size)
    return Y


def oracle_lr(Y, centres, beta, V, half):
    """Known settings, known noise: log-likelihood ratio, settings against a smooth spread of the same size."""
    d = ((Y[:, :, None] - beta[None, :, None] * centres[None, None]) ** 2 / V[None, :, None]).sum(3)
    ls = np.log(np.exp(-0.5 * d).mean(2) + 1e-300) - 0.5 * np.log(V).sum(1)
    T = V + beta ** 2
    lg = -0.5 * (Y ** 2 / T).sum(2) - 0.5 * np.log(T).sum(1)
    if half:
        ls = np.logaddexp(ls, lg) - np.log(2)
    return (ls - lg).sum(1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", choices=list(SEED), required=True)
    ap.add_argument("--part", choices=["null", "power", "limit"], required=True)
    ap.add_argument("--reps", type=int, default=60)
    ap.add_argument("--cells", default="")
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    mk = mp.Maker()
    out, t0 = {}, time.time()
    pi = ["null", "power", "limit"].index(a.part)
    cells = {k: {} for k in mp.SMOOTH} if a.part == "null" else POWER
    if a.cells:
        cells = {k: cells[k] for k in a.cells.split(";")}
    allc = mp.SMOOTH if a.part == "null" else list(POWER)
    for name, cfg in cells.items():
        ci = allc.index(name)
        if a.part == "limit":
            rng = np.random.default_rng([SEED[a.stage], pi, ci])
            c = {k: v for k, v in cfg.items() if k in ("size", "share", "copied", "own")}
            beta, V, _ = oracle_scale(mk, c, rng)
            pool = []
            for _ in range(300):
                y, I, _z = mk.book("smooth", rng, **c)
                pool.append(sheet_lean(mk, y, I))
            pool = np.array(pool)
            hit = []
            for r in range(a.reps):
                cen = mk.settings(cfg["K"], rng)
                y, I, _z = mk.book("settings", rng, centres=cen, **cfg)
                lr = oracle_lr(sheet_lean(mk, y, I)[None], cen, beta, V, cfg["half"])[0]
                hit.append(bool(lr > np.quantile(oracle_lr(pool, cen, beta, V, cfg["half"]), 0.95)))
            out[name] = {"books": a.reps, "found by a test told everything": float(np.mean(hit))}
            print(name, out[name], f"{time.time() - t0:.0f}s", flush=True)
            continue
        ps = {"clump": [], "return": [], "onoff": [], "sized": []}
        for r in range(a.reps):
            rng = np.random.default_rng([SEED[a.stage], pi, ci, r])
            y, I, _z = mk.book(name, rng) if a.part == "null" else mk.book("settings", rng, **cfg)
            p, _ = mc.test_book(y, I, mk.skel, mk.size, REFILLS, rng, a.stage == "choose")
            for k in ps:
                if k != "clump" or a.stage == "choose":
                    ps[k].append(p[k])
        out[name] = {"books": a.reps, "p": ps,
                     "share with p at or under": {k: {str(m): float(np.mean(np.array(v) <= m)) for m in (0.01, 0.02, 0.05)}
                                                  for k, v in ps.items() if v}}
        print(name, {k: v for k, v in out[name]["share with p at or under"].items()}, f"{time.time() - t0:.0f}s", flush=True)
    tag = f"_{a.tag}" if a.tag else ""
    (mp.ROOT / f"results/mild_proof_{a.stage}_{a.part}{tag}.json").write_text(json.dumps(
        {"stage": a.stage, "part": a.part, "refills": REFILLS, "seed": SEED[a.stage], "cells": cells, "results": out}, indent=1),
        encoding="utf-8")


if __name__ == "__main__":
    main()
