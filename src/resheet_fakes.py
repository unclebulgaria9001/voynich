"""Proof on fake books for RESHEET-PLAN.md. Real sheet structure, made-up habits and made-up label placing.

Items 1, 2, 3a: every page keeps its real number of cases; each case is drawn from one chance per page:
  logit = overall rate + group effect + sheet part + page part. sheet and page parts share a fixed spread (published in
  results/hands2.json, "page-to-page variance beyond token noise"); RHO is the sheet's share of it.
  Group effects follow the published section, scribe or contrast pattern, scaled until the OLD statistic averages the
  published number. No real page rate is used.
Item 3b: ten made-up habits a page = group + sheet + page parts; scaled until the old accuracy averages the published one.
Item 4: a page's fake labels are drawn from the label words of OTHER sheets, leaning (when planted) to words found in
  the page's own text or in its sheet's text. The pages' texts are real, the label placing never is.

    python -I src/resheet_fakes.py <part> <fakes>      part: rates | guess | labels
"""
import json
import sys
import zlib
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import resheet_core as rc
from loader import ROOT, load

SEED = 20261230
SHUF = 999
MARKS = (0.05, 0.01, 0.05 / 10)
TAU2 = {"-ain / -aiin": 0.01552, "one e / two e": 0.00607, "k / t": 0.00489, "ch / sh": 0.00511}
# published patterns: results/section.json, results/a_settings.json, results/hands.json, HANDS2.md step 3
SEC_B = {"-ain / -aiin": dict(zip("htbcs", (.76, .80, .48, .75, .62))), "one e / two e": dict(zip("htbcs", (.21, .26, .30, .30, .43))),
         "k / t": dict(zip("htbcs", (.31, .38, .30, .55, .34))), "ch / sh": dict(zip("htbcs", (.25, .40, .43, .28, .26)))}
SEC_A = {"t": .34, "h": .48, "s": .39, "p": .25}
HANDS = {"one e / two e": {"2": .294, "3": .446, "5": .233}, "ch / sh": {"2": .379, "3": .276, "4": .188, "5": .373}}
IN_HAND = {"1h": 0, "1p": -.19, "1t": -.16, "2b": 0, "2c": .20, "2h": -.14, "2t": .11, "3h": 0, "3s": 0, "5h": 0, "5t": -.06,
           "4a": 0, "4c": .16}
PUB = {"1 B -ain / -aiin": .324, "1 B one e / two e": .464, "1 B k / t": .217, "1 B ch / sh": .367, "1 A k / t": .246,
       "2 one e / two e": .412, "2 ch / sh": .186, "3a k / t": .248}
PUB_P = {"1 B -ain / -aiin": .0015, "1 B one e / two e": .0005, "1 B k / t": .0045, "1 B ch / sh": .0005, "1 A k / t": .0005,
         "2 one e / two e": .0005, "2 ch / sh": .014, "3a k / t": .001}
LETTER = {"herbal": "h", "text only": "t", "balneological": "b", "cosmological": "c", "stars": "s", "pharmaceutical": "p",
          "astronomical": "a"}


def seed(*a):
    return np.random.default_rng([SEED, zlib.crc32(repr(a).encode())])


def logit(p):
    return np.log(p / (1 - p))


def pattern(name, it):
    """Rate per page that follows the published pattern (group effect only) and the overall rate."""
    labs = [it["names"][l] for l in it["lab"]]
    if name.startswith("1 B"):
        r = np.array([SEC_B[it["switch"]][LETTER[l]] for l in labs])
    elif name.startswith("1 A"):
        r = np.array([SEC_A[LETTER[l]] for l in labs])
    elif name.startswith("2"):
        r = np.array([HANDS[it["switch"]][l] for l in labs])
    else:
        r = .40 + np.array([IN_HAND.get(s + LETTER[l], 0) for s, l in zip(it["strat"], labs)])
    return logit(r), float(np.average(r))


