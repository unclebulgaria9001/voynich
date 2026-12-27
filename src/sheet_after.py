"""Looks underneath the sheet test result, AFTER the one run. Not part of the plan; not counted as plan tests.

(a) sheet-by-sheet values, leave one sheet out, leave one gathering out
(b) Currier A and Currier B apart
(c) same depth in different gatherings (herbal A, scribe 1, 8-leaf gatherings only)
(d) pages: same side of the flat sheet, against the other side, against the two sides of one leaf

Open pages only, through the loader (via sheet_recount). Writes results/sheet_after.json.
"""
import json
import math
import random
import sys
from collections import defaultdict
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import sheet_recount as R  # noqa: E402
from loader import load  # noqa: E402

NSHUF = 10000
SEED = 777001
num = lambda s: int(s[1:])  # noqa: E731


def c1_p(L, blocks, val, keep, rng, nshuf=NSHUF):
    """C1 restricted to sheets whose first leaf is in keep; shuffles as in the plan."""
    def mean_c1(perm):
        _, _, det = R.stats(L, blocks, val, perm)
        xs = [x for a, c, d, x, n in det if a in keep]
        return sum(xs) / len(xs), len(xs)
    obs, n = mean_c1({})
    sb = {b: sorted(ls, key=num) for b, ls in blocks.items() if len(ls) >= 3}
    ge = 0
    for _ in range(nshuf):
        perm = {}
        for b, ls in sb.items():
            sh = ls[:]
            rng.shuffle(sh)
            perm[b] = dict(zip(ls, sh))
        if mean_c1(perm)[0] >= obs - 1e-12:
            ge += 1
    return dict(sheets=n, observed=obs, at_or_above=ge, p=(1 + ge) / (1 + nshuf))


