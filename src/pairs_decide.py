"""PAIRS test: choose the figure, fix the marks on the fix half, measure error rates on the check half.

    python -I src/pairs_decide.py

Reads results/pairs/proof_*.jsonl (made-up texts and real books only) and applies the rule written beforehand in
results/pairs/selection_rule.txt. Writes results/pairs/decision.json and results/pairs/tables.md. No manuscript
text is read.
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import numpy as np  # noqa: E402

import pairs_core as C  # noqa: E402
from loader import ROOT  # noqa: E402

OUT = ROOT / "results" / "pairs"
GROUPS = ["all", "Currier A", "Currier B", "herbal"]
ORDER = list(C.FIGURES)


def load():
    rows = defaultdict(list)
    for g in GROUPS:
        for p in (OUT / f"proof_{g.replace(' ', '_')}.jsonl", OUT / f"proof2_{g.replace(' ', '_')}.jsonl"):
            if not p.exists():
                continue
            for line in p.read_text(encoding="utf-8").splitlines():
                r = json.loads(line)
                if "skipped" not in r:
                    rows[g].append(r)
    return rows


def in_half(r, half):
    return r["half"] in (half, "both")


def sel(rows, kind, half=None, maker=None):
    return [r for r in rows if r["kind"] == kind and (half is None or in_half(r, half))
            and (maker is None or r["maker"] == maker)]


def marks_for(rows, fig):
    none = [r[fig + " score"] for r in sel(rows, "none", "fix")]
    real = [r[fig + " score"] for r in sel(rows, "real", "fix")]
    thin = [r[fig + " score"] for r in sel(rows, "thinned 0.5", "fix")]
    m = {"top": max(none), "low": min(none), "real_lo": min(real), "real_hi": max(real)}
    m["nothing allowed"] = bool(bool(thin) and np.mean([verdict(t, m, True) == "lead" for t in thin]) >= 0.8)
    return m


def verdict(x, m, ignore_nothing_rule=False):
    if m["top"] < x <= max(m["real_hi"] * 1.5, m["real_hi"]):
        return "lead"
    if m["low"] <= x <= m["top"] and (ignore_nothing_rule or m["nothing allowed"]):
        return "nothing"
    return "cannot tell"


def share(xs, m, v):
    return round(float(np.mean([verdict(x, m) == v for x in xs])), 3) if xs else None


def rng_(xs, d=1):
    return f"{min(xs):.{d}f} to {max(xs):.{d}f}" if xs else "-"


def main():
    rows = load()
    # ---- choice, fix half only
    choice = {}
    for fig in ORDER:
        shares, gaps = [], []
        for g in GROUPS:
            none = [r[fig + " score"] for r in sel(rows[g], "none", "fix")]
            real = [r[fig + " score"] for r in sel(rows[g], "real", "fix")]
            top = max(none)
            shares.append(float(np.mean([x > top for x in real])))
            gaps.append(min(real) - top)
        choice[fig] = {"smallest share of real books above every fair no-message text": round(min(shares), 3),
                       "shares by sample": dict(zip(GROUPS, [round(s, 3) for s in shares])),
                       "smallest gap": round(min(gaps), 2)}
    best = max(ORDER, key=lambda f: (choice[f]["smallest share of real books above every fair no-message text"],
                                     -ORDER.index(f)))
    top_share = choice[best]["smallest share of real books above every fair no-message text"]
    tied = [f for f in ORDER
            if top_share - choice[f]["smallest share of real books above every fair no-message text"] <= 0.02]
    best = max(tied, key=lambda f: (choice[f]["smallest gap"], -ORDER.index(f)))
    out = {"choice (fix half)": choice, "chosen figure": best, "tied within 0.02": tied, "samples": {}}
    fig = best
    tables = [f"# PAIRS proof tables (made-up texts and real books only)\n\nChosen figure: **{fig}**\n"]
    for g in GROUPS:
        R = rows[g]
        m = marks_for(R, fig)
        res = {"marks (fix half)": m}
        chk = lambda kind, maker=None: [r[fig + " score"] for r in sel(R, kind, "check", maker)]
        allh = lambda kind, maker=None: [r[fig + " score"] for r in sel(R, kind, None, maker)]
        res["check half: real plain books called lead"] = share(chk("real"), m, "lead")
        res["check half: real books with sheet habits called lead"] = share(chk("real habits"), m, "lead")
        res["check half: real books letter-swapped called lead"] = share(chk("real letter swap"), m, "lead")
        res["check half: fair no-message texts called lead"] = share(chk("none"), m, "lead")
        res["check half: fair no-message texts called nothing"] = share(chk("none"), m, "nothing")
        res["check half: fair no-message, number of texts"] = len(chk("none"))
        res["check half: real plain books, number"] = len(chk("real"))
        by_maker = defaultdict(list)
        for r in sel(R, "none", "check"):
            by_maker[r["maker"]].append(verdict(r[fig + " score"], m))
        res["check half: verdicts by maker"] = {k: dict((v, vs.count(v)) for v in set(vs)) for k, vs in by_maker.items()}
        for s in (0.25, 0.5, 0.75, 0.85, 0.9):
            res[f"thinned {s}: called lead, fix half"] = share([r[fig + " score"] for r in sel(R, f"thinned {s}", "fix")], m, "lead")
            res[f"thinned {s}: called lead, check half"] = share(chk(f"thinned {s}"), m, "lead")
        res["lists"] = {r["name"]: (r[fig + " score"], verdict(r[fig + " score"], m)) for r in sel(R, "real list")}
        res["old project maker"] = [(r[fig + " score"], verdict(r[fig + " score"], m)) for r in sel(R, "old project maker")]
        sweep = {}
        for r in sel(R, "run copier"):
            sweep.setdefault(f"{r['run']:.2f} {r['frm']} keep {r.get('keep', 0.75)}", []).append(r)
        res["run copier: share called lead (all seeds)"] = {
            k: share([r[fig + " score"] for r in v], m, "lead") for k, v in sorted(sweep.items())}
        res["run copier: score range"] = {k: rng_([r[fig + " score"] for r in v]) for k, v in sorted(sweep.items())}
        res["run copier: runs of 3 come back"] = {
            k: rng_([r.get("runs of 3 come back (less shuffled)", float("nan")) for r in v], 3) for k, v in sorted(sweep.items())}
        res["run copier: runs of 2 come back"] = {
            k: rng_([r.get("runs of 2 come back (less shuffled)", float("nan")) for r in v], 3) for k, v in sorted(sweep.items())}
        ok = (res["check half: fair no-message texts called lead"] == 0
              and (res["check half: real plain books called lead"] or 0) >= 0.9)
        res["recommendation"] = "run" if ok else "DO NOT RUN"
        out["samples"][g] = res
        # table of ranges, every figure
        tables.append(f"\n## {g}\n\n| Texts | n | " + " | ".join(ORDER) + " |\n|---|---|" + "---|" * len(ORDER))
        groups = [("Real books, plain", "real", None), ("Real books, sheet habits", "real habits", None),
                  ("Real books, letter swap", "real letter swap", None)]
        groups += [(f"Thinned, {int(s*100)}% filler", f"thinned {s}", None) for s in (0.25, 0.5, 0.75, 0.85, 0.9)]
        groups += [(f"No message: {mk}", "none", mk) for mk in
                   ("copier", "ts_like", "published", "linemaker", "markov", "volvelle", "freqmatch", "picked")]
        groups += [("Old project maker", "old project maker", None), ("Real lists", "real list", None)]
        for label, kind, mk in groups:
            rs = sel(R, kind, None, mk)
            if rs:
                tables.append(f"| {label} | {len(rs)} | " + " | ".join(rng_([r[f + ' score'] for r in rs]) for f in ORDER) + " |")
        for k, v in sorted(sweep.items()):
            tables.append(f"| Run copier {k} | {len(v)} | " + " | ".join(rng_([r[f + ' score'] for r in v]) for f in ORDER) + " |")
        rb = [r for r in R if r["kind"] == "real" and "runs of 3 come back (less shuffled)" in r]
        if rb:
            res["real books: runs of 3 come back"] = rng_([r["runs of 3 come back (less shuffled)"] for r in rb], 3)
            res["real books: runs of 2 come back"] = rng_([r["runs of 2 come back (less shuffled)"] for r in rb], 3)
            for mk in ("copier", "ts_like", "published"):
                xs = [r for r in sel(R, "none", None, mk) if "runs of 3 come back (less shuffled)" in r]
                if xs:
                    res[f"{mk}: runs of 3 come back"] = rng_([r["runs of 3 come back (less shuffled)"] for r in xs], 3)
                    res[f"{mk}: runs of 2 come back"] = rng_([r["runs of 2 come back (less shuffled)"] for r in xs], 3)
    (OUT / "decision.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    (OUT / "tables.md").write_text("\n".join(tables) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=1)[:12000])


if __name__ == "__main__":
    main()
