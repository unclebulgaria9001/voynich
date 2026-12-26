"""HANDS2: are a page's spelling habits set by the scribe, by place in the book, or by neither?

All choices are fixed in results/hands2_plan.json (written before this was run). Exploratory: new analysis uses the
'explore' leaves of data/tie_split.json only. Step 1 reproduces HANDS.md on all open Currier B pages, as HANDS.md did.

  1. reproduce the four HANDS.md "share between hands" figures with fresh code
  2. one model per habit: hand, language, section, quire, sheet, position; cross-tables; alone and drop-one shares;
     shuffles that respect the structure
  3. natural experiments: two hands in one section / quire / sheet, one hand in two sections / languages
  4. six more habits; nearest-centroid prediction of hand, section and quire from all ten habits
  5. planted answers: made data where the scribe, or the section, sets the rates, on the real overlap pattern

    python -I src/hands2_run.py
"""
import itertools
import json
import math
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pagetail_run as pt
from loader import ROOT, load, glyphs

SEED = 20261226
N_ALONE, N_STRUCT, N_STEP1, N_PRED = 1000, 2000, 2000, 1000
SIM_REPS, SIM_SHUF = 30, 199
TALL = {"k", "t", "p", "f", "ckh", "cth", "cph", "cfh"}
SWITCH_NAMES = list(pt.SWITCHES)
EXTRA_NAMES = ["qo- start", "-dy end", "mean word length", "line starts with a tall sign", "line ends in -m",
               "repeat of previous word"]
FACTORS = ["hand", "language", "section", "quire", "sheet", "position"]
MAIN_FULL = ["hand", "language", "section", "quire", "position"]


def para(p):
    return [l for l in p.lines if l.kind[:1] == "P" and l.words]


# ---------------------------------------------------------------- step 1
def between_share(rates, n, lab):
    tot = sum(n[p] for p in rates)
    mean = sum(rates[p] * n[p] for p in rates) / tot
    allv = sum(n[p] * (rates[p] - mean) ** 2 for p in rates)
    groups = defaultdict(list)
    for p in rates:
        groups[lab[p]].append(p)
    b = 0.0
    for ps in groups.values():
        w = sum(n[p] for p in ps)
        gm = sum(rates[p] * n[p] for p in ps) / w
        b += w * (gm - mean) ** 2
    return b / allv


def step1(pages, rng):
    out = {}
    for name, fn in pt.SWITCHES.items():
        n, s = defaultdict(int), defaultdict(int)
        for i, p in enumerate(pages):
            if p.language != "B" or not p.hand:
                continue
            for l in p.lines:
                if l.kind[:1] != "P":
                    continue
                for w in l.words:
                    r = fn(tuple(glyphs(w)))
                    if r:
                        n[i] += 1
                        s[i] += r[1]
        rates = {i: s[i] / n[i] for i in n if n[i] >= 15}
        lab = {i: pages[i].hand for i in rates}
        obs = between_share(rates, n, lab)
        keys = list(rates)
        hs = [lab[k] for k in keys]
        null = []
        for _ in range(N_STEP1):
            rng.shuffle(hs)
            null.append(between_share(rates, n, dict(zip(keys, hs))))
        out[name] = {"pages": len(keys), "share between hands": round(obs, 3),
                     "random hands (mean)": round(sum(null) / len(null), 3),
                     "p": round((1 + sum(x >= obs for x in null)) / (N_STEP1 + 1), 4)}
    return out


