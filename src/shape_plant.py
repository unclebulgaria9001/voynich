"""Word-shape sheet test (SHAPE-PLAN.md): the planted proof, on MADE-UP books only.

A made-up book copies the real structure (results/sheet_structure.json): the same usable leaves, blocks, sheets and
paragraph word counts. Its words come from the sheet test's fake-leaf maker (src/sheet_plant.py): every word is drawn
from a word list for its Currier style (all open paragraph text of that style pooled, so the list carries no sheet,
leaf or page information), with each leaf's own random spelling habit (SIGMA 0.9, as in the sheet test).

KINDS (what the two leaves of one sheet share; x is the strength):
  null          nothing
  habit         a general word habit, the sheet test's own model: share x of each leaf's habit is the sheet's
                (x 0.3 is the sheet test's "medium", which gives the published size of the sign effect)
  habitsign     the same, but the shared part is in signs only (how words start and end and which signs they hold),
                with no shared liking for whole words: the published effect had none (words in common +0.001)
  form          a habit in two known spelling choices that change a word's shape: -ain / -aiin, and one e / two e
                before -dy or -y. Each sheet leans each choice by a random amount of spread x
  look          a habit in two choices between look-alike signs: first k / t, first ch / sh (spread x).
                This is a preference between signs, so it is swap-like by nature
  four          all four choices together (spread x)
  swap2         a small swap: a share x of the sheets each trade two of the 8 commonest signs, everywhere
  swaplook      a small swap of look-alike signs: a share x of the sheets each trade one of k/t, ch/sh, a/o, r/s, p/f
  swapfull      a full swap: every sheet has its own mixed order of the 20 commonest signs (x is not used)
  both          a small swap on a share x of the sheets AND a general habit of strength y (--y)
  bothform      a small swap on a share x of the sheets AND a form habit of spread y (--y)

    python -I src/shape_plant.py --stage choose --kind habit --x 0.3 --reps 40
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import salt_core as sk
import shape_core as hc
import sheet_core as sc
import sheet_plant as sp
from loader import ROOT

RESULTS = ROOT / "results"
STRUCT = RESULTS / "sheet_structure.json"
SHUF = 1000
SEEDS = {"choose": 31270000, "confirm": 47270000}
KINDS = ["null", "habit", "habitsign", "form", "look", "four", "swap2", "swaplook", "swapfull", "both", "bothform"]
SWITCHES = {"form": [0, 1], "look": [2, 3], "four": [0, 1, 2, 3]}
LOOK_PAIRS = [("k", "t"), ("ch", "sh"), ("a", "o"), ("r", "s"), ("p", "f")]
N_COMMON, N_FULL = 8, 20


def form_of(w, j):
    """Which of its two forms a word has for switch j (0 or 1), or None if the switch does not apply."""
    w2 = sk.FLIPS[j](w)
    if w2 == w:
        return None, w
    if j < 2:
        return int(len(w) > len(w2)), w2
    a, b = (("k", "t"), ("ch", "sh"))[j - 2]
    for g in w:
        if g in (a, b):
            return int(g == b), w2
    return None, w


def lean(words, shifts, rng):
    """Lean each switch j by shifts[j]: a word in the unwanted form is rewritten with chance 1 - exp(-|shift|)."""
    out = []
    for w in words:
        for j, d in shifts.items():
            v, w2 = form_of(w, j)
            if v is None:
                continue
            if (d > 0 and v == 0) or (d < 0 and v == 1):
                if rng.random() < 1 - np.exp(-abs(d)):
                    w = w2
        out.append(w)
    return out


def common_signs(lists):
    out = {}
    for s, (words, f) in lists.items():
        c = {}
        for w, x in zip(words, f):
            for g in w:
                c[g] = c.get(g, 0.0) + x
        out[s] = sorted(c, key=lambda g: -c[g])
    return out


def habit_book(design, by, lists, makers, rho, signs_only, sigma, rng):
    """The sheet test's fake-leaf maker (sp.make_fake, cells "null" and "sheet"), with one option: signs_only
    drops the whole-word part of the SHARED habit (each leaf's own habit keeps it)."""
    names = design["usable leaves"]
    out = {}
    for style in ("A", "B"):
        mine = [n for n in names if by[n]["language"] == style]
        fm = makers[style]
        words, f = lists[style]
        D = fm.dims()
        own = rng.standard_normal((len(mine), D))
        shared = np.zeros((len(mine), D))
        if rho > 0:
            keys = sorted({by[n]["sheet"] for n in mine})
            z = dict(zip(keys, rng.standard_normal((len(keys), D))))
            shared = np.array([z[by[n]["sheet"]] for n in mine])
            if signs_only:
                shared[:, 3 * fm.K:] = 0.0
        vals = fm.to_words(np.sqrt(1 - rho) * own + np.sqrt(rho) * shared)
        logf = np.log(f)
        for k, n in enumerate(mine):
            lp = logf + sigma * vals[k]
            p = np.exp(lp - lp.max())
            p /= p.sum()
            pick = rng.choice(len(words), size=by[n]["paragraph_words"], p=p)
            out[n] = [words[i] for i in pick]
    return out


def make_book(kind, x, y, design, by, lists, makers, common, rng, sigma=sp.SIGMA):
    rho = x if kind in ("habit", "habitsign") else (y if kind == "both" else 0.0)
    book = habit_book(design, by, lists, makers, rho, kind == "habitsign", sigma, rng)
    names = design["usable leaves"]
    sheets = sorted({by[n]["sheet"] for n in names})
    leaves_of = {s: [n for n in names if by[n]["sheet"] == s] for s in sheets}
    sw = SWITCHES.get(kind) or (SWITCHES["form"] if kind == "bothform" else None)
    if sw:
        spread = y if kind == "bothform" else x
        for s in sheets:
            shifts = {j: rng.normal(0, spread) for j in sw}
            for n in leaves_of[s]:
                book[n] = lean(book[n], shifts, rng)
    if kind in ("swap2", "swaplook", "swapfull", "both", "bothform"):
        for s in sheets:
            style = by[leaves_of[s][0]]["language"]
            top = common[style]
            if kind == "swapfull":
                perm = rng.permutation(N_FULL)
                mp = {top[i]: top[perm[i]] for i in range(N_FULL)}
            else:
                if rng.random() >= x:
                    continue
                if kind == "swaplook":
                    a, b = LOOK_PAIRS[rng.integers(len(LOOK_PAIRS))]
                else:
                    i, j = rng.choice(N_COMMON, size=2, replace=False)
                    a, b = top[i], top[j]
                mp = {a: b, b: a}
            for n in leaves_of[s]:
                book[n] = sk.map_words(book[n], mp)
    return book


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", required=True, choices=list(SEEDS))
    ap.add_argument("--kind", required=True, choices=KINDS)
    ap.add_argument("--x", type=float, default=0.0)
    ap.add_argument("--y", type=float, default=0.0)
    ap.add_argument("--sigma", type=float, default=sp.SIGMA)
    ap.add_argument("--reps", type=int, default=40)
    ap.add_argument("--start", type=int, default=0)
    a = ap.parse_args()

    struct = json.loads(STRUCT.read_text(encoding="utf-8"))
    design = sc.build_design(struct["leaves"])
    by = {l["leaf"]: l for l in struct["leaves"]}
    lists = sp.word_lists()
    makers = {s: sp.FieldMaker(lists[s][0]) for s in lists}
    common = common_signs(lists)
    tester = sc.Tester(design)
    values = {"sign": hc.SIGN_MEASURES}
    if a.stage == "choose":
        values.update(hc.CANDIDATES)
    else:
        values["shape value"] = hc.SHAPE_MEASURES
    rows = []
    t0 = time.time()
    for rep in range(a.start, a.start + a.reps):
        seed = SEEDS[a.stage] + 7919 * rep + 104729 * (KINDS.index(a.kind) + 1) + int(round(a.x * 1000)) * 31 \
            + int(round(a.y * 1000)) * 17 + int(round(a.sigma * 1000)) * 13
        rng = np.random.default_rng(seed)
        book = make_book(a.kind, a.x, a.y, design, by, lists, makers, common, rng, a.sigma)
        mats, _ = hc.Book(book, design, seed + 1).matrices(values)
        res = hc.c1_tests(tester, mats, SHUF, seed + 2)
        rows.append({"rep": rep, "obs": {v: round(res[v]["observed"], 4) for v in res},
                     "sd": {v: round(res[v]["null_sd"], 4) for v in res},
                     "p": {v: round(res[v]["p"], 5) for v in res}})
    out = {"stage": a.stage, "kind": a.kind, "x": a.x, "y": a.y, "sigma": a.sigma, "shuffles": SHUF, "reps": len(rows),
           "start": a.start, "seconds": round(time.time() - t0, 1), "shape value": hc.SHAPE_VALUE,
           "marks": {"P_HIGH": hc.P_HIGH, "P_LOW": hc.P_LOW}, "rows": rows}
    path = RESULTS / f"shape_planted_{a.stage}_{a.kind}_{a.x:g}_{a.y:g}_{a.sigma:g}_{a.start}.json"
    path.write_text(json.dumps(out), encoding="utf-8")
    print(f"{a.stage} {a.kind} x={a.x:g} y={a.y:g} sigma={a.sigma:g} reps {len(rows)} sec {out['seconds']}")
    for v in rows[0]["obs"]:
        o = np.array([r["obs"][v] for r in rows])
        s = np.array([r["sd"][v] for r in rows])
        p = np.array([r["p"][v] for r in rows])
        print(f"  {v:14s} median {np.median(o):+.3f}  mean/null-spread {o.mean() / s.mean():+.2f}  "
              f"p<=mark {np.mean(p <= hc.P_HIGH):.2f}  p>={hc.P_LOW:g} {np.mean(p >= hc.P_LOW):.2f}")


if __name__ == "__main__":
    main()