def main():
    L, blocks, ntype, raw, cm, cs = R.build(SEED, "pooled")
    _, _, det = R.stats(L, blocks, cm, {})
    rng = random.Random(SEED + 5)
    out = {"note": "after the run, not part of the plan", "shuffles": NSHUF}

    # (a) per sheet
    rows = []
    for a, c, d, x, n in det:
        b = (L[a]["quire"], L[a]["section"], L[a]["lang"], L[a]["hand"])
        ls = sorted(blocks[b], key=num)
        vals = sorted(((cm[(p, q)] if (p, q) in cm else cm[(q, p)]), (p, q)) for p, q in combinations(ls, 2))
        rank = 1 + sum(1 for v, pq in vals if v > (cm[(a, c)]))
        rows.append(dict(sheet=L[a]["sheet"], a=a, b=c, gathering=L[a]["quire"], section=L[a]["section"],
                         style=L[a]["lang"], scribe=L[a]["hand"], distance=d, c1=x, rank=rank, pairs=len(vals)))
    out["per_sheet"] = rows
    out["positive"] = sum(r["c1"] > 0 for r in rows)
    out["top_of_block"] = sum(r["rank"] == 1 for r in rows)
    firsts = [r["a"] for r in rows]
    out["all"] = c1_p(L, blocks, cm, set(firsts), rng)
    out["leave_one_sheet_out"] = {}
    for f in firsts:
        out["leave_one_sheet_out"][f] = c1_p(L, blocks, cm, set(firsts) - {f}, rng, 2000)
    out["leave_one_gathering_out"] = {}
    for g in sorted({r["gathering"] for r in rows}):
        keep = {r["a"] for r in rows if r["gathering"] != g}
        out["leave_one_gathering_out"][g] = c1_p(L, blocks, cm, keep, rng, 2000)
    # (b) style
    out["style_A"] = c1_p(L, blocks, cm, {r["a"] for r in rows if r["style"] == "A"}, rng)
    out["style_B"] = c1_p(L, blocks, cm, {r["a"] for r in rows if r["style"] == "B"}, rng)

    # (c) same depth in different gatherings: herbal A scribe 1, gatherings of 8 leaves
    hl = [k for k, v in L.items() if v["section"] == "herbal" and v["lang"] == "A" and v["hand"] == "1"
          and v["quire"] in (1, 2, 3, 4, 5, 7)]
    tab = R.table()
    depth = {k: int(tab[k]["sheet_in_quire"]) for k in hl}
    samples = {}
    rs = random.Random(SEED + 9)
    n = ntype[("herbal", "A", "1")]
    for k in sorted(hl, key=num):
        samples[k] = [R.feats(rs.sample(L[k]["words"], n)) for _ in range(R.NSAMP)]
    pv = {}
    for a, c in combinations(sorted(hl, key=num), 2):
        m = {}
        for meas in R.MAIN:
            vs = []
            for i in range(R.NSAMP):
                x, y = samples[a][i][meas], samples[c][i][meas]
                vs.append(len(x & y) / len(x | y) if meas == "vocab" else R.jsd_sim(x, y))
            m[meas] = sum(vs) / R.NSAMP
        pv[(a, c)] = m
    z = defaultdict(float)
    for meas in R.MAIN:
        xs = [m[meas] for m in pv.values()]
        mu = sum(xs) / len(xs)
        sd = math.sqrt(sum((x - mu) ** 2 for x in xs) / len(xs))
        for k, m in pv.items():
            z[k] += (m[meas] - mu) / sd / 4
    gq = defaultdict(list)
    for k in hl:
        gq[L[k]["quire"]].append(k)
    gq = {g: sorted(v, key=num) for g, v in gq.items()}

    def kinds(perm):
        s = defaultdict(list)
        for a, c in combinations(sorted(hl, key=num), 2):
            x, y = perm.get(a, a), perm.get(c, c)
            v = z[(x, y)] if (x, y) in z else z[(y, x)]
            same_g = L[a]["quire"] == L[c]["quire"]
            if same_g and L[a]["conj"] == c:
                s["same sheet"].append(v)
            elif same_g:
                s["same gathering, other sheet"].append(v)
            elif depth[a] == depth[c]:
                s["other gathering, same depth"].append(v)
            else:
                s["other gathering, other depth"].append(v)
        return {k: sum(v) / len(v) for k, v in s.items()}, {k: len(v) for k, v in s.items()}

    obs, counts = kinds({})
    stat = lambda o: o["other gathering, same depth"] - o["other gathering, other depth"]  # noqa: E731
    stat2 = lambda o: o["same sheet"] - o["other gathering, same depth"]  # noqa: E731
    ge = ge2 = 0
    for _ in range(NSHUF):
        perm = {}
        for g, ls in gq.items():
            sh = ls[:]
            rng.shuffle(sh)
            perm.update(zip(ls, sh))
        o, _ = kinds(perm)
        ge += stat(o) >= stat(obs) - 1e-12
        ge2 += stat2(o) >= stat2(obs) - 1e-12
    out["depth"] = dict(leaves=len(hl), means=obs, pairs=counts,
                        same_depth_minus_other_depth=stat(obs), p_depth=(1 + ge) / (1 + NSHUF),
                        same_sheet_minus_same_depth=stat2(obs), p_sheet_over_depth=(1 + ge2) / (1 + NSHUF))

    # (c2) inside the test's own blocks: likeness by how many sheets apart two leaves sit (0 = same sheet),
    # each pair's value minus its block's average. Smooth outer-to-inner drift predicts 1 > 2 > 3.
    prof = {"all": defaultdict(list), "A": defaultdict(list), "B": defaultdict(list)}
    for b, ls in blocks.items():
        if len(ls) < 3 or not any(L[x]["conj"] in ls for x in ls):
            continue
        ps = list(combinations(ls, 2))
        vals = {p: (cm[p] if p in cm else cm[p[::-1]]) for p in ps}
        mu = sum(vals.values()) / len(vals)
        for (x, y), v in vals.items():
            dd = abs(int(tab[x]["sheet_in_quire"]) - int(tab[y]["sheet_in_quire"]))
            for k in ("all", L[x]["lang"]):
                prof[k][dd].append(v - mu)
    out["depth_profile"] = {k: {str(d): dict(mean=sum(v) / len(v), pairs=len(v)) for d, v in sorted(p.items())}
                            for k, p in prof.items()}

    # (d) pages of one sheet
    pages = load()
    pw = defaultdict(list)
    for p in pages:
        if p.leaf in L:
            w = [x for ln in p.lines if ln.kind[:1] == "P" for x in ln.words]
            pw[p.name] += w
    sheets = []
    for r in rows:
        a, c = r["a"], r["b"]
        need = [a + "r", a + "v", c + "r", c + "v"]
        if all(x in pw and pw[x] for x in need):
            sheets.append((r, need))
    out["pages_names_ok"] = len(sheets)
    # page sample size per style type: shortest page among these sheets in that type, capped at 200
    pn = {}
    for r, need in sheets:
        t = (r["section"], r["style"], r["scribe"])
        pn[t] = min([pn.get(t, 10 ** 9)] + [len(pw[x]) for x in need])
    pn = {t: min(v, 200) for t, v in pn.items()}
    rs = random.Random(SEED + 11)
    pairv = {}
    for r, need in sheets:
        t = (r["section"], r["style"], r["scribe"])
        smp = {x: [R.feats(rs.sample(pw[x], pn[t])) for _ in range(R.NSAMP)] for x in need}
        for x, y in combinations(need, 2):
            m = {}
            for meas in R.MAIN:
                vs = []
                for i in range(R.NSAMP):
                    u, v = smp[x][i][meas], smp[y][i][meas]
                    vs.append(len(u & v) / len(u | v) if meas == "vocab" else R.jsd_sim(u, v))
                m[meas] = sum(vs) / R.NSAMP
            pairv[(x, y)] = (t, m)
    # z within each type (page sample sizes differ by type)
    zp = defaultdict(float)
    for t in pn:
        ks = [k for k, (tt, _) in pairv.items() if tt == t]
        for meas in R.MAIN:
            xs = [pairv[k][1][meas] for k in ks]
            mu = sum(xs) / len(xs)
            sd = math.sqrt(sum((x - mu) ** 2 for x in xs) / len(xs)) or 1.0
            for k in ks:
                zp[k] += (pairv[k][1][meas] - mu) / sd / 4

    def g(x, y):
        return zp[(x, y)] if (x, y) in zp else zp[(y, x)]
    per = []
    for r, (ar, av, cr, cv) in sheets:
        same_side = (g(ar, cv) + g(av, cr)) / 2      # outer face: first recto + second verso; inner face: first verso + second recto
        cross_side = (g(ar, cr) + g(av, cv)) / 2     # other leaf, opposite face
        same_leaf = (g(ar, av) + g(cr, cv)) / 2      # recto and verso of one leaf
        per.append(dict(sheet=r["sheet"], same_side=same_side, cross_side=cross_side, same_leaf=same_leaf))
    mean = lambda k: sum(p[k] for p in per) / len(per)  # noqa: E731
    obs = {k: mean(k) for k in ("same_side", "cross_side", "same_leaf")}
    # exact-style null: permute the 4 pages of each sheet; the three pairings land in random order
    tests = {"same_side_minus_cross_side": ("same_side", "cross_side"),
             "same_leaf_minus_other_leaf": ("same_leaf", None)}
    res = {}
    for name, (k1, k2) in tests.items():
        def st(ps):
            if k2:
                return sum(p[0] - p[1] for p in ps) / len(ps)
            return sum(p[2] - (p[0] + p[1]) / 2 for p in ps) / len(ps)
        trip = [(p["same_side"], p["cross_side"], p["same_leaf"]) for p in per]
        o = st(trip)
        ge = 0
        for _ in range(NSHUF):
            sh = []
            for tr in trip:
                t = list(tr)
                rng.shuffle(t)
                sh.append(t)
            ge += st(sh) >= o - 1e-12
        res[name] = dict(observed=o, p=(1 + ge) / (1 + NSHUF),
                         sheets_positive=sum((p[k1] - (p[k2] if k2 else (p["same_side"] + p["cross_side"]) / 2)) > 0
                                             for p in per))
    out["pages"] = dict(sheets=len(per), page_sample=dict(("/".join(t), v) for t, v in pn.items()), means=obs,
                        tests=res, per_sheet=per)
    (ROOT / "results/sheet_after.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k not in ("per_sheet",)}, indent=1)[:6000])


if __name__ == "__main__":
    main()