# ---------------------------------------------------------------- habits per page
def unit_values(pages, E):
    """habit -> page index -> list of unit values (leftover for switches, 0/1 or length otherwise)."""
    units = {}
    for name, fn in pt.SWITCHES.items():
        toks = []
        for i in E:
            for l in para(pages[i]):
                for w in l.words:
                    r = fn(tuple(glyphs(w)))
                    if r:
                        toks.append((i, r[0], r[1]))
        cnt = Counter(s for _i, s, _v in toks)
        toks = [t for t in toks if cnt[t[1]] >= 2]
        ss, sn = defaultdict(int), defaultdict(int)
        for _i, s, v in toks:
            ss[s] += v
            sn[s] += 1
        base = {s: ss[s] / sn[s] for s in sn}
        d = defaultdict(list)
        for i, s, v in toks:
            d[i].append(v - base[s])
        units[name] = (dict(d), toks, base)
    ex = {k: defaultdict(list) for k in EXTRA_NAMES}
    for i in E:
        for l in para(pages[i]):
            ws = l.words
            for w in ws:
                ex["qo- start"][i].append(float(w.startswith("qo")))
                ex["-dy end"][i].append(float(w.endswith("dy")))
                ex["mean word length"][i].append(float(len(glyphs(w))))
            if not l.starts_paragraph:
                g = glyphs(ws[0])
                ex["line starts with a tall sign"][i].append(float(bool(g) and g[0] in TALL))
            ex["line ends in -m"][i].append(float(ws[-1].endswith("m")))
            for a, b in zip(ws, ws[1:]):
                ex["repeat of previous word"][i].append(float(a == b))
    for k in EXTRA_NAMES:
        units[k] = (dict(ex[k]), None, None)
    return units


def page_ok_extra(p):
    pl = para(p)
    return sum(len(l.words) for l in pl) >= 50 and len(pl) >= 5


def page_values(units, name, pages, min_sw=15):
    d = units[name][0]
    if name in SWITCH_NAMES:
        return {i: float(np.mean(v)) for i, v in d.items() if len(v) >= min_sw}
    return {i: float(np.mean(v)) for i, v in d.items() if page_ok_extra(pages[i]) and v}


# ---------------------------------------------------------------- linear model helpers
def dummies(labels):
    levels = sorted(set(labels))
    if len(levels) < 2:
        return np.zeros((len(labels), 0))
    return np.array([[float(l == lv) for lv in levels[1:]] for l in labels])


def poscols(t):
    t = np.asarray(t, float)
    z = (t - t.mean()) / (t.std() or 1.0)
    return np.column_stack([z, z ** 2, z ** 3])


def r2(y, blocks):
    n = len(y)
    X = np.column_stack([np.ones(n)] + [b for b in blocks if b.shape[1]])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    res = y - X @ beta
    sst = float(((y - y.mean()) ** 2).sum())
    return (1 - float(res @ res) / sst if sst else 0.0), int(np.linalg.matrix_rank(X)) - 1


def adj(r, k, n):
    return 1 - (1 - r) * (n - 1) / (n - k - 1) if n - k - 1 > 0 else None


def shuffle_within(labels, strata, rng):
    out = list(labels)
    groups = defaultdict(list)
    for idx, s in enumerate(strata):
        groups[s].append(idx)
    for idxs in groups.values():
        vals = [out[i] for i in idxs]
        rng.shuffle(vals)
        for i, v in zip(idxs, vals):
            out[i] = v
    return out


def arrangements(labels, strata):
    """log10 of the number of distinct label arrangements a within-strata shuffle can give."""
    groups = defaultdict(list)
    for l, s in zip(labels, strata):
        groups[s].append(l)
    tot = 0.0
    mixed = 0
    for ls in groups.values():
        c = Counter(ls)
        if len(c) > 1:
            mixed += 1
        tot += math.lgamma(len(ls) + 1) - sum(math.lgamma(v + 1) for v in c.values())
    return round(tot / math.log(10), 2), mixed


def block(lab, name, info, keys):
    if name == "position":
        return poscols([info[k]["order"] for k in keys])
    return dummies(lab)


def structured_tests(y, lab, rng, nshuf):
    """lab: dict factor -> list of labels. Returns the three structured shuffle tests."""
    res = {}
    D = {f: dummies(lab[f]) for f in ("hand", "section", "quire")}
    spec = [("hand beyond section", "hand", "section"), ("hand beyond quire", "hand", "quire"),
            ("section beyond hand", "section", "hand")]
    for title, f, s in spec:
        base = r2(y, [D[s]])[0]
        obs = r2(y, [D[s], D[f]])[0] - base
        null = []
        for _ in range(nshuf):
            sh = shuffle_within(lab[f], lab[s], rng)
            null.append(r2(y, [D[s], dummies(sh)])[0] - base)
        a, mixed = arrangements(lab[f], lab[s])
        res[title] = {"extra share": round(obs, 3), "shuffled mean": round(float(np.mean(null)), 3),
                      "p": round((1 + sum(x >= obs - 1e-12 for x in null)) / (nshuf + 1), 4),
                      "mixed groups": mixed, "log10 distinct shuffles": a}
    return res


