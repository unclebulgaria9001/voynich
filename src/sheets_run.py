"""Do a page's spelling settings go with the section of the book, the place in the book, or the folded sheet?

Four page settings (PAGETAIL.md), pages with 15 or more cases, page rates weighted equally. Currier B, then A.
Structure: data/structure/bifolios.tsv (src/structure_build.py). Sections with fewer than 4 usable pages are left out.

1. Section against place in the book. Trend = cubic polynomial in folio number.
   - section beyond trend: share of the variation left after the trend that section dummies explain;
     null = section labels moved as whole runs (the runs of same-section pages keep their place, the labels are
     dealt at random among the runs), 2,000 times
   - trend inside sections: share of the variation left after section means that the trend explains;
     null = pages shuffled inside each section, 2,000 times
2. Sheet test, section means taken out. Leaf value = mean of its pages' leftovers. Foldout leaves left out.
   - conjugate leaves (two leaves of one sheet) against other pairs of leaves in the same quire;
     statistic = correlation over pairs, then the mean over the four settings;
     null = leaves shuffled inside their quire (all four settings move together), 5,000 times
   - same leaf (front against back), for comparison; null = page leftovers shuffled, 5,000 times
   - same face of the sheet (e.g. f33r with f40v) against the other face (f33r with f40r)
   - power: simulated leftovers with a true conjugate correlation rho, same pairs, same test
3. Quire joins: inside one section, the jump in rate from the last page of a quire to the first page of the next,
   against the jump between a verso and the next recto inside a quire (both pages present and next to each other).

    python -I src/sheets_run.py
"""
import csv
import json
import math
import random
import re
import sys
from collections import defaultdict
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pagetail_run as pt
from loader import ROOT, load

SEED, N, NS, MIN_SEC = 20261228, 2000, 5000, 4
SW = list(pt.SWITCHES)


def structure():
    with open(ROOT / "data" / "structure" / "bifolios.tsv", encoding="utf-8") as f:
        return {r["folio"]: r for r in csv.DictReader(f, delimiter="\t")}


def position(name):
    if name == "fRos":
        return 85.9
    m = re.match(r"f(\d+)([rv])(\d?)", name)
    return int(m.group(1)) + (0.5 if m.group(2) == "v" else 0) + (int(m.group(3) or 0) * 0.05)


# ---------- small linear algebra (least squares by normal equations) ----------
def solve(a, b):
    n = len(a)
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for c in range(n):
        piv = max(range(c, n), key=lambda r: abs(m[r][c]))
        if abs(m[piv][c]) < 1e-12:
            return None
        m[c], m[piv] = m[piv], m[c]
        for r in range(n):
            if r != c:
                f = m[r][c] / m[c][c]
                for k in range(c, n + 1):
                    m[r][k] -= f * m[c][k]
    return [m[i][n] / m[i][i] for i in range(n)]


def rss(X, y):
    k = len(X[0])
    xtx = [[sum(r[i] * r[j] for r in X) for j in range(k)] for i in range(k)]
    xty = [sum(r[i] * v for r, v in zip(X, y)) for i in range(k)]
    beta = solve(xtx, xty)
    if beta is None:                                   # drop dependent columns one by one
        return rss([r[:-1] for r in X], y)
    return sum((v - sum(b * x for b, x in zip(beta, r))) ** 2 for r, v in zip(X, y))


def design(pos, secs, use_trend, use_sec, deg=3):
    lo, hi = min(pos), max(pos)
    labels = sorted(set(secs))
    X = []
    for p, s in zip(pos, secs):
        t = 2 * (p - lo) / (hi - lo) - 1
        row = [1.0]
        if use_trend:
            row += [t ** d for d in range(1, deg + 1)]
        if use_sec:
            row += [1.0 if s == l else 0.0 for l in labels[1:]]
        X.append(row)
    return X


