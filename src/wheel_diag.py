"""Round 17 wheel search: why did runs of labels from one other page give false leads in family C? Fake cases only.

page_run: runs of consecutive label lines from one open page (never a target or reserved page), with the page named.
scrambled: a frozen list put through a sign-for-letter code, but in a random order round the ring (must stay quiet).
gibberish: made-up letter strings with the lengths of a frozen list, put through a code (must stay quiet).
Chance values per mapping type come from the cached proof null. The real target labels are never read.

    python -I src/wheel_diag.py --family C --cell page_run --count 60
"""
import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import wheel_core as cc
import wheel_plant as wp
import wheel_structure as cs
from loader import ROOT, glyphs, held_back_leaves, load

ap = argparse.ArgumentParser()
ap.add_argument("--family", choices=["A", "C"], required=True)
ap.add_argument("--cell", choices=["page_run", "scrambled", "gibberish"], required=True)
ap.add_argument("--count", type=int, default=60)
a = ap.parse_args()
pages = load()
assert not any(p.leaf in held_back_leaves() for p in pages)
pool = cc.build_pool(pages, glyphs, set(cs.TARGET_PAGES) | set(cs.RESERVED))
struct = wp.STRUCT["targets"]
lists = cc.load_lists()[a.family]
prep = cc.Prepared(a.family, lists, struct)
maker = cc.DecoyMaker(pool, struct, prep.sets)
D = np.array(json.loads((ROOT / f"results/wheel_proofnull_{a.family}.json").read_text(encoding="utf-8"))["scores"])
dmin = cc.decoy_minps(D)
symbols = sorted({g for r in pool for w in r["words"] for g in glyphs(w)} - {"c", "h", "i"} )
symbols = [s for s in symbols if s.isalpha()]
by = defaultdict(list)
for r in pool:
    by[r["page"]].append(r)
cases = []
for i in range(a.count):
    rng = np.random.default_rng([20261787, ord(a.family), len(a.cell), i])
    info, sets = {}, maker.draw(rng)
    if a.cell == "page_run":
        for s in prep.sets:
            ok = sorted(p for p in by if len(by[p]) >= prep.n[s])
            p = ok[rng.integers(len(ok))]
            st = rng.integers(len(by[p]) - prep.n[s] + 1)
            run = by[p][st:st + prep.n[s]]
            sets[s] = [list(r["words"]) for r in run]
            info[s] = [p, round(float(np.mean([r["jl"] for r in run])), 1)]
    else:
        s = prep.sets[rng.integers(len(prep.sets))]
        n = prep.n[s]
        ok = [k for k, e in lists.items() if e["kind"] in ("cycle", "run") and cc.list_for_n(e, n) is not None]
        name = ok[rng.integers(len(ok))]
        words = [list(w) for w in cc.list_for_n(lists[name], n)]
        alpha = sorted({t for w in words for t in w})
        if a.cell == "gibberish":
            words = [[alpha[j] for j in rng.integers(len(alpha), size=len(w))] for w in words]
        words = [words[j] for j in rng.permutation(len(words))]
        key = wp.make_key(set(alpha), symbols, rng, "sub")
        for p in range(n):
            sets[s][p][0] = "".join(key[t] for t in words[p])
        info = {"set": s, "list": name}
    sc = prep.evaluate(sets)
    v = [sc[t] for t in prep.types]
    pt = [(1 + int((D[:, j] >= v[j] - 1e-12).sum())) / (len(D) + 1) for j in range(len(v))]
    fp = cc.family_p(v, D, dmin)[1]
    chk = cc.check_p(prep, sets, v, 60, rng) if fp <= wp.LEAD_P else None
    cases.append({**info, "scores": [round(x, 3) for x in v], "p per type": [round(x, 4) for x in pt], "family p": fp,
                  "check p": chk, "lead": bool(chk is not None and chk <= .05)})
out = {"family": a.family, "cell": a.cell, "types": prep.types, "cases": cases}
(ROOT / f"results/wheel_diag_{a.family}_{a.cell}.json").write_text(json.dumps(out, indent=0), encoding="utf-8")
P = np.array([c["p per type"] for c in cases])
print(a.family, a.cell, "n", len(cases), "passes chance test", sum(c["family p"] <= wp.LEAD_P for c in cases), "lead",
      sum(c["lead"] for c in cases), "per type p<=.01", dict(zip(prep.types, (P <= .01).mean(0).round(2))))
if a.cell == "page_run":
    for s in prep.sets:
        g = defaultdict(list)
        for c in cases:
            g[tuple(c[s])[0]].append(c)
        for p, x in sorted(g.items()):
            print("  ", s, p, "mean length", np.mean([c[s][1] for c in x]).round(1), "n", len(x), "leads", sum(c["lead"] for c in x),
                  "median scores", np.median([c["scores"] for c in x], 0).round(3))
