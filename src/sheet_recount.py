"""Separate recount of the sheet test (SHEET-PLAN.md), written from the plan's text, not from sheet_core.py.

Open pages only, through the loader. Writes results/sheet_recount.json. Not a new test: it checks the one run.
"""
import csv
import json
import math
import random
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from loader import load, glyphs  # noqa: E402

SEED = 777001
NSAMP = 20
NSHUF = int(sys.argv[1]) if len(sys.argv) > 1 else 20000


def table():
    rows = {}
    with open(ROOT / "data/structure/bifolios.tsv", encoding="utf-8") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            rows[r["folio"]] = r
    return rows


def leaves():
    tab = table()
    pages = load()  # open pages only
    byleaf = defaultdict(list)
    for p in pages:
        byleaf[p.leaf].append(p)
    out = {}
    for leaf, ps in byleaf.items():
        t = tab.get(leaf)
        if t is None or t["status"] != "open" or t["foldout"] != "no":
            continue
        secs = {p.section for p in ps}
        langs = {p.language for p in ps}
        hands = set()
        words = []
        for p in ps:
            for ln in p.lines:
                if ln.kind[:1] == "P":
                    words.extend(ln.words)
                    hands.update(ln.hands or [ln.hand])
                    hands.add(ln.hand)
        hands.discard("")
        if len(secs) != 1 or "text only" in secs or len(langs) != 1 or "" in langs or len(hands) != 1 or not words:
            continue
        out[leaf] = dict(section=secs.pop(), lang=langs.pop(), hand=hands.pop(), words=words,
                         quire=int(t["quire"]), pos=int(t["position_in_quire"]), conj=t["conjugate"],
                         sheet=t["bifolio"])
    return out


def shares(items):
    c = Counter(items)
    n = sum(c.values())
    return {k: v / n for k, v in c.items()}


def jsd_sim(a, b):
    keys = set(a) | set(b)
    d = 0.0
    for k in keys:
        p, q = a.get(k, 0.0), b.get(k, 0.0)
        m = (p + q) / 2
        if p:
            d += 0.5 * p * math.log2(p / m)
        if q:
            d += 0.5 * q * math.log2(q / m)
    return 1 - d


def feats(ws):
    g = [glyphs(w) for w in ws]
    return dict(start=shares([x[0] for x in g if x]), end=shares([x[-1] for x in g if x]),
                signs=shares([s for x in g for s in x]), vocab=set(ws))


MAIN = ("start", "end", "signs", "vocab")
SEC = ("has_e", "ends_m", "has_ed", "ends_al_ar")


def sec_shares(ws):
    n = len(ws)
    return dict(has_e=sum("e" in w for w in ws) / n, ends_m=sum(w.endswith("m") for w in ws) / n,
                has_ed=sum("ed" in w for w in ws) / n,
                ends_al_ar=sum(w.endswith("al") or w.endswith("ar") for w in ws) / n)


def build(seed=SEED, zmode="pooled"):
    L = leaves()
    blocks = defaultdict(list)
    for k, v in L.items():
        blocks[(v["quire"], v["section"], v["lang"], v["hand"])].append(k)
    ntype = {}
    for k, v in L.items():
        t = (v["section"], v["lang"], v["hand"])
        ntype[t] = min(ntype.get(t, 10 ** 9), len(v["words"]))
    ntype = {t: min(n, 400) for t, n in ntype.items()}
    rng = random.Random(seed)
    samples = {}
    for k in sorted(L, key=lambda s: int(s[1:])):
        v = L[k]
        n = ntype[(v["section"], v["lang"], v["hand"])]
        samples[k] = [feats(rng.sample(v["words"], n)) for _ in range(NSAMP)]
    secv = {k: sec_shares(v["words"]) for k, v in L.items()}
    # raw pair values inside blocks
    raw = {}
    for b, ls in blocks.items():
        if len(ls) < 2:
            continue
        for a, c in combinations(sorted(ls, key=lambda s: int(s[1:])), 2):
            m = {}
            for meas in MAIN:
                vals = []
                for i in range(NSAMP):
                    x, y = samples[a][i][meas], samples[c][i][meas]
                    vals.append(len(x & y) / len(x | y) if meas == "vocab" else jsd_sim(x, y))
                m[meas] = sum(vals) / NSAMP
            for meas in SEC:
                m[meas] = -abs(secv[a][meas] - secv[c][meas])
            raw[(a, c)] = (b, m)

    def zs(keys_by_group):
        comb_main, comb_sec = {}, {}
        for grp in keys_by_group:
            for set_, out in ((MAIN, comb_main), (SEC, comb_sec)):
                z = defaultdict(float)
                for meas in set_:
                    xs = [raw[k][1][meas] for k in grp]
                    mu = sum(xs) / len(xs)
                    sd = math.sqrt(sum((x - mu) ** 2 for x in xs) / len(xs)) or 1.0
                    for k in grp:
                        z[k] += (raw[k][1][meas] - mu) / sd / len(set_)
                out.update(z)
        return comb_main, comb_sec

    if zmode == "pooled":
        groups = [list(raw)]
    else:
        g = defaultdict(list)
        for k, (b, _) in raw.items():
            g[b].append(k)
        groups = list(g.values())
    cm, cs = zs(groups)
    return L, blocks, ntype, raw, cm, cs


