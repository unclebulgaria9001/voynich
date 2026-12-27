"""The mild salt (MILD-PLAN.md): how well could ANY fair test do? Made-up books only.

The test here is told the true size of the habit, the true noise of every sheet and choice, the group averages, the number
of settings and whether half the sheets carry one. It is NOT told which settings, or which sheet has which. It averages the
likelihood over every possible set of on/off lists, and compares it with the same average for smooth habits whose choices
are linked in the same ways. That is the strongest test there is for books made this way. Its 5% cut comes from linked
smooth books made with the same true sizes (a real run could not know these).

    python -I src/mild_limit.py --reps 200
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mild_core as mc
import mild_plant as mp
from mild_proof import POWER, oracle_scale, sheet_lean

SEED = 20290000


def linked(y, beta, V, K):
    """Average over sets of the likelihood under a bell curve with that set's links: per sheet (books, sheets, sets)."""
    z = mc.VALUES[mc.SETS[K]]                                      # sets, K, 4
    c = np.einsum("nki,nkj->nij", z, z) / K
    out = []
    for k in range(0, len(z), 150):
        T = beta[None, :, :, None] * c[k:k + 150, None] * beta[None, :, None, :] + (V[:, :, None] * np.eye(4))[None]
        P, ld = np.linalg.inv(T), np.linalg.slogdet(T)[1]
        out.append(-0.5 * (np.einsum("bsi,nsij,bsj->bsn", y, P, y, optimize=True) + ld.T[None]))
    return np.concatenate(out, 2)


def score(Y, beta, V, K, half):
    out = []
    for i in range(0, len(Y), 50):
        y = Y[i:i + 50]
        T = -0.5 * ((y[..., None] - beta[None, :, :, None] * mc.VALUES) ** 2 / V[None, :, :, None]
                    + np.log(V)[None, :, :, None])
        lg = linked(y, beta, V, K)
        got = []
        for k in range(0, len(mc.SETS[K]), 150):
            x = mc.SETS[K][k:k + 150]
            one = mc._lme(sum(T[:, :, j][:, :, x[:, :, j]] for j in range(4)), 3)
            if half:
                one = np.logaddexp(one, lg[..., k:k + 150]) - np.log(2)
            got.append(one.sum(1))
        out.append(mc._lme(np.concatenate(got, 1), 1) - mc._lme(lg.sum(1), 1))
    return np.concatenate(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reps", type=int, default=200)
    ap.add_argument("--more", action="store_true", help="kinder cases: the rest varies by page; settings set per leaf")
    a = ap.parse_args()
    mk = mp.Maker()
    out = {}
    cells = {k: v for k, v in POWER.items() if not k.startswith("by page")}
    for sh in (0.5, 0.6, 0.7, 0.8):
        cells[f"K3 sheet share {sh}"] = {**POWER["reference"], "share": sh}
    if a.more:
        cells = {}
        for K in (3, 2, 4):
            r = {**POWER["reference"], "K": K, "own": 0.3}
            cells[f"by page, K{K}"] = r
            cells[f"by page, K{K} half"] = {**r, "half": True}
        cells["by page, K3 small"] = {**POWER["reference"], "own": 0.3, "size": 0.5}
        cells["by page, K3 share 0.3"] = {**POWER["reference"], "share": 0.3, "own": 0.35}
        for K in (3, 2, 4):
            cells[f"leaf unit, by page, K{K}"] = {**POWER["reference"], "K": K, "own": 0.3}
    for ci, (name, cfg) in enumerate(cells.items()):
        if name.startswith("leaf unit") and mk.skel["S"] != mk.skel["L"]:
            sk = mk.skel                                      # every leaf is its own unit
            sk["G"], sk["folio"] = sk["G"][sk["leaf_sheet"]], sk["folio"][sk["leaf_sheet"]]
            sk["leaf_sheet"], sk["S"], sk["sheet_style"] = np.arange(sk["L"]), sk["L"], sk["leaf_style"]
        if "double" in name:
            continue
        rng = np.random.default_rng([SEED + int(a.more), ci])
        c = {k: v for k, v in cfg.items() if k in ("size", "share", "copied", "own")}
        beta, V, _ = oracle_scale(mk, c, rng, 100)
        def pool(kind, **kw):
            Y = []
            for _ in range(a.reps):
                y, I, _z = mk.book(kind, rng, **kw)
                Y.append(sheet_lean(mk, y, I))
            return score(np.array(Y), beta, V, cfg["K"], cfg["half"])
        n0, n1 = pool("linked", K=cfg["K"], **c), pool("settings", **cfg)
        out[name] = {"books": a.reps, "found": float((n1 > np.quantile(n0, 0.95)).mean()),
                     "gap over noise (one sheet, median over choices)": float(np.median(beta / np.sqrt(V)))}
        print(name, out[name], flush=True)
    (mp.ROOT / f"results/mild_limit{'_more' if a.more else ''}.json").write_text(json.dumps({"seed": SEED, "results": out}, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
