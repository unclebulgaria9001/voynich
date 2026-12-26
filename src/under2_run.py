"""UNDER2 step 2: one framework that holds both UNDER.md and GEOMETRY.md as special cases.

Plan fixed first in results/under2_plan.json. First half only: loader.load() open pages whose leaf is in the 'explore'
list of data/tie_split.json. Held-back leaves are never loaded (only load() is used).

For each pair (target word on paragraph line n, source word on line n-gap) that are the same or one sign apart, we take
the sideways offset between them and bin it. Nulls move the words of the source line among its own slots, so the set
of pairs is the same in the data and in every draw; only where the pairs sit changes. "Directly under" = more pairs in
the zero-offset bin than the null gives.

    cd C:/projects/voynich && python -I src/under2_run.py
"""
import csv
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, glyphs, held_back_leaves, leaf_of, load
from under2_repro import one_sign

PLAN = json.loads((ROOT / "results/under2_plan.json").read_text(encoding="utf-8"))
SPLIT = json.loads((ROOT / "data/tie_split.json").read_text(encoding="utf-8"))
MAP = Path("C:/projects/voynich-gaps/open")
SEED = PLAN["seed"]
DRAWS = 2000
PLANT_DRAWS = 500
OUT = ROOT / "results" / "under2.json"

BINS = {"share": np.array([0.05, 0.15, 0.25, 0.35, 0.5]),
        "index_left": np.array([0.5, 1.5, 2.5]), "index_right": np.array([0.5, 1.5, 2.5]),
        "pixel": np.array([75, 150, 300, 600])}
LABELS = {"share": ["<0.05", "0.05-0.15", "0.15-0.25", "0.25-0.35", "0.35-0.5", "0.5+"],
          "index_left": ["0", "1", "2", "3+"], "index_right": ["0", "1", "2", "3+"],
          "pixel": ["<75", "75-150", "150-300", "300-600", "600+"]}


