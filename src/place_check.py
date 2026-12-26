"""Second look at place_run.py part a (stems) and e (previous word), done a different way.

The shuffle inside (page, stem) in place_run.py is strict: a stem seen once on a page cannot move, so the
"expected" r creeps toward the seen r whenever stems rarely repeat on a page (most of all in Currier A, with its
short pages). Here, three other ways:

  1  shuffle among tokens of the same stem across the whole Currier language (and inside a section), then take
     the page means out as before
  2  logistic fits with page terms, with and without a term for every stem (and for the previous word's last
     sign): the slope of relative place in the line, in log-odds from the left end to the right end
  3  stem by stem, as Feaster (2022) did with word pairs: for stems with enough of both forms, is the second
     form's mean place to the right of the first form's?
  4  the drift with the first TWO and last TWO words of each line left out

    python -I src/place_check.py
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, load
from place_run import MAIN, collect, text_lines_from_pages, gid, demean, logit_fit, place_test, rnd

SEED = 20261227
N = 1000
OUT = ROOT / "results" / "place_check.json"


def wide_stem_null(T, rng, within=("stem",)):
    pg = gid(T["page"])
    x, y = T["x"], T["v"]
    xd = demean(x, pg)
    sx = np.sqrt((xd ** 2).sum())

    def r_of(yy):
        yd = demean(yy, pg)
        return float(xd @ yd / (sx * np.sqrt((yd ** 2).sum())))
    obs = r_of(y)
    g = gid(*[T[c] for c in within])
    order = np.argsort(g, kind="stable")
    rs = np.empty(N)
    for k in range(N):
        perm = np.lexsort((rng.random(len(g)), g))
        ys = np.empty_like(y)
        ys[order] = y[perm]
        rs[k] = r_of(ys)
    m, sd = rs.mean(), rs.std()
    return {"r seen": rnd(obs), "r expected": rnd(m), "r left over": rnd(obs - m), "z": rnd((obs - m) / sd, 1),
            "share of the seen r left over": rnd((obs - m) / obs, 2)}


def fe(col, min_count=2):
    vals, counts = np.unique(col, return_counts=True)
    keep = set(vals[counts >= min_count])
    lab = np.array([v if v in keep else "__rare__" for v in col])
    g = gid(lab)
    M = np.zeros((len(col), g.max() + 1))
    M[np.arange(len(col)), g] = 1.0
    return M


def slopes(T):
    y, x = T["v"], T["x"]
    P = fe(T["page"], 1)
    S = fe(T["stem"])
    V = fe(T["prev"], 5)
    xc = (x - x.mean())[:, None]
    out = {}
    for name, parts in (("page terms only", [P]), ("page and stem terms", [P, S[:, 1:]]),
                        ("page and previous-last-sign terms", [P, V[:, 1:]]),
                        ("page, stem and previous-last-sign terms", [P, S[:, 1:], V[:, 1:]])):
        X0 = np.hstack(parts)
        ll0, _ = logit_fit(X0, y, ridge=1e-2)
        ll1, beta = logit_fit(np.hstack([X0, xc]), y, ridge=1e-2)
        out[name] = {"slope of relative place (log-odds, left end to right end)": rnd(beta[-1]),
                     "gain in log-likelihood from adding place": rnd(ll1 - ll0, 1), "terms": int(X0.shape[1])}
    return out


def by_stem(T, min_each=5):
    d = defaultdict(lambda: ([], []))
    for s, v, x in zip(T["stem"], T["v"], T["x"]):
        d[s][int(v)].append(x)
    rows = []
    for s, (a, b) in d.items():
        if len(a) >= min_each and len(b) >= min_each:
            rows.append((s, len(a), len(b), float(np.mean(b) - np.mean(a))))
    rows.sort(key=lambda r: -(r[1] + r[2]))
    pos = sum(r[3] > 0 for r in rows)
    w = np.array([1 / (1 / r[1] + 1 / r[2]) for r in rows])
    diffs = np.array([r[3] for r in rows])
    # sign test, two-sided
    from math import comb
    n = len(rows)
    k = min(pos, n - pos)
    p = min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n) if n else None
    return {"stems with at least %d of each form" % min_each: n,
            "stems where the second form sits further right": pos,
            "sign test p (two-sided)": None if p is None else float(f"{p:.2g}"),
            "weighted mean difference in place (second form minus first)": rnd((w * diffs).sum() / w.sum()) if n else None,
            "largest ten (stem, first form n, second form n, difference)": [(s, a, b, rnd(dd)) for s, a, b, dd in rows[:10]]}


def main():
    rng = np.random.default_rng(SEED)
    pages = load()
    out = {}
    for lang in ("B", "A"):
        lines = text_lines_from_pages(pages, lang)
        for name, fn in MAIN.items():
            T = collect(lines, fn)
            pgs = gid(T["page"], T["stem"])
            movable = np.bincount(pgs)[pgs] >= 2
            key = f"{name}, Currier {lang}"
            res = {"share of words whose stem comes again on the same page": rnd(movable.mean()),
                   "1 shuffled among the same stem across the Currier language": wide_stem_null(T, rng, ("stem",)),
                   "1 shuffled among the same stem inside a section": wide_stem_null(T, rng, ("section", "stem")),
                   "1 shuffled among the same stem and the same previous last sign, across the language":
                       wide_stem_null(T, rng, ("stem", "prev")),
                   "2 logistic slopes": slopes(T),
                   "3 stem by stem": by_stem(T)}
            T2 = collect(lines, fn, cut=2)
            res["4 first two and last two words left out"] = place_test(T2, rng, nulls=("page",))
            out[key] = res
            print(key, json.dumps(res)[:900], flush=True)
    OUT.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