def part1(pos, secs, y, rng, deg=3):
    tot = sum((v - sum(y) / len(y)) ** 2 for v in y)
    r_t = rss(design(pos, secs, True, False, deg), y)
    r_s = rss(design(pos, secs, False, True, deg), y)
    r_b = rss(design(pos, secs, True, True, deg), y)
    sec_beyond = (r_t - r_b) / r_t
    trend_inside = (r_s - r_b) / r_s
    # runs of same-section pages in page order
    runs, cur = [], None
    for i, s in enumerate(secs):
        if s != cur:
            runs.append([s, []])
            cur = s
        runs[-1][1].append(i)
    n1 = []
    labs = [r[0] for r in runs]
    for _ in range(N):
        rng.shuffle(labs)
        s2 = [None] * len(y)
        for lab, (_l, idx) in zip(labs, runs):
            for i in idx:
                s2[i] = lab
        rb = rss(design(pos, s2, True, True, deg), y)
        n1.append((r_t - rb) / r_t)
    n2 = []
    bysec = defaultdict(list)
    for i, s in enumerate(secs):
        bysec[s].append(i)
    for _ in range(N):
        y2 = y[:]
        for idx in bysec.values():
            v = [y[i] for i in idx]
            rng.shuffle(v)
            for i, x in zip(idx, v):
                y2[i] = x
        rb = rss(design(pos, secs, True, True, deg), y2)
        n2.append((r_s - rb) / r_s)
    p = lambda obs, null: round((1 + sum(x >= obs - 1e-12 for x in null)) / (len(null) + 1), 4)
    return {"share explained by trend alone": round(1 - r_t / tot, 3), "share explained by section alone": round(1 - r_s / tot, 3),
            "share explained by both": round(1 - r_b / tot, 3),
            "section beyond trend (share of what trend leaves)": round(sec_beyond, 3),
            "  null mean (labels moved as runs)": round(sum(n1) / N, 3), "  p": p(sec_beyond, n1), "section runs": len(runs),
            "trend inside sections (share of what section leaves)": round(trend_inside, 3),
            "  null mean (pages shuffled inside section)": round(sum(n2) / N, 3), "  p ": p(trend_inside, n2)}


def r_of(pairs, val):
    xs = [val[a] for a, b in pairs]
    ys = [val[b] for a, b in pairs]
    if len(pairs) < 3:
        return None
    return pt.corr(xs, ys, [1] * len(pairs)) if len(pairs) >= 5 else corr3(xs, ys)