def model_one(vals, info, rng):
    keys = sorted(vals)
    y = np.array([vals[k] for k in keys])
    n = len(keys)
    lab = {f: [info[k][f] for k in keys] for f in FACTORS if f != "position"}
    blocks = {f: block(lab.get(f), f, info, keys) for f in FACTORS}
    out = {"pages": n, "alone": {}, "unique (main model)": {}, "unique (with sheet)": {}}
    for f in FACTORS:
        r, k = r2(y, [blocks[f]])
        if f == "position":
            null = []
            for _ in range(N_ALONE):
                perm = rng.sample(range(n), n)
                null.append(r2(y[perm], [blocks[f]])[0])
        else:
            null = []
            for _ in range(N_ALONE):
                sh = list(lab[f])
                rng.shuffle(sh)
                null.append(r2(y, [dummies(sh)])[0])
        out["alone"][f] = {"R2": round(r, 3), "adjusted R2": None if adj(r, k, n) is None else round(adj(r, k, n), 3),
                           "columns": k, "shuffled mean R2": round(float(np.mean(null)), 3),
                           "p": round((1 + sum(x >= r - 1e-12 for x in null)) / (N_ALONE + 1), 4)}
    for full, key in ((MAIN_FULL, "unique (main model)"), (MAIN_FULL + ["sheet"], "unique (with sheet)")):
        rf, kf = r2(y, [blocks[f] for f in full])
        out[key]["full R2"] = round(rf, 3)
        out[key]["full columns"] = kf
        for f in full:
            out[key][f] = round(rf - r2(y, [blocks[g] for g in full if g != f])[0], 3)
    out["structured"] = structured_tests(y, lab, rng, N_STRUCT)
    return out


# ---------------------------------------------------------------- step 3
def tau2(units, name, info, pages):
    vals = page_values(units, name, pages)
    d = units[name][0]
    groups = defaultdict(list)
    for i in vals:
        groups[(info[i]["hand"], info[i]["section"])].append(i)
    ss, df, noise, cnt = 0.0, 0, 0.0, 0
    for ps in groups.values():
        if len(ps) < 2:
            continue
        m = [vals[i] for i in ps]
        gm = sum(m) / len(m)
        ss += sum((x - gm) ** 2 for x in m)
        df += len(ps) - 1
        for i in ps:
            noise += float(np.var(d[i], ddof=1)) / len(d[i])
            cnt += 1
    return max(0.0, ss / df - noise / cnt) if df else 0.0


def contrasts(info, E):
    usable = [i for i in E if info[i]["words"] > 0]
    out = []
    by = lambda f, g: defaultdict(lambda: defaultdict(list))

    def add(kind, where, a_lab, b_lab, A, B):
        out.append({"kind": kind, "where": where, "side 1": a_lab, "side 2": b_lab, "A": A, "B": B})

    for holder, varying, kind in (("section", "hand", "two hands, same section"),
                                  ("quire", "hand", "two hands, same quire"),
                                  ("sheet", "hand", "two hands, one sheet"),
                                  ("hand", "section", "one hand, two sections"),
                                  ("hand", "language", "one hand, two languages")):
        g = defaultdict(lambda: defaultdict(list))
        for i in usable:
            if info[i]["hand"] == "none":
                continue
            g[info[i][holder]][info[i][varying]].append(i)
        for h in sorted(g):
            levels = sorted(g[h])
            for a, b in itertools.combinations(levels, 2):
                add(kind, f"{holder} {h}", f"{varying} {a}", f"{varying} {b}", g[h][a], g[h][b])
    return out


