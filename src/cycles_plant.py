"""Cycles test, step 1: plant a known answer and check the tests find it, and stay quiet on shuffled labels.

Runs BEFORE the real tests (src/cycles_run.py). Uses the real zodiac labels and bathing lines only as raw
material; no real test result is computed here.

    python -I src/cycles_plant.py
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cycles_common import (LABEL_LAGS, MIN_PAIRS, SEED, SWITCHES, TEXT_LAGS, Seq, alignments, encode,
                           label_seqs, label_table, pair_count, perms, position_stats, p_of, runs_of, save,
                           scan, sim_matrices, text_seqs, zodiac_and_others)

REPS = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 100
S = 1000
NOISES = (0.3, 0.5, 0.7)


def make_lab(signs):
    d = {"signs": list(signs), "first": signs[0], "last": signs[-1], "length": len(signs)}
    for name, fn in SWITCHES.items():
        r = fn(tuple(signs))
        d[name] = r[1] if r else -1
    return d


def mutate(signs, rng, sign_pool):
    s = list(signs)
    i = rng.integers(len(s))
    s[i] = sign_pool[rng.integers(len(sign_pool))]
    return s


def main_family_size(by):
    """Number of tests in the main family, from the data's shape only (pair counts), not from any result."""
    n = 0
    zt = label_table(by["zodiac"])
    for version in ("page", "runs"):
        for sq in label_seqs(zt, version):
            n += sum(pair_count(sq, L) >= MIN_PAIRS for L in LABEL_LAGS)
    bt = label_table(by["balneological"])
    for version in ("page", "runs"):
        for sq in label_seqs(bt, version):
            n += sum(pair_count(sq, L) >= MIN_PAIRS for L in LABEL_LAGS)
    seqs, _top, _names = text_seqs(by["balneological"])
    for sq in seqs:
        n += sum(pair_count(sq, L) >= MIN_PAIRS for L in TEXT_LAGS)
    return n + 6 + 2


def c_tests(table, rng, S):
    """Test C on a table: as-written and best-turn similarity for edit, first, ending. Returns p per name."""
    groups = {}
    for i, (_p, labs) in enumerate(table):
        groups.setdefault(len(labs), []).append(i)
    pairs = [(a, b) for g in groups.values() for x, a in enumerate(g) for b in g[x + 1:]]
    obs = {}
    nulls = {}
    for a, b in pairs:
        la = [d["signs"] for d in table[a][1]]
        lb = [d["signs"] for d in table[b][1]]
        n = len(la)
        mats = sim_matrices(la, lb)
        al = alignments(n)
        ident = np.arange(n)[None, :]
        pa = np.argsort(rng.random((S, n)), axis=1)
        pb = np.argsort(rng.random((S, n)), axis=1)
        for m, M in mats.items():
            f0, b0, _ = position_stats(M, ident, ident, al)
            f, bst, _ = position_stats(M, pa, pb, al)
            for ver, o, nl in (("as written", f0[0], f), ("best turn", b0[0], bst)):
                obs.setdefault((m, ver), []).append(o)
                nulls.setdefault((m, ver), []).append(nl)
    out = {}
    for key in obs:
        o = float(np.mean(obs[key]))
        nl = np.mean(np.array(nulls[key]), axis=0)
        out[key] = p_of(o, nl)[0]
    return out


def lead_fires(rows, lag, strict):
    if not rows:
        return False
    byl = {r["lag"]: r for r in rows}
    if lag not in byl or byl[lag]["p"] >= strict:
        return False
    top = max(rows, key=lambda r: r["z"])
    if top["lag"] != lag:
        return False
    return not any(r["p"] < strict and not (27 <= r["lag"] <= 31) for r in rows)


def label_rep(table, rng, strict, with_c=True):
    res = {}
    for sq in label_seqs(table, "runs")[:3]:
        rows, _ = scan(sq, LABEL_LAGS, S, rng)
        byl = {r["lag"]: r for r in rows}
        p30 = byl[30]["p"] if 30 in byl else 1.0
        res[f"B runs {sq.name} lag 30"] = (p30, lead_fires(rows, 30, strict))
    if with_c:
        for (m, ver), p in c_tests(table, rng, S).items():
            res[f"C {m} {ver}"] = (p, None)
    return res


def f_seq(table, n):
    group, run, vals = [], [], []
    for gi, (_p, labs) in enumerate(table):
        for d in labs:
            group.append(gi)
            run.append(gi)
            vals.append(tuple(d["signs"][:n]) if len(d["signs"]) >= n else None)
    return Seq(f"shared first {n} signs", encode(vals), "cat", group, run)


def summarise(reps, strict):
    keys = reps[0].keys()
    out = {}
    for k in keys:
        ps = np.array([r[k][0] for r in reps])
        d = {"raw p < 0.01": float(np.mean(ps < 0.01)), "p < strict": float(np.mean(ps < strict)),
             "median p": float(np.median(ps))}
        leads = [r[k][1] for r in reps if r[k][1] is not None]
        if leads:
            d["lead rule fires"] = float(np.mean(leads))
        out[k] = d
    return out