def corr3(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / math.sqrt(sxx * syy) if sxx > 0 and syy > 0 else None


def mean_ok(v):
    v = [x for x in v if x is not None]
    return sum(v) / len(v) if v else None


def sheet_stats(leafval, conj, other):
    """leafval: setting -> leaf -> leftover. Returns mean r over settings for conjugate and other pairs."""
    rc, ro = [], []
    for s in SW:
        lv = leafval[s]
        rc.append(r_of([(a, b) for a, b in conj if a in lv and b in lv], lv))
        ro.append(r_of([(a, b) for a, b in other if a in lv and b in lv], lv))
    return rc, ro


def ranks(d):
    ks = sorted(d, key=d.get)
    return {k: i for i, k in enumerate(ks)}


def run_lang(pages, lang, st, rng, drop=frozenset({"text only"}), rank=False, full=True):
    res = {"language": lang, "sections left out": sorted(drop), "ranks instead of values": rank}
    rates = {}
    for s, fn in pt.SWITCHES.items():
        rt, _n = pt.page_rates(pt.tokens(pages, lang, fn))
        rates[s] = rt
    # sections with enough pages (any setting)
    seccount = defaultdict(set)
    for s in SW:
        for i in rates[s]:
            seccount[pages[i].section].add(i)
    keep_sec = {k for k, v in seccount.items() if len(v) >= MIN_SEC and k not in drop}
    res["pages with at least one setting, by section"] = {k: len(v) for k, v in seccount.items()}
    res["sections used"] = sorted(keep_sec)
    leaf_of = {i: re.match(r"f\d+", pages[i].name).group() for i in range(len(pages)) if re.match(r"f\d+", pages[i].name)}
    left = {}
    # ---- part 1
    p1 = {}
    for s in SW:
        ps = sorted(i for i in rates[s] if pages[i].section in keep_sec)
        pos = [position(pages[i].name) for i in ps]
        secs = [pages[i].section for i in ps]
        y = [rates[s][i] for i in ps]
        r = {"pages": len(ps)}
        if full:
            r.update(part1(pos, secs, y, rng))
        if full:
          r["check with a degree-5 trend: section beyond trend"] = part1(pos, secs, y, random.Random(SEED + 1), 5)["section beyond trend (share of what trend leaves)"] if len(ps) > 15 else None
        inside = {}
        for sec in sorted(set(secs)):
            idx = [k for k, x in enumerate(secs) if x == sec]
            if len(idx) >= 8:
                xs = [pos[k] for k in idx]
                ys = [y[k] for k in idx]
                obs = corr3(xs, ys)
                null = []
                for _ in range(N):
                    y2 = ys[:]
                    rng.shuffle(y2)
                    null.append(corr3(xs, y2))
                inside[sec] = {"pages": len(idx), "r with folio number": round(obs, 3),
                               "p (two-sided)": round((1 + sum(abs(x) >= abs(obs) - 1e-12 for x in null)) / (N + 1), 4)}
        r["straight-line drift inside each section"] = inside
        p1[s] = r
        means = defaultdict(list)
        for i in ps:
            means[pages[i].section].append(rates[s][i])
        left[s] = {i: rates[s][i] - sum(means[pages[i].section]) / len(means[pages[i].section]) for i in ps}
    res["1. section against place in the book"] = p1
    # ---- part 2: sheets
    ok_leaf = lambda lf: st[lf]["foldout"] == "no"
    leafval = {}
    for s in SW:
        acc = defaultdict(list)
        for i, v in left[s].items():
            lf = leaf_of.get(i)
            if lf and ok_leaf(lf):
                acc[lf].append(v)
        leafval[s] = {lf: sum(v) / len(v) for lf, v in acc.items()}
        if rank:
            leafval[s] = ranks(leafval[s])
    leaves = sorted({lf for s in SW for lf in leafval[s]}, key=lambda x: int(x[1:]))
    byq = defaultdict(list)
    for lf in leaves:
        byq[st[lf]["quire"]].append(lf)
    conj, other = [], []
    for q, lfs in byq.items():
        for a, b in combinations(lfs, 2):
            (conj if st[a]["conjugate"] == b else other).append((a, b))
    dist = lambda pr: abs(int(pr[0][1:]) - int(pr[1][1:]))
    rc, ro = sheet_stats(leafval, conj, other)
    obs_c, obs_d = mean_ok(rc), (None if mean_ok(rc) is None else mean_ok(rc) - mean_ok(ro))
    nc, nd = [], []
    for _ in range(NS):
        perm = {}
        for q, lfs in byq.items():
            sh = lfs[:]
            rng.shuffle(sh)
            perm.update(dict(zip(lfs, sh)))
        lv2 = {s: {lf: leafval[s][perm[lf]] for lf in leaves if perm[lf] in leafval[s]} for s in SW}
        a, b = sheet_stats(lv2, conj, other)
        ma, mb = mean_ok(a), mean_ok(b)
        if ma is not None and mb is not None:
            nc.append(ma)
            nd.append(ma - mb)
    pv = lambda obs, null: None if obs is None or not null else round((1 + sum(x >= obs - 1e-12 for x in null)) / (len(null) + 1), 4)
    sheet = {"leaves used (not foldout, section kept)": len(leaves),
             "conjugate pairs": [f"{a}+{b}" for a, b in conj],
             "conjugate pairs, mean gap in leaf numbers": round(sum(map(dist, conj)) / max(1, len(conj)), 1),
             "other same-quire pairs": len(other),
             "other same-quire pairs, mean gap in leaf numbers": round(sum(map(dist, other)) / max(1, len(other)), 1),
             "by setting": {s: {"conjugate r": None if a is None else round(a, 3), "pairs": sum(1 for x, y in conj if x in leafval[s] and y in leafval[s]),
                                "other same-quire r": None if b is None else round(b, 3)} for s, a, b in zip(SW, rc, ro)},
             "mean conjugate r over settings": None if obs_c is None else round(obs_c, 3),
             "  null mean (leaves shuffled in quire)": round(sum(nc) / len(nc), 3) if nc else None, "  p": pv(obs_c, nc),
             "conjugate minus other same-quire": None if obs_d is None else round(obs_d, 3),
             "  null mean ": round(sum(nd) / len(nd), 3) if nd else None, "  p ": pv(obs_d, nd)}
    # conjugate pairs that are NOT the centre sheet of their quire (far apart in reading order)
    far = [pr for pr in conj if dist(pr) > 1]
    rf, _ = sheet_stats(leafval, far, other)
    sheet["conjugate pairs not at the quire centre"] = {"pairs": len(far), "mean r": None if mean_ok(rf) is None else round(mean_ok(rf), 3)}
    lopo = []
    for k in range(len(conj)):
        m = mean_ok(sheet_stats(leafval, conj[:k] + conj[k + 1:], other)[0])
        if m is not None:
            lopo.append((round(m, 3), f"{conj[k][0]}+{conj[k][1]}"))
    sheet["mean conjugate r with one pair left out: lowest, highest"] = [min(lopo), max(lopo)] if lopo else None
    # does the leaf leftover go with how deep the sheet sits in its quire (outermost sheet = 1)?
    dep = {}
    for s in SW:
        lv = leafval[s]
        xs = [int(st[lf]["sheet_in_quire"]) for lf in lv]
        dep[s] = None if len(xs) < 5 else round(corr3(xs, [lv[lf] for lf in lv]), 3)
    sheet["leaf leftover against sheet depth in quire (r)"] = dep
    # check: take a straight-line effect of sheet depth out too, then the same conjugate test
    lvd = {}
    for s in SW:
        lv = leafval[s]
        xs = [float(st[lf]["sheet_in_quire"]) for lf in lv]
        ys = [lv[lf] for lf in lv]
        mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
        sxx = sum((x - mx) ** 2 for x in xs)
        b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx if sxx else 0.0
        lvd[s] = {lf: lv[lf] - b * (float(st[lf]["sheet_in_quire"]) - mx) for lf in lv}
    od = mean_ok(sheet_stats(lvd, conj, other)[0])
    nd2 = []
    for _ in range(NS // 5):
        perm = {}
        for q, lfs in byq.items():
            sh = lfs[:]
            rng.shuffle(sh)
            perm.update(dict(zip(lfs, sh)))
        m = mean_ok(sheet_stats({s: {lf: lvd[s][perm[lf]] for lf in leaves if perm[lf] in lvd[s]} for s in SW}, conj, other)[0])
        if m is not None:
            nd2.append(m)
    sheet["check: sheet depth taken out as well"] = {"mean conjugate r": None if od is None else round(od, 3),
                                                     "p": None if od is None or not nd2 else round((1 + sum(x >= od - 1e-12 for x in nd2)) / (len(nd2) + 1), 4)}
    # same leaf, page level
    same_r, same_p = {}, {}
    for s in SW:
        lv = left[s]
        pg = defaultdict(dict)
        for i in lv:
            lf = leaf_of.get(i)
            if lf and ok_leaf(lf):
                pg[lf][pages[i].name[len(lf)]] = i
        pairs = [(d["r"], d["v"]) for d in pg.values() if "r" in d and "v" in d]
        obs = r_of(pairs, lv)
        ks, vs = list(lv), list(lv.values())
        null = []
        for _ in range(NS // 5):
            sh = vs[:]
            rng.shuffle(sh)
            x = r_of(pairs, dict(zip(ks, sh)))
            if x is not None:
                null.append(x)
        same_r[s] = {"pairs": len(pairs), "r": None if obs is None else round(obs, 3), "p": pv(obs, null)}
        # faces of the sheet: same face = r of first leaf with v of second, and v with r
        sf, of = [], []
        for a, b in conj:
            if a in pg and b in pg:
                A, B = pg[a], pg[b]
                for x, y, same in (("r", "v", True), ("v", "r", True), ("r", "r", False), ("v", "v", False)):
                    if x in A and y in B:
                        (sf if same else of).append((A[x], B[y]))
        same_p[s] = {"same face pairs": len(sf), "same face r": None if r_of(sf, lv) is None else round(r_of(sf, lv), 3),
                     "other face pairs": len(of), "other face r": None if r_of(of, lv) is None else round(r_of(of, lv), 3)}
    sheet["same leaf (front and back), section taken out"] = same_r
    sheet["mean same-leaf r over settings"] = round(mean_ok([v["r"] for v in same_r.values()]), 3) if mean_ok([v["r"] for v in same_r.values()]) is not None else None
    # permutation check for the faces: on each sheet, which pairing counts as "same face" is swapped at random
    for s in SW:
        lv = left[s]
        pg = defaultdict(dict)
        for i in lv:
            lf = leaf_of.get(i)
            if lf and ok_leaf(lf):
                pg[lf][pages[i].name[len(lf)]] = i
        quads = []
        for a, b in conj:
            if a in pg and b in pg:
                A, B = pg[a], pg[b]
                same = [(A[x], B[y]) for x, y in (("r", "v"), ("v", "r")) if x in A and y in B]
                oth = [(A[x], B[y]) for x, y in (("r", "r"), ("v", "v")) if x in A and y in B]
                quads.append((same, oth))

        def diff(qs):
            sf = [p for q in qs for p in q[0]]
            of = [p for q in qs for p in q[1]]
            x, y = r_of(sf, lv), r_of(of, lv)
            return None if x is None or y is None else x - y
        obs = diff(quads)
        if obs is None:
            continue
        null = []
        for _ in range(NS // 5):
            qs = [(q[1], q[0]) if rng.random() < 0.5 else q for q in quads]
            d = diff(qs)
            if d is not None:
                null.append(d)
        same_p[s]["same minus other, p two-sided (faces swapped at random per sheet)"] = round((1 + sum(abs(x) >= abs(obs) - 1e-12 for x in null)) / (len(null) + 1), 4)
    sheet["faces of the sheet (page level)"] = same_p
    # power: simulate leaf leftovers with true conjugate correlation rho (unit variance, independent settings)
    power = {}
    if len(conj) >= 3 and full:
        for rho in (0.3, 0.5, 0.7):
            hits = 0
            sims = 200
            for _ in range(sims):
                lv = {}
                for s in SW:
                    d = {}
                    for a, b in conj:
                        z1, z2 = rng.gauss(0, 1), rng.gauss(0, 1)
                        d[a] = z1
                        d[b] = rho * z1 + math.sqrt(1 - rho * rho) * z2
                    for lf in leaves:
                        if lf not in d:
                            d[lf] = rng.gauss(0, 1)
                    lv[s] = {lf: d[lf] for lf in leafval[s]}
                o = mean_ok(sheet_stats(lv, conj, other)[0])
                null = []
                for _ in range(200):
                    perm = {}
                    for q, lfs in byq.items():
                        sh = lfs[:]
                        rng.shuffle(sh)
                        perm.update(dict(zip(lfs, sh)))
                    lv2 = {s: {lf: lv[s][perm[lf]] for lf in leaves if perm[lf] in lv[s]} for s in SW}
                    m = mean_ok(sheet_stats(lv2, conj, other)[0])
                    if m is not None:
                        null.append(m)
                if o is not None and null and (1 + sum(x >= o for x in null)) / (len(null) + 1) <= 0.05:
                    hits += 1
            power[f"true conjugate r {rho}"] = round(hits / sims, 2)
    sheet["power: chance of p <= 0.05 if the four settings each had this true conjugate r (settings independent)"] = power
    res["2. sheet test"] = sheet
    if not full:
        return res
    # ---- part 3: quire joins
    order = sorted(range(len(pages)), key=lambda i: position(pages[i].name))
    joins = {}
    for s in SW:
        lv = rates[s]
        sd = (sum((v - sum(lv.values()) / len(lv)) ** 2 for v in lv.values()) / len(lv)) ** 0.5
        jumps = {"across a quire join": [], "verso to next recto inside a quire": [], "front to back of one leaf": []}
        names = []
        for i in lv:
            if pages[i].section not in keep_sec or not re.match(r"f\d+[rv]$", pages[i].name):
                continue
            lf, side = leaf_of[i], pages[i].name[-1]
            if side == "r":
                j = next((k for k in lv if pages[k].name == lf + "v"), None)
                if j is not None and pages[j].section == pages[i].section:
                    jumps["front to back of one leaf"].append(abs(lv[i] - lv[j]) / sd)
                continue
            nxt = int(lf[1:]) + 1
            if nxt > 116 or st[f"f{nxt}"]["status"] == "missing":
                continue
            j = next((k for k in lv if pages[k].name == f"f{nxt}r"), None)
            if j is None or pages[j].section != pages[i].section:
                continue
            kind = "across a quire join" if st[lf]["quire"] != st[f"f{nxt}"]["quire"] else "verso to next recto inside a quire"
            jumps[kind].append(abs(lv[i] - lv[j]) / sd)
            if kind == "across a quire join":
                names.append(f"{pages[i].name}->{pages[j].name}")
        J, I = jumps["across a quire join"], jumps["verso to next recto inside a quire"]
        r = {k: {"pairs": len(v), "mean jump (in page sd)": round(sum(v) / len(v), 2) if v else None} for k, v in jumps.items()}
        r["join pairs"] = names
        if J and len(I) >= 3:
            obs = sum(J) / len(J)
            allv = J + I
            null = []
            for _ in range(N):
                rng.shuffle(allv)
                null.append(sum(allv[:len(J)]) / len(J))
            r["p (joins jump more)"] = round((1 + sum(x >= obs - 1e-12 for x in null)) / (N + 1), 4)
        joins[s] = r
    res["3. quire joins"] = joins
    return res


def main():
    pages = load()
    st = structure()
    rng = random.Random(SEED)
    out = {"tests": "per language: 4 settings x (section beyond trend, trend inside sections, straight-line drift per "
                    "section, conjugate r, conjugate minus other, same-leaf r, quire-join jump) = about 28, plus checks"}
    for lang in ("B", "A"):
        out[lang] = run_lang(pages, lang, st, rng)
        print(json.dumps(out[lang], indent=1))
        chk = {}
        for label, kw in (("text-only pages kept as a section", {"drop": frozenset()}), ("ranks (Spearman) instead of values", {"rank": True})):
            r = run_lang(pages, lang, st, random.Random(SEED + 7), full=False, **kw)["2. sheet test"]
            chk[label] = {k: r[k] for k in ("conjugate pairs", "mean conjugate r over settings", "  p", "conjugate minus other same-quire", "  p ", "mean same-leaf r over settings")}
        out[lang]["checks on the sheet test"] = chk
        print(json.dumps(chk, indent=1))
    # Currier language by sheet: do the two leaves of one sheet share a language more than other leaves of a quire?
    lang_of = defaultdict(set)
    for p in pages:
        m = re.match(r"f(\d+)", p.name)
        if m and p.language:
            lang_of[f"f{m.group(1)}"].add(p.language)
    one = {lf: next(iter(v)) for lf, v in lang_of.items() if len(v) == 1}
    byq = defaultdict(list)
    for lf in one:
        byq[st[lf]["quire"]].append(lf)
    same_c, n_c, same_o, n_o = 0, 0, 0, 0
    for lfs in byq.values():
        for a, b in combinations(sorted(lfs), 2):
            if st[a]["conjugate"] == b:
                n_c += 1
                same_c += one[a] == one[b]
            else:
                n_o += 1
                same_o += one[a] == one[b]
    out["Currier language shared by the two leaves of a sheet"] = {"conjugate pairs": n_c, "same language": same_c,
                                                                  "other same-quire pairs": n_o, "same language ": same_o}
    print(out["Currier language shared by the two leaves of a sheet"])
    (ROOT / "results" / "sheets.json").write_text(json.dumps(out, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