def diff_stats(units, name, A, B, t2, rng):
    d = units[name][0]
    ua = [x for i in A for x in d.get(i, [])]
    ub = [x for i in B for x in d.get(i, [])]
    pa = [i for i in A if d.get(i)]
    pb = [i for i in B if d.get(i)]
    if len(ua) < 2 or len(ub) < 2:
        return None
    diff = float(np.mean(ua) - np.mean(ub))
    se = math.sqrt(np.var(ua, ddof=1) / len(ua) + np.var(ub, ddof=1) / len(ub) + t2 / len(pa) + t2 / len(pb))
    z = diff / se if se else 0.0
    p = math.erfc(abs(z) / math.sqrt(2))
    res = {"diff": round(diff, 3), "low": round(diff - 1.96 * se, 3), "high": round(diff + 1.96 * se, 3),
           "cases": [len(ua), len(ub)], "pages with cases": [len(pa), len(pb)], "p": round(p, 4)}
    if len(pa) >= 2 and len(pb) >= 2:
        allp = pa + pb
        sums = {i: (sum(d[i]), len(d[i])) for i in allp}

        def stat(sa):
            s1 = sum(sums[i][0] for i in sa)
            n1 = sum(sums[i][1] for i in sa)
            rest = [i for i in allp if i not in sa]
            s2 = sum(sums[i][0] for i in rest)
            n2 = sum(sums[i][1] for i in rest)
            return s1 / n1 - s2 / n2
        obs = abs(stat(set(pa)))
        total = math.comb(len(allp), len(pa))
        if total <= 5000:
            vals = [abs(stat(set(c))) for c in itertools.combinations(allp, len(pa))]
        else:
            vals = [abs(stat(set(rng.sample(allp, len(pa))))) for _ in range(2000)]
        res["page shuffle p"] = round(sum(v >= obs - 1e-12 for v in vals) / len(vals), 4)
        res["page shuffle arrangements"] = total
    return res


# ---------------------------------------------------------------- step 4 prediction
def loo_acc(X, labels):
    """Leave-one-out nearest centroid, z-scaling without the held page (scale only matters; means cancel)."""
    n, d = X.shape
    s1 = X.sum(0)
    s2 = (X ** 2).sum(0)
    mu = (s1[None, :] - X) / (n - 1)
    var = ((s2[None, :] - X ** 2) / (n - 1) - mu ** 2) * (n - 1) / (n - 2)
    sd = np.sqrt(np.maximum(var, 1e-12))
    classes = sorted(set(labels))
    lab = np.array([classes.index(l) for l in labels])
    onehot = np.eye(len(classes))[lab]                      # n x C
    sums = onehot.T @ X                                     # C x d
    cnt = onehot.sum(0)                                     # C
    cent = (sums[None, :, :] - onehot[:, :, None] * X[:, None, :]) / (cnt[None, :] - onehot)[:, :, None]
    dist = (((cent - X[:, None, :]) / sd[:, None, :]) ** 2).sum(2)
    return float((dist.argmin(1) == lab).mean())


def prediction(units, info, pages, E, rng):
    keys = [i for i in E if page_ok_extra(pages[i])]
    cols = []
    for name in SWITCH_NAMES:
        d = units[name][0]
        cols.append([float(np.mean(d[i])) if len(d.get(i, [])) >= 5 else 0.0 for i in keys])
    for name in EXTRA_NAMES:
        d = units[name][0]
        cols.append([float(np.mean(d[i])) if d.get(i) else 0.0 for i in keys])
    Xall = np.array(cols).T
    out = {}
    for setname, keep in (("all pages", lambda i: True), ("Currier B only", lambda i: info[i]["language"] == "B")):
        idx = [j for j, i in enumerate(keys) if keep(i)]
        out[setname] = {}
        for target in ("hand", "section", "quire"):
            labs = [info[keys[j]][target] for j in idx]
            c = Counter(labs)
            sel = [j for j, l in zip(idx, labs) if c[l] >= 3]
            if len(set(info[keys[j]][target] for j in sel)) < 2:
                out[setname][target] = {"note": "fewer than two classes with 3 or more pages"}
                continue
            X = Xall[sel]
            y = [info[keys[j]][target] for j in sel]
            acc = loo_acc(X, y)
            res = {"pages": len(sel), "classes": dict(Counter(y)), "accuracy": round(acc, 3),
                   "largest-class guess": round(max(Counter(y).values()) / len(y), 3), "nulls": {}}
            nulls = [("labels shuffled among all pages", None)]
            if target == "hand":
                nulls += [("hand shuffled inside section", "section"), ("hand shuffled inside quire", "quire")]
            if target == "section":
                nulls += [("section shuffled inside hand", "hand")]
            for title, strat in nulls:
                strata = [info[keys[j]][strat] for j in sel] if strat else [0] * len(sel)
                a, mixed = arrangements(y, strata)
                accs = [loo_acc(X, shuffle_within(y, strata, rng)) for _ in range(N_PRED)]
                res["nulls"][title] = {"mean accuracy": round(float(np.mean(accs)), 3),
                                       "p": round((1 + sum(x >= acc - 1e-12 for x in accs)) / (N_PRED + 1), 4),
                                       "log10 distinct shuffles": a, "mixed groups": mixed}
            out[setname][target] = res
    return out


