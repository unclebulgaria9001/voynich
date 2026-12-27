"""HELDBACK2 proof on fake held-back sets, drawn from OPEN leaves only (HELDBACK2-PLAN.md).

    cd C:/projects/voynich
    python -I src/heldback2_fake.py --open-effects                 # each statistic on all open pages (the open size)
    python -I src/heldback2_fake.py --mode power --start 1 --count 25
    python -I src/heldback2_fake.py --mode null  --start 101 --count 25
    python -I src/heldback2_fake.py --summary                       # power gate, tables -> results/heldback2_proof.json

A fake set copies the make-up of the 21 leaves that the first plan's run opens (results/heldback_reserve.json), group
by group, and their sheet relations (data/structure/bifolios.tsv), using names only:
  herbal A, 9 leaves: 5 leaves set aside from 5 different open sheets whose other leaf stays open in a block of 3 or
      more open leaves (like f6, f18, f19, f32, f36), and 2 whole sheets of one gathering set aside together (like
      f42+f47 and f44+f45);
  herbal B, 3 leaves with no usable open partner (like f31, f46, f50): drawn from f26, f41, f43, f55, f94;
  bathing, 2 leaves: 1 set aside from an open sheet whose other leaf stays open (like f80), and f76, whose sheet has no
      usable partner (like f83);
  stars, 3 leaves: 1 whole sheet of gathering 20 (like f105+f114), and 1 leaf of another sheet with one page dropped
      (like f116, of which only f116r is kept);
  recipe, 2 of the 4 open recipe leaves (not f88 with f89, which would leave the late sheet f87+f90 no reference);
  sky, 2 open sky leaves matched for page count (8 pages), as src/heldback_fake.py does.
The fake set is removed from the background ("ref") pages, as the real held-back leaves are not in the open pages.

Mode "power": the fake set as drawn, so every open-page effect is in it at its open-page size (power is therefore an
upper bound: these are the pages the leads were found on).
Mode "null": the same draw with each lead's structure removed:
  H1a  the fake leaf's true partner is taken out of the background and a random other open leaf of its block is
       called its partner;
  H1b  the fresh sheets are made of two leaves that are NOT on one sheet (crosswise pairs);
  T2-4 every label word is replaced by a paragraph word of the same stratum and length;
  T5   every ring word is replaced by a paragraph word of the same stratum;
  T7   the first words of each Currier B page's paragraph lines are dealt again among its lines;
  T8   the two "late" sheets are two early plant sheets drawn at random (the real late pages are left out).
"""
import argparse
import copy
import json
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, glyphs, held_back_leaves, load  # noqa: E402
import heldback2_core as core  # noqa: E402

TSV = ROOT / "data/structure/bifolios.tsv"
RESERVE_FILE = ROOT / "results/heldback_reserve.json"
OUT_DIR = ROOT / "results"
SHUFFLES = 2000
HERBAL_B_POOL = ["f26", "f41", "f43", "f55", "f94"]
STARS_SHEETS = [("f106", "f113"), ("f107", "f112"), ("f108", "f111")]
RECIPE_LEAVES = ["f88", "f89", "f100", "f101"]

_CACHE = {}


def base():
    if not _CACHE:
        pages = load()                                        # open pages only
        held = held_back_leaves()
        assert not any(p.leaf in held for p in pages)
        table = core.read_table(TSV)
        facts = core.leaf_facts(pages, glyphs)
        by_leaf = defaultdict(list)
        for p in pages:
            by_leaf[p.leaf].append(p)
        groups = defaultdict(list)
        for leaf, ps in by_leaf.items():
            labels = [(core.group(p.section), p.language or "none") for p in ps]
            groups[max(sorted(set(labels)), key=labels.count)].append(leaf)
        _CACHE.update(pages=pages, table=table, facts=facts, by_leaf=by_leaf, groups=groups)
    return _CACHE