# ---------------- data ----------------
def pixel_lines(pages):
    """(page, line number) -> list of box middles, only where the map's words match the typed words one for one."""
    want = {(p.name, str(l.number)): [tuple(glyphs(w)) for w in l.words] for p in pages for l in p.lines}
    held = held_back_leaves()
    got = defaultdict(list)
    with (MAP / "words.tsv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if leaf_of(r["page"]) in held:
                raise PermissionError("held-back leaf in map")
            key = (r["page"], r["locus"].split(".", 1)[1])
            if key in want:
                ok = bool(r["box_x0"] and r["box_x1"])
                x = (int(r["box_x0"]) + int(r["box_x1"])) / 2 if ok else None
                got[key].append((int(r["word"]), tuple(glyphs("".join(r["reading"].split()))), x))
    out = {}
    for key, rows in got.items():
        rows.sort()
        words = [w for w in want[key] if w]
        if len(rows) == len(words) and all(r[1] == w for r, w in zip(rows, words)) and all(r[2] is not None for r in rows):
            out[key] = np.array([r[2] for r in rows])
    return out


class L:
    """One paragraph line: words (sign tuples) and positions under each measure."""
    def __init__(self, words, pix):
        self.w = words
        m = len(words)
        lens = np.array([len(x) for x in words], float)
        cum = np.cumsum(lens) - lens / 2
        self.signs = lens.sum()
        self.pos = {"share": cum / lens.sum(), "index_left": np.arange(m, dtype=float),
                    "index_right": np.arange(m, dtype=float)[::-1].copy(), "pixel": pix}
        self.band = np.array([0 if k < m / 3 else (2 if k >= 2 * m / 3 else 1) for k in range(m)])
        self.m = m


def build(pages, pix):
    out = []
    for p in pages:
        lines = []
        for l in p.lines:
            if not l.kind or l.kind[0] != "P":
                continue
            ws = [tuple(glyphs(w)) for w in l.words]
            ws = [w for w in ws if w]
            if ws:
                lines.append(L(ws, pix.get((p.name, str(l.number)))))
        if len(lines) >= 2:
            out.append((p, lines))
    return out


# ---------------- null permutations (shared by all tests) ----------------
def make_perms(lines, kind, draws, rng):
    """For each line: (draws, m) array; row t says where the word of slot s sits in draw t."""
    res = {}
    for lid, ln in lines.items():
        m = ln.m
        if m == 1:
            res[lid] = np.zeros((draws, 1), dtype=np.int16)
            continue
        if kind == "a":
            res[lid] = np.argsort(rng.random((draws, m)), axis=1).astype(np.int16)
        elif kind == "b":
            # permutation within bands: sort slots by band then random key; slot order within bands
            keys = ln.band[None, :] * 10.0 + rng.random((draws, m))
            order = np.argsort(keys, axis=1)          # order[t, r] = original slot that goes to rank r
            base = np.argsort(ln.band * 10.0 + np.arange(m) / (m + 1.0))  # rank r -> slot (bands in order)
            perm = np.empty((draws, m), dtype=np.int16)
            rows = np.arange(draws)[:, None]
            perm[rows, order] = base[None, :]        # word from slot order[t,r] moves to slot base[r]
            res[lid] = perm
        else:
            s = rng.integers(1, m, size=draws)
            res[lid] = ((np.arange(m)[None, :] + s[:, None]) % m).astype(np.int16)
    return res


# ---------------- pairs ----------------
def pairs(data, lang, rel, gap, filt=None):
    """list of (source line id, source slot, target line id, target slot)."""
    out = []
    for p, lines in data:
        if p.language != lang:
            continue
        for n in range(gap, len(lines)):
            T, S = lines[n], lines[n - gap]
            for a, wa in enumerate(T.w):
                if len(wa) < 2:
                    continue
                if filt and not filt(T, S, a):
                    continue
                for b, wb in enumerate(S.w):
                    if len(wb) < 2:
                        continue
                    if (wa == wb) if rel == "exact" else one_sign(wa, wb):
                        out.append((id(S), b, id(T), a))
    return out


def score(pr, lines, perms, measure):
    """observed bin counts, null bin counts (draws, nb)."""
    edges = BINS[measure]
    nb = len(edges) + 1
    obs = np.zeros(nb)
    null = None
    keep = [x for x in pr if lines[x[0]].pos[measure] is not None and lines[x[2]].pos[measure] is not None]
    if perms is not None:
        D = next(iter(perms.values())).shape[0]
        null = np.zeros((D, nb))
        rows = np.arange(D)
    for sid, b, tid, a in keep:
        ps, pt = lines[sid].pos[measure], lines[tid].pos[measure][a]
        obs[np.searchsorted(edges, abs(ps[b] - pt), side="right")] += 1
        if perms is not None:
            k = np.searchsorted(edges, np.abs(ps[perms[sid][:, b]] - pt), side="right")
            np.add.at(null, (rows, k), 1)
    return obs, null, len(keep)


def summary(obs, null, n, measure):
    m = null.mean(0)
    z0 = (obs[0] - m[0]) / null[:, 0].std() if null[:, 0].std() > 0 else None
    p = (int((null[:, 0] >= obs[0]).sum()) + 1) / (null.shape[0] + 1)
    return {"pairs": n, "bins": LABELS[measure], "data": [int(x) for x in obs],
            "null mean": [round(float(x), 1) for x in m],
            "ratio": [round(float(o / x), 3) if x else None for o, x in zip(obs, m)],
            "zero-bin z": round(float(z0), 2) if z0 is not None else None, "p": round(p, 5)}


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    adj, run = [0.0] * len(ps), 0.0
    for r, i in enumerate(order):
        run = max(run, min(1.0, (len(ps) - r) * ps[i]))
        adj[i] = run
    return adj


# ---------------- planted ----------------
def mutate(w, signs, rng):
    w = list(w)
    k = rng.randrange(len(w))
    choices = [s for s in signs if s != w[k]]
    w[k] = rng.choice(choices)
    return tuple(w)


def planted_pages(data, model, q, rng):
    out = []
    for p, lines in data:
        words = [w for ln in lines for w in ln.w]
        signs = sorted({s for w in words for s in w})
        rng.shuffle(words)
        new, i = [], 0
        for ln in lines:
            new.append(words[i:i + ln.m])
            i += ln.m
        if model:
            for n in range(1, len(new)):
                above = L(new[n - 1], None)
                cur = L(new[n], None)
                row = list(new[n])
                for k in range(len(row)):
                    if rng.random() < q:
                        if model == 1:
                            src = int(np.argmin(np.abs(above.pos["share"] - cur.pos["share"][k])))
                        else:
                            src = rng.randrange(above.m)
                        w = above.w[src]
                        row[k] = w if (rng.random() < 0.5 or len(w) < 1) else mutate(w, signs, rng)
                new[n] = row
        out.append((p, [L(r, None) for r in new]))
    return out


def run_planted(data, rng_np):
    rng = random.Random(SEED + 1)
    res = {}
    for model, qs in ((0, [0.0]), (1, PLAN["planted"]["q"]), (2, PLAN["planted"]["q"])):
        for q in qs:
            syn = planted_pages(data, model, q, rng)
            lines = {id(ln): ln for _p, ls in syn for ln in ls}
            perms = {k: make_perms(lines, k, PLANT_DRAWS, rng_np) for k in ("a", "b")}
            row = {}
            prs = {(lang, rel): pairs(syn, lang, rel, 1) for lang in ("A", "B") for rel in ("exact", "one sign")}
            for nk in ("a", "b"):
                obs_t, null_t, n_t = 0, 0, 0
                for lang in ("A", "B"):
                    for rel in ("exact", "one sign"):
                        o, nl, n = score(prs[(lang, rel)], lines, perms[nk], "share")
                        obs_t, null_t, n_t = obs_t + o, null_t + nl, n_t + n
                row[f"null {nk}"] = summary(obs_t, null_t, n_t, "share")
            res[f"model {model}, q {q}"] = row
            print("planted", model, q, {k: (v["ratio"][0], v["zero-bin z"], v["p"]) for k, v in row.items()}, flush=True)
    return res


# ---------------- main ----------------
def main():
    explore = set(SPLIT["explore"])
    pages = [p for p in load() if p.leaf in explore and p.language in ("A", "B")]
    pix = pixel_lines(pages)
    data = build(pages, pix)
    lines = {id(ln): ln for _p, ls in data for ln in ls}
    rng = np.random.default_rng(SEED)
    perms = {k: make_perms(lines, k, DRAWS, rng) for k in ("a", "b", "c")}

    desc = {"pages": len(data), "lines": len(lines), "lines with pixel places": sum(ln.pos["pixel"] is not None for ln in lines.values()),
            "pages by language": {g: sum(p.language == g for p, _ in data) for g in "AB"}}
    # how often a word has a same-or-one-sign partner on the line 1 or 5 above (line sharing, no position)
    share_line = {}
    for lang in "AB":
        for gap in (1, 5):
            tot = hit = 0
            for p, ls in data:
                if p.language != lang:
                    continue
                for n in range(gap, len(ls)):
                    for wa in ls[n].w:
                        if len(wa) < 2:
                            continue
                        tot += 1
                        hit += any(len(wb) >= 2 and (wa == wb or one_sign(wa, wb)) for wb in ls[n - gap].w)
            share_line[f"{lang}, {gap} line(s) above"] = round(hit / tot, 4) if tot else None
    desc["share of words with a partner on that line"] = share_line

    tests = {}

    cache = {}

    def run(name, lang, rel, gap, measure, nk, filt=None):
        if (lang, rel, gap) not in cache:
            cache[(lang, rel, gap)] = pairs(data, lang, rel, gap)
        pr = cache[(lang, rel, gap)]
        if filt:
            pr = [x for x in pr if filt(lines[x[2]], lines[x[0]], x[3])]
        o, nl, n = score(pr, lines, perms[nk], measure)
        tests[name] = summary(o, nl, n, measure)
        t = tests[name]
        print(name, t["pairs"], t["ratio"], t["zero-bin z"], t["p"], flush=True)

    for lang in "AB":
        for rel in ("exact", "one sign"):
            for measure in ("share", "index_left", "index_right"):
                for nk in "abc":
                    run(f"F1 | {lang} | {rel} | {measure} | null {nk}", lang, rel, 1, measure, nk)
    edge = lambda T, S, a: a == 0 or a == T.m - 1
    middle = lambda T, S, a: T.m >= 4 and 0 < a < T.m - 1
    similar = lambda T, S, a: abs(T.signs - S.signs) / max(T.signs, S.signs) <= 0.15
    differ = lambda T, S, a: abs(T.signs - S.signs) / max(T.signs, S.signs) > 0.15
    for lang in "AB":
        for rel in ("exact", "one sign"):
            for fname, f in (("target first or last word", edge), ("target middle word", middle),
                             ("line lengths within 15%", similar), ("line lengths differ more", differ)):
                run(f"F2 | {lang} | {rel} | share | null b | {fname}", lang, rel, 1, "share", "b", f)
    for lang in "AB":
        for rel in ("exact", "one sign"):
            for nk in "ab":
                run(f"F3 | {lang} | {rel} | pixel | null {nk}", lang, rel, 1, "pixel", nk)
    for lang in "AB":
        for rel in ("exact", "one sign"):
            for nk in "ab":
                run(f"F4 | {lang} | {rel} | share | null {nk} | source 5 lines above", lang, rel, 5, "share", nk)

    names = list(tests)
    adj = holm([tests[k]["p"] for k in names])
    for k, a in zip(names, adj):
        tests[k]["p Holm"] = round(a, 5)

    planted = run_planted(data, np.random.default_rng(SEED + 2))
    res = {"note": "UNDER2 step 2. FIRST HALF ONLY (tie_split explore leaves). Exploratory. Plan: results/under2_plan.json",
           "draws": DRAWS, "seed": SEED, "tests counted": len(tests), "description": desc,
           "tests": tests, "planted": planted}
    OUT.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(desc, indent=1))


if __name__ == "__main__":
    main()