# ---------------------------------------------------------------- step 5 planted answer
def simulate(units, name, info, pages, rng, nprng):
    d, toks, base = units[name]
    keep = {i for i, v in d.items() if len(v) >= 15}
    toks = [t for t in toks if t[0] in keep]
    keys = sorted(keep)
    hands = sorted(set(info[i]["hand"] for i in keys))
    secs = sorted(set(info[i]["section"] for i in keys))
    lab = {f: [info[k][f] for k in keys] for f in ("hand", "section", "quire")}
    stem_logit = {s: math.log(min(max(b, 0.02), 0.98) / (1 - min(max(b, 0.02), 0.98))) for s, b in base.items()}
    pos = {k: j for j, k in enumerate(keys)}
    designs = {"neither": (0.0, 0.0), "scribe": (0.6, 0.0), "place": (0.0, 0.6), "both": (0.42, 0.42)}
    out = {}
    for dname, (sh, ss) in designs.items():
        rej = defaultdict(int)
        uniq = defaultdict(list)
        for _ in range(SIM_REPS):
            he = {h: nprng.normal(0, sh) for h in hands}
            se = {s: nprng.normal(0, ss) for s in secs}
            pe = {k: he[info[k]["hand"]] + se[info[k]["section"]] + nprng.normal(0, 0.8) for k in keys}
            vs = []
            for i, s, _v in toks:
                pr = 1 / (1 + math.exp(-(stem_logit[s] + pe[i])))
                vs.append(1 if rng.random() < pr else 0)
            sn, sm = defaultdict(int), defaultdict(int)
            for (i, s, _v), v in zip(toks, vs):
                sn[s] += 1
                sm[s] += v
            acc = defaultdict(list)
            for (i, s, _v), v in zip(toks, vs):
                acc[i].append(v - sm[s] / sn[s])
            y = np.array([np.mean(acc[k]) for k in keys])
            st = structured_tests(y, lab, rng, SIM_SHUF)
            for t, r in st.items():
                rej[t] += r["p"] <= 0.05
                uniq[t].append(r["extra share"])
        out[dname] = {t: {"share of runs with p <= 0.05": round(rej[t] / SIM_REPS, 2),
                          "mean extra share": round(float(np.mean(uniq[t])), 3)} for t in uniq}
    return out


def holm(items):
    m = len(items)
    order = sorted(range(m), key=lambda k: items[k][1])
    adjp = [0.0] * m
    run = 0.0
    for rank, k in enumerate(order):
        run = max(run, min(1.0, (m - rank) * items[k][1]))
        adjp[k] = run
    return [{"test": items[k][0], "p": items[k][1], "holm p": round(adjp[k], 4)} for k in range(m)]