def stats(L, blocks, val, perm):
    """perm: block -> dict position-leaf -> leaf now sitting there. Returns C1, C2 per-sheet lists."""
    c1, c2 = [], []
    det = []
    for b, ls in blocks.items():
        if len(ls) < 3:
            continue
        ls = sorted(ls, key=lambda s: int(s[1:]))
        here = perm.get(b, {x: x for x in ls})
        conj = [(a, L[a]["conj"]) for a in ls if L[a]["conj"] in ls and int(a[1:]) < int(L[a]["conj"][1:])]
        if not conj:
            continue
        cset = {frozenset(p) for p in conj}

        def v(a, c):
            x, y = here[a], here[c]
            return val[(x, y)] if (x, y) in val else val[(y, x)]

        others = [(a, c) for a, c in combinations(ls, 2) if frozenset((a, c)) not in cset]
        mo = sum(v(a, c) for a, c in others) / len(others)
        for a, c in conj:
            d = abs(L[a]["pos"] - L[c]["pos"])
            c1.append(v(a, c) - mo)
            near = [(x, y) for x, y in others if abs(L[x]["pos"] - L[y]["pos"]) in (d, d - 1)]
            if near:
                c2.append(v(a, c) - sum(v(x, y) for x, y in near) / len(near))
            det.append((a, c, d, v(a, c) - mo, len(near)))
    return c1, c2, det


def run(nshuf=NSHUF, zmode="pooled", seed=SEED):
    L, blocks, ntype, raw, cm, cs = build(seed, zmode)
    o1, o2, det = stats(L, blocks, cm, {})
    s1, _, _ = stats(L, blocks, cs, {})
    obs = dict(C1=sum(o1) / len(o1), C2=sum(o2) / len(o2), S1=sum(s1) / len(s1))
    rng = random.Random(seed + 1)
    ge = Counter()
    nullsum = Counter()
    sb = {b: sorted(ls, key=lambda s: int(s[1:])) for b, ls in blocks.items() if len(ls) >= 3}
    for _ in range(nshuf):
        perm = {}
        for b, ls in sb.items():
            sh = ls[:]
            rng.shuffle(sh)
            perm[b] = dict(zip(ls, sh))
        a1, a2, _ = stats(L, blocks, cm, perm)
        b1, _, _ = stats(L, blocks, cs, perm)
        vals = dict(C1=sum(a1) / len(a1), C2=sum(a2) / len(a2), S1=sum(b1) / len(b1))
        for k in vals:
            nullsum[k] += vals[k]
            if vals[k] >= obs[k] - 1e-12:
                ge[k] += 1
    res = {k: dict(observed=obs[k], null_mean=nullsum[k] / nshuf, at_or_above=ge[k],
                   p=(1 + ge[k]) / (1 + nshuf)) for k in obs}
    return dict(shuffles=nshuf, zmode=zmode, seed=seed, n_C1=len(o1), n_C2=len(o2),
                usable=sorted(L, key=lambda s: int(s[1:])),
                words={k: len(v["words"]) for k, v in L.items()}, ntype={"/".join(t): n for t, n in ntype.items()},
                sheets=[dict(a=a, b=c, d=d, c1=x, c2_pairs=n) for a, c, d, x, n in det], tests=res)


if __name__ == "__main__":
    out = {}
    out["pooled"] = run(NSHUF, "pooled")
    out["perblock"] = run(NSHUF, "perblock")
    out["pooled_seed2"] = run(NSHUF, "pooled", seed=888002)
    for k, r in out.items():
        print(k, r["n_C1"], r["n_C2"], {t: (round(v["observed"], 4), round(v["null_mean"], 4), v["at_or_above"],
                                           round(v["p"], 5)) for t, v in r["tests"].items()})
    (ROOT / "results/sheet_recount.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