def usable_pairs(kind):
    """Open sheets with both leaves usable and in one block, of a given (section, language, hand)."""
    b = base()
    t, f = b["table"], b["facts"]
    out = []
    for x, row in t.items():
        c = row["conjugate"]
        if x in f and c in f and core.leafno(x) < core.leafno(c) and core.usable(f[x], row) and \
                core.usable(f[c], t[c]) and core.block_key(f[x], row) == core.block_key(f[c], t[c]) and \
                (f[x]["section"], f[x]["language"], f[x]["hand"]) == kind:
            out.append((x, c))
    return out


def block_open(leaf, removed):
    b = base()
    t, f = b["table"], b["facts"]
    key = core.block_key(f[leaf], t[leaf])
    return [x for x in f if x not in removed and core.usable(f[x], t.get(x)) and t.get(x) is not None
            and core.block_key(f[x], t[x]) == key]


def draw(seed):
    """One structural draw: {'aside': [...leaves], 'singles': [(h, c)], 'both': [(a, b)], 'drop_page': name}."""
    rng = random.Random(seed)
    b = base()
    for _ in range(2000):
        aside, singles, both = [], [], []
        ha = usable_pairs(("herbal", "A", "1"))
        by_block = defaultdict(list)
        for x, c in ha:
            by_block[core.block_key(b["facts"][x], b["table"][x])].append((x, c))
        cand = [k for k, v in by_block.items() if len(v) >= 2]
        k = rng.choice(sorted(cand))
        two = rng.sample(by_block[k], 2)
        both += two
        aside += [x for pr in two for x in pr]
        rest = [pr for pr in ha if pr not in two]
        pick = rng.sample(rest, 5)
        good = True
        for x, c in pick:
            h, cc = (x, c) if rng.random() < 0.5 else (c, x)
            singles.append((h, cc))
            aside.append(h)
        for h, cc in singles:
            if len(block_open(h, set(aside))) < 3:
                good = False
        if not good:
            continue
        aside += rng.sample(HERBAL_B_POOL, 3)
        bp = usable_pairs(("balneological", "B", "2"))
        x, c = rng.choice(bp)
        h, cc = (x, c) if rng.random() < 0.5 else (c, x)
        singles.append((h, cc))
        aside += [h, "f76"]
        s_both, s_one = rng.sample(STARS_SHEETS, 2)
        both.append(s_both)
        aside += list(s_both)
        h, cc = s_one if rng.random() < 0.5 else s_one[::-1]
        singles.append((h, cc))
        aside.append(h)
        drop_page = rng.choice([p.name for p in b["by_leaf"][h]])
        rp = rng.choice([pr for pr in [(a, c) for i, a in enumerate(RECIPE_LEAVES) for c in RECIPE_LEAVES[i + 1:]]
                         if set(pr) != {"f88", "f89"}])
        aside += list(rp)
        sky = sorted(b["groups"][("sky", "none")], key=core.leafno)
        best = None
        for _ in range(300):
            two_sky = rng.sample(sky, 2)
            n = sum(len(b["by_leaf"][y]) for y in two_sky)
            score = abs(n - 8)
            if best is None or score < best[0]:
                best = (score, two_sky)
            if n == 8:
                break
        aside += best[1]
        if len(set(aside)) != len(aside) or any(h in [c for _, c in singles] for h in aside):
            continue
        if not all(len(block_open(h, set(aside))) >= 3 for h, _ in singles):
            continue
        return {"aside": aside, "singles": singles, "both": both, "drop_page": drop_page}
    raise RuntimeError("no draw found")