def fake_rates(it, F, rho, group, tau, mu, rng, quire=None):
    units = sorted(set(it["unit"]))
    u = np.array([units.index(x) for x in it["unit"]])
    n = len(u)
    if quire is not None:                                            # shared by a whole gathering instead of a sheet
        q = sorted(set(quire))
        u = np.array([q.index(x) for x in quire])
        units = q
    e = np.sqrt(rho) * rng.normal(size=(F, len(units)))[:, u] + np.sqrt(1 - rho) * rng.normal(size=(F, n))
    p = 1 / (1 + np.exp(-(mu + group + tau * e)))
    return rng.binomial(it["cases"], p) / it["cases"]


def same_size_perms(it, n, rng):
    """The audit's first idea, shown for comparison: whole label blocks swapped only between units with the same number
    of usable pages, mixed units included."""
    g = {}
    for k, (st, u) in enumerate(zip(it["strat"], it["unit"])):
        g.setdefault((st, u), []).append(k)
    cl = {}
    for (st, _u), ks in g.items():
        cl.setdefault((st, len(ks)), []).append(np.array(ks))
    out = np.tile(it["lab"], (n, 1))
    for v in cl.values():
        for r in range(n):
            for ks, j in zip(v, rng.permutation(len(v))):
                out[r, ks] = it["lab"][v[j]]
    return out


def stat(it, X, L):
    if it["kind"] == "share":
        return rc.share_stats(X, L, it["w"], len(it["names"]))
    return rc.extra_stats(X, L, it["strat_code"])


def summary(p):
    d = {f"p<={m:g}": round(float((p <= m).mean()), 3) for m in MARKS}
    d["p"] = [round(float(x), 4) for x in p]
    return d


def rates(F):
    pages = load()
    items, _un = rc.build(pages)
    out = {}
    for name, it in items.items():
        if it["kind"] == "guess":
            continue
        quire = [pages[i].quire for i in it["idx"]]
        lg, mean = pattern(name, it)
        mu = logit(mean)
        tau = TAU2[it["switch"]] ** .5 / (mean * (1 - mean))
        obs = it["lab"][None, :]
        new = rc.sheet_perms(it, SHUF, seed(name, "new"))
        old = rc.page_perms(it, 1999, seed(name, "old"))
        siz = same_size_perms(it, SHUF, seed(name, "size"))
        res = {"arrangements": rc.arrangements(it), "published": PUB[name], "tau (logit)": round(tau, 3), "cells": {}}
        for cell, rho, planted, q in (("sheet 0.3, no group effect", .3, 0, None), ("sheet 0.5, no group effect", .5, 0, None),
                                      ("sheet 0.8, no group effect", .8, 0, None), ("gathering 0.5, no group effect", .5, 0, quire),
                                      ("sheet 0.3, published size", .3, 1, None), ("sheet 0.5, published size", .5, 1, None)):
            c = 0.0
            if planted:                                              # scale the pattern to the published number
                lo, hi = 0.0, 3.0
                for _ in range(12):
                    c = (lo + hi) / 2
                    m = stat(it, fake_rates(it, 400, rho, c * (lg - mu), tau, mu, seed(name, "cal", rho)), obs).mean()
                    lo, hi = (c, hi) if m < PUB[name] else (lo, c)
            X = fake_rates(it, F, rho, c * (lg - mu), tau, mu, seed(name, cell), q)
            o = stat(it, X, obs)[0]
            r = {"pattern scale": round(c, 3), "mean statistic": round(float(o.mean()), 3),
                 "new": summary(rc.pval(stat(it, X, new), o)), "old": summary(rc.pval(stat(it, X, old), o)),
                 "same-size swap": summary(rc.pval(stat(it, X, siz), o))}
            r["old at published p"] = round(float((np.array(r["old"]["p"]) <= PUB_P[name]).mean()), 4)
            res["cells"][cell] = r
            print(name, "|", cell, "| c", r["pattern scale"], "stat", r["mean statistic"], "| new",
                  [r["new"][f"p<={m:g}"] for m in MARKS], "| old", [r["old"][f"p<={m:g}"] for m in MARKS],
                  r["old at published p"], "| same-size", [r["same-size swap"][f"p<={m:g}"] for m in MARKS], flush=True)
        out[name] = res
    return out