def main():
    rng = np.random.default_rng(SEED)
    _pages, by = zodiac_and_others()
    strict = 0.01 / main_family_size(by)
    zt = label_table(by["zodiac"])
    pool = [d["signs"] for _p, labs in zt for d in labs]
    sign_pool = [g for s in pool for g in s]
    sizes = [len(labs) for _p, labs in zt]
    # day ranges for the fake pages: 30 -> 1-30; 15-label pages alternate 1-15, 16-30, 1-15 like Aries/Taurus
    ranges, half = [], 0
    for n in sizes:
        if n == 30:
            ranges.append(list(range(30)))
        else:
            ranges.append(list(range(15 * half, 15 * half + n)))
            half = 1 - half
    result = {"main family size": main_family_size(by), "strict threshold": strict, "reps": REPS,
              "shuffles": S, "page sizes": sizes, "fake day ranges": [[r[0] + 1, r[-1] + 1] for r in ranges]}

    # planted period-30 labels
    for noise in NOISES:
        reps = []
        for _ in range(REPS):
            idx = rng.choice(len(pool), 30, replace=False)
            base = [pool[i] for i in idx]
            table = []
            for (p, _labs), days in zip(zt, ranges):
                labs = []
                for d in days:
                    if rng.random() < noise:
                        s = pool[rng.integers(len(pool))]
                    else:
                        s = base[d]
                        if rng.random() < 0.5:
                            s = mutate(s, rng, sign_pool)
                    labs.append(make_lab(s))
                table.append((p, labs))
            reps.append(label_rep(table, rng, strict))
        result[f"planted period 30, noise {noise}"] = summarise(reps, strict)
        print("planted", noise, "done", flush=True)

    # quiet: real labels dealt at random
    reps = []
    for _ in range(REPS):
        order = rng.permutation(len(pool))
        table, k = [], 0
        for (p, _labs), n in zip(zt, sizes):
            table.append((p, [make_lab(pool[i]) for i in order[k:k + n]]))
            k += n
        reps.append(label_rep(table, rng, strict))
    result["quiet: real labels dealt at random"] = summarise(reps, strict)
    print("quiet labels done", flush=True)

    # running count for F
    for noise in (0.5,):
        reps, quiet = [], []
        long_pool = [s for s in pool if len(s) >= 4]
        for _ in range(REPS):
            table = []
            for (p, _labs), n in zip(zt, sizes):
                labs = []
                for start in range(0, n, 5):
                    stem = long_pool[rng.integers(len(long_pool))][:3]
                    for _j in range(min(5, n - start)):
                        if rng.random() < noise:
                            s = pool[rng.integers(len(pool))]
                        else:
                            tail = long_pool[rng.integers(len(long_pool))][3:]
                            s = list(stem) + list(tail)
                        labs.append(make_lab(s))
                table.append((p, labs))
            r = {}
            for nn in (2, 3):
                rows, _ = scan(f_seq(table, nn), [1], S, rng)
                r[f"F first {nn} signs"] = (rows[0]["p"] if rows else 1.0, None)
            reps.append(r)
            order = rng.permutation(len(pool))
            qt, k = [], 0
            for (p, _labs), n in zip(zt, sizes):
                qt.append((p, [make_lab(pool[i]) for i in order[k:k + n]]))
                k += n
            r = {}
            for nn in (2, 3):
                rows, _ = scan(f_seq(qt, nn), [1], S, rng)
                r[f"F first {nn} signs"] = (rows[0]["p"] if rows else 1.0, None)
            quiet.append(r)
        result[f"planted running count (runs of 5), noise {noise}"] = summarise(reps, strict)
        result["quiet: F on real labels dealt at random"] = summarise(quiet, strict)
    print("F done", flush=True)

    # bathing: top word added every 29th line
    seqs, top, _names = text_seqs(by["balneological"])
    sq = [s for s in seqs if s.name == "top word 1 in line"][0]
    raw = (sq.values > sq.values.min()).astype(float)
    reps, quiet = [], []
    for _ in range(REPS):
        v = raw.copy()
        start = rng.integers(29)
        for i in range(start, len(v), 29):
            if rng.random() < 0.5:
                v[i] = 1.0
        rows, _ = scan(Seq("planted", v, "num", sq.group, sq.run), TEXT_LAGS, S, rng)
        byl = {r["lag"]: r for r in rows}
        reps.append({"D top word lag 29": (byl[29]["p"], lead_fires(rows, 29, strict))})
        v = raw[rng.permutation(len(raw))]
        rows, _ = scan(Seq("quiet", v, "num", sq.group, sq.run), TEXT_LAGS, S, rng)
        byl = {r["lag"]: r for r in rows}
        quiet.append({"D top word lag 29": (byl[29]["p"], lead_fires(rows, 29, strict)),
                      "D any lag raw p < 0.01 (share of lags)": (float(np.mean([r["p"] < 0.01 for r in rows])),
                                                                  None)})
    result["planted bathing period 29 (top word, chance 0.5)"] = summarise(reps, strict)
    qs = summarise(quiet, strict)
    qs["D any lag raw p < 0.01 (share of lags)"] = {
        "mean share of lags with raw p < 0.01": float(np.mean([q["D any lag raw p < 0.01 (share of lags)"][0]
                                                               for q in quiet]))}
    result["quiet: bathing lines shuffled across the section"] = qs
    print(save("cycles_plant.json", result))