def build(seed, mode):
    """-> fresh pages, ref pages, table, late sheets, description."""
    b = base()
    d = draw(seed)
    rng = random.Random(seed * 7919 + (1 if mode == "null" else 0))
    table = copy.deepcopy(b["table"])
    aside = set(d["aside"])
    fresh = [copy.deepcopy(p) for p in b["pages"] if p.leaf in aside and p.name != d["drop_page"]]
    ref = [p for p in b["pages"] if p.leaf not in aside]
    late = list(core.LATE_SHEETS)
    note = {}
    if mode == "null":
        # H1a: true partner out of the background, a random other open block leaf called the partner
        drop = set()
        for h, c in d["singles"]:
            others = [x for x in block_open(h, aside | {c} | drop) if x != c]
            x = rng.choice(sorted(others, key=core.leafno))
            table[h]["conjugate"] = x
            drop.add(c)
        ref = [p for p in ref if p.leaf not in drop]
        note["H1a"] = "partners replaced"
        # H1b: crosswise pairs
        hA = d["both"][:2]
        (a1, b1), (a2, b2) = hA
        for x, y in ((a1, a2), (b1, b2)):
            table[x]["conjugate"], table[y]["conjugate"] = y, x
            table[x]["bifolio"] = table[y]["bifolio"] = f"null-{x}-{y}"
        sa, sb = d["both"][2]
        # pair the fresh stars leaf sa with a random open block leaf instead: swap sb out for it
        others = [x for x in block_open(sa, aside) if table[x]["conjugate"] != sa]
        x = rng.choice(sorted(others, key=core.leafno))
        fresh = [p for p in fresh if p.leaf != sb] + [copy.deepcopy(p) for p in b["pages"] if p.leaf == x]
        ref = [p for p in ref if p.leaf != x] + [p for p in b["pages"] if p.leaf == sb]
        table[sa]["conjugate"], table[x]["conjugate"] = x, sa
        table[sa]["bifolio"] = table[x]["bifolio"] = f"null-{sa}-{x}"
        table[sb]["bifolio"] = f"null-{sb}"
        table[sb]["conjugate"] = "none"
        # T2-T4 and T5: label and ring words replaced by paragraph words of the same stratum (and length)
        para_leaf = defaultdict(list)
        para_group = defaultdict(list)
        para_all = []
        for p in fresh:
            for l in p.lines:
                if l.kind[:1] == "P":
                    for w in l.words:
                        if core.ok(w) and len(glyphs(w)) >= 2:
                            para_leaf[p.leaf].append(w)
                            para_group[core.group(p.section)].append(w)
                            para_all.append(w)

        def pool_for(p):
            if len(para_leaf[p.leaf]) >= core.STRATUM_MIN:
                return para_leaf[p.leaf]
            if len(para_group[core.group(p.section)]) >= core.STRATUM_MIN:
                return para_group[core.group(p.section)]
            return para_all

        for p in fresh:
            pool = pool_for(p)
            by_len = defaultdict(list)
            for w in pool:
                by_len[core.lclass(len(glyphs(w)))].append(w)
            for l in p.lines:
                k = l.kind[:1]
                if k == "L":
                    l.words = [rng.choice(by_len[core.lclass(len(glyphs(w)))])
                               if core.ok(w) and len(glyphs(w)) >= 2 and by_len[core.lclass(len(glyphs(w)))] else w
                               for w in l.words]
                elif k in "CR" and pool:
                    l.words = [rng.choice(pool) if core.ok(w) else w for w in l.words]
        # T7: first words of paragraph lines dealt again inside each Currier B page
        for p in fresh:
            if p.language != "B":
                continue
            ls = [l for l in p.lines if l.kind[:1] == "P" and l.words]
            firsts = [l.words[0] for l in ls]
            rng.shuffle(firsts)
            for l, w in zip(ls, firsts):
                l.words = [w] + l.words[1:]
        # T8: two random early sheets called "late"; the real late pages left out
        late_leaves = {x for pr in core.LATE_SHEETS for x in pr}
        ref = [p for p in ref if p.leaf not in late_leaves]
        early = sorted({table[p.leaf]["bifolio"] for p in ref
                        if core.twice_role(p.section, p.language, p.hand, core.leafno(p.leaf)) == "early"
                        and p.leaf in table})
        pick = rng.sample(early, 2)
        late = []
        for s in pick:
            ls = sorted(x for x, r in table.items() if r["bifolio"] == s)
            late.append(tuple(ls) if len(ls) == 2 else (ls[0], ls[0]))
    desc = {"seed": seed, "mode": mode, "fresh leaves": sorted(aside, key=core.leafno),
            "singles": d["singles"], "both": d["both"], "page dropped": d["drop_page"],
            "fresh pages": len(fresh)}
    return fresh, ref, table, late, desc