def guess(F):
    it = rc.build(load())[0]["3b guess"]
    G = len(it["names"])
    units = sorted(set(it["unit"]))
    u = np.array([units.index(x) for x in it["unit"]])
    h = it["strat_code"]
    new, old = rc.sheet_perms(it, 499, seed("g", "new")), rc.page_perms(it, 999, seed("g", "old"))
    Ls, Lp = rc.leave_matrix(it), rc.leave_matrix(it, False)

    def fake(rho, c, rng):
        X = .3 * rng.normal(size=(h.max() + 1, 10))[h] + c * rng.normal(size=(G, 10))[it["lab"]]
        return X + np.sqrt(rho) * rng.normal(size=(len(units), 10))[u] + np.sqrt(1 - rho) * rng.normal(size=(len(u), 10))
    out = {"arrangements": rc.arrangements(it), "published": .519, "shuffles": "499 new, 999 old", "cells": {}}
    for cell, rho, planted in (("sheet 0.3, no group effect", .3, 0), ("sheet 0.5, no group effect", .5, 0),
                               ("sheet 0.8, no group effect", .8, 0),
                               ("sheet 0.3, published size", .3, 1), ("sheet 0.5, published size", .5, 1)):
        c = 0.0
        if planted:
            lo, hi = 0.0, 2.0
            for _ in range(9):
                c = (lo + hi) / 2
                rg = seed("gcal", rho)
                m = np.mean([rc.guess_acc(fake(rho, c, rg), it["lab"], Lp, G) for _ in range(200)])
                lo, hi = (c, hi) if m < .519 else (lo, c)
        rg, pn, po, an, ao, nn = seed("g", cell), [], [], [], [], []
        for _ in range(F):
            X = fake(rho, c, rg)
            a, b = rc.guess_acc(X, it["lab"], Ls, G), rc.guess_acc(X, it["lab"], Lp, G)
            na = np.array([rc.guess_acc(X, l, Ls, G) for l in new])
            nb = np.array([rc.guess_acc(X, l, Lp, G) for l in old])
            pn.append(rc.pval(na, a)); po.append(rc.pval(nb, b)); an.append(a); ao.append(b); nn.append(nb.mean())
        r = {"scale": round(c, 3), "mean accuracy, sheet left out": round(np.mean(an), 3), "mean accuracy, old": round(np.mean(ao), 3),
             "old shuffled accuracy": round(np.mean(nn), 3), "new": summary(np.array(pn)), "old": summary(np.array(po)),
             "old at published p": round(float((np.array(po) <= .001).mean()), 4)}
        out["cells"][cell] = r
        print(cell, {k: (v if not isinstance(v, dict) else [v[f"p<={m:g}"] for m in MARKS]) for k, v in r.items()}, flush=True)
    return {"3b guess": out}