if __name__ == "__main__" and len(sys.argv) <= 2:
    main()


def bath_extra():
    """Amendment 1 (written before any real result): the first bathing plant had no power, because the most
    frequent word is already in many lines. Three more plants of rising strength, to find what the D scan
    can see at all."""
    rng = np.random.default_rng(SEED + 1)
    _pages, by = zodiac_and_others()
    strict = 0.01 / main_family_size(by)
    seqs, _top, _names = text_seqs(by["balneological"])
    out = {"strict threshold": strict, "reps": REPS, "shuffles": S}
    for fname, chance in (("top word 1 in line", 1.0), ("top word 5 in line", 0.5), ("top word 5 in line", 1.0),
                          ("empty background", 0.5)):
        if fname == "empty background":
            sq = seqs[1]
            raw = np.zeros(len(sq.values))
        else:
            sq = [s for s in seqs if s.name == fname][0]
            raw = (sq.values > sq.values.min()).astype(float)
        reps = []
        for _ in range(REPS):
            v = raw.copy()
            start = rng.integers(29)
            for i in range(start, len(v), 29):
                if rng.random() < chance:
                    v[i] = 1.0
            rows, _ = scan(Seq("planted", v, "num", sq.group, sq.run), TEXT_LAGS, S, rng)
            byl = {r["lag"]: r for r in rows}
            reps.append({"lag 29": (byl[29]["p"], lead_fires(rows, 29, strict))})
        key = f"{fname}, chance {chance}"
        out[key] = summarise(reps, strict)["lag 29"]
        out[key]["base rate of the feature"] = float(raw.mean())
        print(key, out[key], flush=True)
    print(save("cycles_plant_bath.json", out))


if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[2] == "bath":
    bath_extra()


def bath_fold():
    """Amendment 1: the same bathing plants, tested with the folding scan."""
    from cycles_common import fold_scan
    rng = np.random.default_rng(SEED + 2)
    _pages, by = zodiac_and_others()
    strict = 0.01 / main_family_size(by)
    seqs, _top, _names = text_seqs(by["balneological"])
    out = {"strict threshold (before adding the fold tests)": strict, "reps": REPS, "shuffles": S}
    plants = (("top word 1 in line", 0.5), ("top word 1 in line", 1.0), ("top word 5 in line", 0.5),
              ("top word 5 in line", 1.0), ("empty background", 0.5), ("quiet: top word 1, lines shuffled", 0))
    for fname, chance in plants:
        if fname == "empty background":
            sq = seqs[1]
            raw = np.zeros(len(sq.values))
        else:
            sq = [s for s in seqs if s.name == fname.replace("quiet: top word 1, lines shuffled",
                                                             "top word 1 in line")][0]
            raw = (sq.values > sq.values.min()).astype(float)
        reps = []
        for _ in range(REPS):
            if chance == 0:
                v = raw[rng.permutation(len(raw))]
            else:
                v = raw.copy()
                start = rng.integers(29)
                for i in range(start, len(v), 29):
                    if rng.random() < chance:
                        v[i] = 1.0
            rows, _ = fold_scan(Seq("planted", v, "num", sq.group, sq.run), TEXT_LAGS, S, rng)
            byl = {r["lag"]: r for r in rows}
            reps.append({"period 29": (byl[29]["p"], lead_fires2(rows, 29, strict))})
        key = f"{fname}, chance {chance}"
        out[key] = summarise(reps, strict)["period 29"]
        print(key, out[key], flush=True)
    print(save("cycles_plant_fold.json", out))


def lead_fires2(rows, lag, strict):
    """Lead rule as amended: the peak may also show at whole multiples (54-62)."""
    if not rows:
        return False
    byl = {r["lag"]: r for r in rows}
    if lag not in byl or byl[lag]["p"] >= strict:
        return False
    ok = lambda L: 27 <= L <= 31 or 54 <= L <= 62
    top = max(rows, key=lambda r: r["z"])
    if not ok(top["lag"]):
        return False
    return not any(r["p"] < strict and not ok(r["lag"]) for r in rows)


if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[2] == "fold":
    bath_fold()