def run_one(seed, mode, shuffles=SHUFFLES):
    fresh, ref, table, late, desc = build(seed, mode)
    old = core.LATE_SHEETS
    core.LATE_SHEETS = late
    try:
        res = core.run_all(fresh, ref, table, glyphs, shuffles, 20261228 + seed)
    finally:
        core.LATE_SHEETS = old
    return desc, res


def open_effects():
    """Each statistic on all open pages, as the 'open size' for the half-size rule."""
    b = base()
    pages, table, facts = b["pages"], b["table"], b["facts"]
    out = {}
    lab = core.test_labels(pages, pages, glyphs, 2000, np.random.default_rng(1))
    for t in ("T2", "T3", "T4"):
        out[t] = lab[t]
    out["T5"] = core.test_rings(pages, glyphs, 2000, np.random.default_rng(2))
    out["T7"] = core.test_pol(pages, 2000, np.random.default_rng(3))
    recipe = [p for p in pages if core.twice_role(p.section, p.language, p.hand, core.leafno(p.leaf)) == "recipe"]
    rest = [p for p in pages if p not in recipe]
    out["T8"] = core.test_twice(recipe, rest, table, glyphs, np.random.default_rng(4))
    # H1a: every usable open sheet, each leaf in turn as the "fresh" one
    vals = []
    for kind in {(f["section"], f["language"], f["hand"]) for f in facts.values()}:
        for x, c in usable_pairs(kind):
            for h in (x, c):
                fr = [p for p in pages if p.leaf == h]
                rf = [p for p in pages if p.leaf != h]
                r = core.test_h1a(core.leaf_facts(fr, glyphs), {k: v for k, v in facts.items() if k != h},
                                  table, 200, np.random.default_rng(5), 77)
                if r["sheets"]:
                    vals.append(r["sheets"][0]["value"])
    out["H1a"] = {"effect": float(np.mean(vals)), "sheets x 2 sides": len(vals)}
    usable_all = [p for p in pages if p.leaf in facts and core.usable(facts[p.leaf], table.get(p.leaf))]
    out["H1b"] = core.test_h1b(core.leaf_facts(usable_all, glyphs), {}, table, 500, np.random.default_rng(6), 88)
    out["H1b"] = {k: v for k, v in out["H1b"].items() if k != "sheets"}
    return out