def labels(F):
    L = rc.Labels(load())
    n = len(L.idx)
    pools = [L.C[L.unit != L.unit[p]].sum(0) for p in range(n)]
    Hc = L.H - L.base[None, :]
    same = (L.unit[:, None] == L.unit[None, :]) & (L.group[:, None] == L.group[None, :])
    own_t = Hc.T                                                      # pages x types: found in own text
    sheet_t = (same @ Hc.T) / same.sum(1)[:, None]                    # found in the sheet's texts, averaged
    rgf = seed("clump")
    cls = rgf.integers(0, 12, size=L.C.shape[1])                        # 12 made-up word families, for clumped labels
    secp = np.array([[L.H[:, np.where(L.section == s)[0]].mean(1)] for s in L.section])[:, 0, :]   # pages x types
    P4a, P4b = L.perms("sheet", SHUF, seed("4a")), L.perms("section", SHUF, seed("4b"))
    lab_pages = np.where(L.N > 0)[0]
    own_sec = []                                                      # same section, other sheets; whole book if too few
    for p in range(n):
        c = L.C[(L.unit != L.unit[p]) & (L.section == L.section[p])].sum(0)
        own_sec.append(c if c.sum() >= 30 else pools[p])

    def fake(bp, bs, kind, rng):
        C = np.zeros_like(L.C)
        for p in lab_pages:
            w = (own_sec if kind == "section" else pools)[p] * np.exp(bp * own_t[p] + bs * sheet_t[p])
            if kind == "clump":
                w = w * np.exp(rng.normal(size=12))[cls]
            C[p] = rng.multinomial(int(L.N[p]), w / w.sum())
        return C

    def lift(bp, bs, k, tag):
        rg = seed("lcal", tag)
        v = []
        for _ in range(k):
            C = fake(bp, bs, "", rg)
            v.append((C * L.H.T).sum() / (C * secp).sum())
        return float(np.mean(v))

    pub = json.loads((ROOT / "results" / "labelref.json").read_text(encoding="utf-8"))["groups"][0]["page"]["near"]
    target = pub["observed"] / pub["null_mean"]
    big = L.N == L.N.max()
    out = {"arrangements 4a": L.arrangements("sheet"), "arrangements 4b": L.arrangements("section"),
           "published lift": round(target, 3), "label words on the page with most labels": int(L.N.max()),
           "expected catch of that page's text": round(float(L.base[big][0]), 3),
           "expected catch, average labelled page": round(float(L.base[lab_pages].mean()), 3), "cells": {}}
    print({k: v for k, v in out.items() if k != "cells"}, flush=True)

    def solve(f):
        lo, hi = 0.0, 4.0
        for _ in range(11):
            c = (lo + hi) / 2
            lo, hi = (c, hi) if lift(*f(c), 100, "s") < target else (lo, c)
        return (lo + hi) / 2
    bp, bh, bq = solve(lambda c: (c, 0)), solve(lambda c: (c, c)), solve(lambda c: (c, 2 * c))
    for cell, a, b, kind in (("nothing", 0, 0, ""), ("nothing, labels from own section", 0, 0, "section"),
                             ("clumped labels, no tie", 0, 0, "clump"),
                             ("sheet tie 0.5", 0, .5, ""), ("sheet tie 1", 0, 1, ""), ("sheet tie 2", 0, 2, ""),
                             ("sheet tie 1, labels from own section", 0, 1, "section"),
                             ("page tie, published lift", bp, 0, ""), ("page tie on a sheet tie, published lift", bh, bh, ""),
                             ("page tie on a double sheet tie, published lift", bq, 2 * bq, "")):
        rg = seed("l", cell)
        ps = {k: [] for k in ("4a", "4b", "4a unfair", "4b unfair", "old")}
        lf = []
        for _ in range(F):
            C = fake(a, b, kind, rg)
            A, bs_ = C @ L.H, L.catch(C)                              # worked out from the fake labels, as the real run does
            me = np.arange(n)[None, :]
            for k, P, fair in (("4a", P4a, True), ("4b", P4b, True), ("4a unfair", P4a, False), ("4b unfair", P4b, False)):
                ps[k].append(rc.pval(L.stat(A, P, fair, bs_), L.stat(A, me, fair, bs_)[0]))
            q = np.repeat(secp[lab_pages].ravel(), C[lab_pages].ravel().astype(int))
            null = (rg.random((1999, len(q)), dtype=np.float32) < q.astype(np.float32)).sum(1)
            o = np.trace(A)
            ps["old"].append(rc.pval(null, o))
            lf.append(o / q.sum())
        r = {"lean to own text": round(a, 3), "lean to sheet text": round(b, 3), "old lift": round(float(np.mean(lf)), 3),
             **{k: summary(np.array(v)) for k, v in ps.items()}}
        r["old at published p"] = round(float((np.array(ps["old"]) <= .0005).mean()), 4)
        out["cells"][cell] = r
        print(cell, r["old lift"], round(a, 2), round(b, 2), {k: [r[k][f"p<={m:g}"] for m in MARKS] for k in ps},
              r["old at published p"], flush=True)
    return {"4 labels": out}


if __name__ == "__main__":
    part, F = sys.argv[1], int(sys.argv[2])
    res = {"rates": rates, "guess": guess, "labels": labels}[part](F)
    tag = "" if len(sys.argv) < 4 else "_" + sys.argv[3]
    (ROOT / "results" / f"resheet_proof_{part}{tag}.json").write_text(
        json.dumps({"fakes per cell": F, "shuffles": SHUF, "seed": SEED, "items": res}), encoding="utf-8")
