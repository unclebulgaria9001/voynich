"""How big an effect could Currier A have shown? Cut Currier B down to Currier A's size and look again.

Two results came out "not shown" in Currier A. For each, Currier B is cut to A's size many times and the same test is
run on each cut. If B's own effect is still found in most cuts, then A had enough text to show a B-sized effect, and
its "not shown" means "smaller than in B". If B's effect is lost in most cuts, A is simply too small to tell.

  1. Page settings (pagetail_run.py): for each switch, as many B pages as A has (or all 65-66 B pages if A has more),
     each cut to the token count of an A page (A's counts dealt at random). Spread z and "stems move together" z
     against 100 shuffles each (pagetail_run uses 1,000; fewer here to keep the run short). Detected = z of 3 or more,
     the rule used in PAGETAIL.md. 100 cuts per switch. Also: A's herbal pages alone (section held fixed).
  2. Near copies from the lines above (nearcopy_run.py): each B page's near-twin count minus its own shuffled mean
     (200 shuffles per page, page by page), then B pages drawn at random until A's word count is reached, 2,000
     times; z = summed excess / square root of summed shuffle variance. Detected = z of 2 or more. The same per-page
     numbers for A give A's own z as a check against nearcopy.json (1.34 there).

    python -I src/a_power_run.py
"""
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nearcopy_run as nc
import pagetail_run as pt
from loader import ROOT, load

SEED = 20261229
SHUF = 100
CUTS = 100
NC_SHUF = 200
NC_DRAWS = 2000


def zscore(obs, null):
    if obs is None or len(null) < 2:
        return None
    m = sum(null) / len(null)
    sd = (sum((x - m) ** 2 for x in null) / len(null)) ** 0.5
    return (obs - m) / sd if sd else None


def settings_test(toks, rng):
    """Spread z, together r and together z, as in pagetail_run.analyse, with SHUF shuffles."""
    rates, n = pt.page_rates(toks)
    if len(rates) < 8:
        return None
    obs_var = pt.wvar(rates, n)
    obs_tog = pt.together(toks)[0]
    by_stem = defaultdict(list)
    for i, (_p, stem, _v) in enumerate(toks):
        by_stem[stem].append(i)
    nv, nt = [], []
    base = [v for _p, _s, v in toks]
    for _ in range(SHUF):
        vals = base[:]
        for idxs in by_stem.values():
            picks = [vals[i] for i in idxs]
            rng.shuffle(picks)
            for i, pk in zip(idxs, picks):
                vals[i] = pk
        sh = [(p, s, vals[i]) for i, (p, s, _v) in enumerate(toks)]
        r2, n2 = pt.page_rates(sh)
        nv.append(pt.wvar(r2, n2))
        t = pt.together(sh)[0]
        if t is not None:
            nt.append(t)
    return {"spread z": zscore(obs_var, nv), "together r": obs_tog, "together z": zscore(obs_tog, nt)}


def q(xs, f):
    xs = sorted(x for x in xs if x is not None)
    return round(xs[min(len(xs) - 1, int(f * len(xs)))], 3) if xs else None


def part_settings(pages, rng):
    out = {}
    for name, fn in pt.SWITCHES.items():
        tA = pt.tokens(pages, "A", fn)
        rA, nA = pt.page_rates(tA)
        countsA = [nA[p] for p in rA]
        tB = pt.tokens(pages, "B", fn)
        byB = defaultdict(list)
        for t in tB:
            byB[t[0]].append(t)
        bpages = [p for p in byB if len(byB[p]) >= pt.MIN_PAGE]
        k = min(len(countsA), len(bpages))
        res = []
        for _ in range(CUTS):
            chosen = rng.sample(bpages, k)
            counts = rng.sample(countsA, k)
            toks = []
            for p, c in zip(chosen, counts):
                toks += rng.sample(byB[p], min(c, len(byB[p])))
            got = settings_test(toks, rng)
            if got:
                res.append(got)
        A_herbal = [p if p.section == "herbal" else None for p in pages]
        tAh = [t for t in tA if A_herbal[t[0]] is not None]
        herb = settings_test(tAh, rng)
        out[name] = {
            "A pages used": len(countsA), "A tokens": sum(countsA), "B pages per cut": k,
            "B cuts": len(res),
            "B cut to A's size: share of cuts with spread z 3 or more": round(sum(r["spread z"] is not None and r["spread z"] >= 3 for r in res) / len(res), 3),
            "B cut to A's size: share of cuts with together z 3 or more": round(sum(r["together z"] is not None and r["together z"] >= 3 for r in res) / len(res), 3),
            "B cut to A's size: together r, 2.5% / middle / 97.5%": [q([r["together r"] for r in res], f) for f in (0.025, 0.5, 0.975)],
            "B cut to A's size: together z, middle": q([r["together z"] for r in res], 0.5),
            "A herbal pages only": None if herb is None else {k2: (None if v is None else round(v, 3)) for k2, v in herb.items()},
            "A herbal pages used": len(pt.page_rates(tAh)[0]),
        }
        print(name, json.dumps(out[name]), flush=True)
    return out


def part_nearcopy(pages, rng):
    per = {"A": [], "B": []}
    for p in pages:
        if p.language not in per:
            continue
        lines = nc.page_lines(p)
        if len(lines) < 2:
            continue
        den, hits, _g, _s = nc.scan(lines)
        null = [nc.shuffled_hits(lines, rng) for _ in range(NC_SHUF)]
        m = sum(null) / len(null)
        var = sum((x - m) ** 2 for x in null) / len(null)
        words = sum(len(r) for r in lines)
        per[p.language].append((words, den, hits - m, var))
    out = {}
    for lang in ("A", "B"):
        rows = per[lang]
        ex, va, den = sum(r[2] for r in rows), sum(r[3] for r in rows), sum(r[1] for r in rows)
        out[f"{lang} whole: excess near-twins per word in reach"] = round(ex / den, 4)
        out[f"{lang} whole: z"] = round(ex / va ** 0.5, 2)
    target = sum(r[0] for r in per["A"])
    zs, rates = [], []
    for _ in range(NC_DRAWS):
        order = per["B"][:]
        rng.shuffle(order)
        got = ex = va = den = 0
        for w, d, e, v in order:
            if got >= target:
                break
            got += w
            ex += e
            va += v
            den += d
        zs.append(ex / va ** 0.5)
        rates.append(ex / den)
    out["B cut to A's word count: share of draws with z 2 or more"] = round(sum(z >= 2 for z in zs) / len(zs), 3)
    out["B cut to A's word count: z, 2.5% / middle / 97.5%"] = [q(zs, f) for f in (0.025, 0.5, 0.975)]
    out["B cut to A's word count: excess per word, 2.5% / middle / 97.5%"] = [q(rates, f) for f in (0.025, 0.5, 0.975)]
    out["B draws whose excess per word is at or below A's"] = round(sum(r <= out["A whole: excess near-twins per word in reach"] for r in rates) / len(rates), 4)
    print(json.dumps(out), flush=True)
    return out


def main():
    pages = load()
    rng = random.Random(SEED)
    out = {"settings": {"seed": SEED, "shuffles per cut": SHUF, "cuts": CUTS, "near-copy shuffles per page": NC_SHUF,
                        "near-copy draws": NC_DRAWS},
           "page settings": part_settings(pages, rng), "near copies": part_nearcopy(pages, rng)}
    (ROOT / "results" / "a_power.json").write_text(json.dumps(out, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