def main():
    rng = random.Random(SEED)
    nprng = np.random.default_rng(SEED)
    pages = load()
    split = json.loads((ROOT / "data" / "tie_split.json").read_text(encoding="utf-8"))
    explore = set(split["explore"])
    out = {"plan": "results/hands2_plan.json", "status": "exploratory, explore half of data/tie_split.json only"}

    out["step 1 reproduce HANDS.md (all open Currier B pages)"] = step1(pages, rng)

    E = [i for i, p in enumerate(pages) if p.leaf in explore]
    info = {}
    for i in E:
        p = pages[i]
        info[i] = {"name": p.name, "hand": p.hand or "none", "language": p.language or "none",
                   "section": p.section or "none", "quire": p.quire, "sheet": p.quire + p.bifolio,
                   "order": i, "words": sum(len(l.words) for l in para(p))}
    units = unit_values(pages, E)

    used = [i for i in E if page_ok_extra(pages[i])]
    xt = {}
    for a, b in (("hand", "section"), ("hand", "quire"), ("hand", "language")):
        t = defaultdict(lambda: defaultdict(lambda: [0, 0]))
        for i in used:
            t[info[i][a]][info[i][b]][0] += 1
            t[info[i][a]][info[i][b]][1] += info[i]["words"]
        xt[f"{a} by {b} (pages, words)"] = {h: {k: v for k, v in sorted(r.items())} for h, r in sorted(t.items())}
    out["step 2a cross-tables (explore pages with 50+ words and 5+ lines)"] = xt
    out["explore pages"] = {"all": len(E), "50+ words and 5+ lines": len(used)}

    models = {}
    for name in SWITCH_NAMES + EXTRA_NAMES:
        vals = page_values(units, name, pages)
        models[name] = model_one(vals, info, rng)
        print("model", name, models[name]["pages"], flush=True)
    out["step 2 and 4 models"] = models

    t2 = {name: tau2(units, name, info, pages) for name in SWITCH_NAMES + EXTRA_NAMES}
    out["page-to-page variance beyond token noise (tau^2)"] = {k: round(v, 5) for k, v in t2.items()}
    cs = []
    for c in contrasts(info, E):
        others = []
        for f in ("hand", "language", "section", "quire"):
            if {info[i][f] for i in c["A"]} != {info[i][f] for i in c["B"]} or len({info[i][f] for i in c["A"] + c["B"]}) > 1:
                others.append(f)
        row = {"kind": c["kind"], "where": c["where"], "side 1": c["side 1"], "side 2": c["side 2"],
               "pages": [[info[i]["name"] for i in c["A"]], [info[i]["name"] for i in c["B"]]],
               "words": [sum(info[i]["words"] for i in c["A"]), sum(info[i]["words"] for i in c["B"])],
               "factors that differ": others, "habits": {}}
        for name in SWITCH_NAMES + EXTRA_NAMES:
            r = diff_stats(units, name, c["A"], c["B"], t2[name], rng)
            if r:
                row["habits"][name] = r
        cs.append(row)
    out["step 3 natural experiments"] = cs
    print("contrasts", len(cs), flush=True)

    out["step 4 prediction"] = prediction(units, info, pages, E, rng)
    print("prediction done", flush=True)

    out["step 5 planted answer"] = {name: simulate(units, name, info, pages, rng, nprng) for name in SWITCH_NAMES}
    print("simulation done", flush=True)

    tests = []
    for name, m in models.items():
        for f, r in m["alone"].items():
            tests.append((f"step2/4 alone | {name} | {f}", r["p"]))
        for t, r in m["structured"].items():
            tests.append((f"step2/4 structured | {name} | {t}", r["p"]))
    for c in cs:
        for name, r in c["habits"].items():
            lab = f"step3 | {c['kind']} | {c['where']} | {c['side 1']} v {c['side 2']} | {name}"
            tests.append((lab, r["p"]))
            if "page shuffle p" in r:
                tests.append((lab + " | page shuffle", r["page shuffle p"]))
    for setname, tg in out["step 4 prediction"].items():
        for target, r in tg.items():
            for t, nr in r.get("nulls", {}).items():
                tests.append((f"step4 prediction | {setname} | {target} | {t}", nr["p"]))
    h = holm(tests)
    out["tests"] = {"count on the explore half": len(tests),
                    "raw p <= 0.05": sum(x["p"] <= 0.05 for x in h),
                    "Holm p <= 0.05": sum(x["holm p"] <= 0.05 for x in h),
                    "list": h}
    s1 = out["step 1 reproduce HANDS.md (all open Currier B pages)"]
    h1 = holm([(k, v["p"]) for k, v in s1.items()])
    out["tests"]["step 1 family (all open B pages)"] = h1
    (ROOT / "results" / "hands2.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out["tests"]["count on the explore half"]), out["tests"]["raw p <= 0.05"],
          out["tests"]["Holm p <= 0.05"])


if __name__ == "__main__":
    main()