def summary():
    parts = sorted(OUT_DIR.glob("heldback2_proof_part_*.json"))
    rows = {"power": [], "null": []}
    for f in parts:
        d = json.loads(f.read_text(encoding="utf-8"))
        rows[d["mode"]] += d["sets"]
    eff = json.loads((OUT_DIR / "heldback2_open_effects.json").read_text(encoding="utf-8"))["effects"]
    open_eff = {t: eff[t]["effect"] for t in core.CANDIDATES}

    def rates(kept, mode):
        conf = Counter()
        raw = Counter()
        floor = Counter()
        for s in rows[mode]:
            v = core.verdicts(s["results"], kept, open_eff)
            for t in kept:
                conf[t] += v[t]["verdict"] == "confirmed"
                raw[t] += s["results"][t].get("floor met", False) and s["results"][t]["p"] <= 0.05
                floor[t] += bool(s["results"][t].get("floor met", False))
        n = len(rows[mode])
        return {t: {"confirmed": conf[t] / n, "raw p <= 0.05 and floor met": raw[t] / n, "floor met": floor[t] / n}
                for t in kept}, n

    # the gate: drop the weakest test under the bar, work Holm out again, look again
    kept = list(core.CANDIDATES)
    steps = []
    while True:
        pw, n = rates(kept, "power")
        steps.append({"kept": list(kept), "power": {t: pw[t]["confirmed"] for t in kept}})
        under = [t for t in kept if pw[t]["confirmed"] < core.POWER_GATE]
        if not under:
            break
        worst = min(under, key=lambda t: (pw[t]["confirmed"], t))
        kept.remove(worst)
    power_all, n_power = rates(list(core.CANDIDATES), "power")
    power_kept, _ = rates(kept, "power")
    null_kept, n_null = rates(kept, "null")
    null_all, _ = rates(list(core.CANDIDATES), "null")
    sizes = defaultdict(list)
    values = defaultdict(list)
    for s in rows["power"]:
        for t in core.CANDIDATES:
            r = s["results"][t]
            sizes[t].append(r.get("size", 0))
            if r.get("statistic") is not None:
                values[t].append(r["statistic"])
    out = {"what": "HELDBACK2 proof on fake held-back sets drawn from open leaves (HELDBACK2-PLAN.md)",
           "fake sets": {"power": n_power, "null": n_null}, "open effects": open_eff,
           "gate steps": steps, "kept": kept, "dropped": [t for t in core.CANDIDATES if t not in kept],
           "power, Holm over all 8 candidates": power_all, "power, Holm over kept": power_kept,
           "false alarm, Holm over kept": null_kept, "false alarm, Holm over all 8": null_all,
           "size on fake sets (min, median, max)": {t: [min(v), float(np.median(v)), max(v)] for t, v in sizes.items()},
           "statistic on fake sets (min, median, max)": {t: [min(v), float(np.median(v)), max(v)]
                                                         for t, v in values.items() if v}}
    (OUT_DIR / "heldback2_proof.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("kept", "dropped", "gate steps")}, indent=1))
    for t in core.CANDIDATES:
        print(t, "power(all8)", power_all[t]["confirmed"], "rawp", power_all[t]["raw p <= 0.05 and floor met"],
              "null(all8)", null_all[t]["confirmed"], null_all[t]["raw p <= 0.05 and floor met"],
              "size", out["size on fake sets (min, median, max)"][t])


def jsonable(x):
    if isinstance(x, dict):
        return {str(k): jsonable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [jsonable(v) for v in x]
    if isinstance(x, (np.floating,)):
        return float(x)
    if isinstance(x, (np.integer,)):
        return int(x)
    return x


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=("power", "null"))
    ap.add_argument("--start", type=int, default=1)
    ap.add_argument("--count", type=int, default=10)
    ap.add_argument("--open-effects", action="store_true")
    ap.add_argument("--summary", action="store_true")
    args = ap.parse_args()
    if args.open_effects:
        eff = open_effects()
        (OUT_DIR / "heldback2_open_effects.json").write_text(
            json.dumps(jsonable({"what": "HELDBACK2 statistics on all open pages (the open size)", "effects": eff}),
                       indent=1) + "\n", encoding="utf-8")
        print(json.dumps(jsonable({t: {k: v for k, v in r.items() if k in ("effect", "p", "size", "statistic")}
                                   for t, r in eff.items()}), indent=1))
        return
    if args.summary:
        summary()
        return
    sets = []
    for seed in range(args.start, args.start + args.count):
        desc, res = run_one(seed, args.mode)
        sets.append({"description": desc, "results": jsonable(res)})
        print(seed, args.mode, {t: (round(r["p"], 4), r.get("size")) for t, r in res.items()}, flush=True)
    path = OUT_DIR / f"heldback2_proof_part_{args.mode}_{args.start}.json"
    path.write_text(json.dumps(jsonable({"mode": args.mode, "shuffles": SHUFFLES, "sets": sets}), indent=1) + "\n",
                    encoding="utf-8")


if __name__ == "__main__":
    main()
