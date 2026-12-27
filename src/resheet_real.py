"""Sheet re-checks: THE ONE REAL RUN on the open pages. Do not run without the owner's yes. Plan: RESHEET-PLAN.md.

Refuses unless results/resheet_go.txt exists; refuses if results/resheet_real.json exists; refuses if a fingerprint
differs from results/resheet_plan.json; refuses if the pages or the shuffle groups differ from the plan.
Saves numbers and verdicts only, no word.

    python -I src/resheet_real.py
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
GO, OUT, PLAN = RESULTS / "resheet_go.txt", RESULTS / "resheet_real.json", RESULTS / "resheet_plan.json"
SHUF, SEED = 10000, 20261231
RATE_ITEMS = ["1 B one e / two e", "1 B ch / sh", "1 A k / t", "2 one e / two e"]
KEPT = RATE_ITEMS + ["4b labels"]


def refuse(msg):
    print("REFUSED:", msg)
    sys.exit(1)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def shape(rc, pages):
    """Structure only: pages, units, groups and number of arrangements. No rate, no match."""
    items, _ = rc.build(pages)
    L = rc.Labels(pages)
    out = {k: {"pages": [pages[i].name for i in items[k]["idx"]], "cases": items[k]["cases"].tolist(),
               "labels": [items[k]["names"][l] for l in items[k]["lab"]], "arrangements": rc.arrangements(items[k])}
           for k in RATE_ITEMS}
    out["4b labels"] = {"pages": [pages[i].name for i in L.idx], "label words": L.N.tolist(),
                        "arrangements": L.arrangements("section")}
    return out


def compute(pages, shuf=SHUF):
    import numpy as np
    import pagetail_run as pt
    import resheet_core as rc
    items, _ = rc.build(pages)
    res = {}
    for j, k in enumerate(RATE_ITEMS):
        it = items[k]
        rates, _n = pt.page_rates(pt.tokens(pages, k[2] if k[0] == "1" else "B", pt.SWITCHES[it["switch"]]))
        X = np.array([[rates[i] for i in it["idx"]]])
        G = len(it["names"])
        obs = rc.share_stats(X, it["lab"][None, :], it["w"], G)[0]
        null = rc.share_stats(X, rc.sheet_perms(it, shuf, np.random.default_rng([SEED, j])), it["w"], G)
        res[k] = {"share": float(obs[0]), "shuffled mean": float(null.mean()), "p": float(rc.pval(null, obs)[0])}
    L = rc.Labels(pages)
    A = L.C @ L.H
    me = np.arange(len(L.idx))[None, :]
    obs = L.stat(A, me)[0]
    null = L.stat(A, L.perms("section", shuf, np.random.default_rng([SEED, 9])))
    res["4b labels"] = {"extra share found": float(obs), "shuffled mean": float(null.mean()), "p": float(rc.pval(null, obs))}
    # described only, no p value: own page, the sheet's other pages, other sheets (same section and style)
    D = A - L.N[:, None] * L.base[None, :]
    same = L.group[:, None] == L.group[None, :]
    sheet = L.unit[:, None] == L.unit[None, :]
    eye = np.eye(len(L.idx), dtype=bool)
    desc = {}
    for tag, rows in (("all", L.N > 0), ("without the page with most labels", (L.N > 0) & (L.N < L.N.max()))):
        d = {}
        for name, M in (("own page", eye), ("other pages of the sheet", same & sheet & ~eye), ("other sheets", same & ~sheet)):
            use = rows & (M.sum(1) > 0)
            d[name] = {"label words": int(L.N[use].sum()),
                       "extra share found": float(((D * M).sum(1)[use] / M.sum(1)[use]).sum() / L.N[use].sum())}
        desc[tag] = d
    passed = rc.holm({k: res[k]["p"] for k in KEPT})
    verdict = {}
    for k in KEPT:
        good = "weakened" if k == "4b labels" else "stands"          # item 4 can never do better: page or sheet unknown
        verdict[k] = good if passed[k] else ("weakened" if k != "4b labels" and res[k]["p"] <= 0.05 else "withdrawn")
    return {"tests": res, "passes_holm": passed, "verdicts": verdict, "described only (no p value), labels": desc}


def main():
    if not GO.exists():
        refuse(f"{GO.name} does not exist; the owner has not said yes")
    if OUT.exists():
        refuse(f"{OUT.name} already exists; the re-checks run once only")
    if not PLAN.exists():
        refuse("the frozen plan is missing")
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    for rel, want in plan["sha256"].items():
        if sha(ROOT / rel) != want:
            refuse(f"{rel} differs from the frozen plan")
    sys.path.insert(0, str(ROOT / "src"))
    import resheet_core as rc
    from loader import held_back_leaves, load
    pages = load()                                                   # open pages only
    held = held_back_leaves()
    if any(p.leaf in held for p in pages):
        refuse("a held-back leaf was loaded")
    if json.loads(json.dumps(shape(rc, pages))) != plan["shape"]:
        refuse("the pages or shuffle groups differ from the plan")
    out = {"what": "sheet re-checks, one real run on open pages already seen (plan: RESHEET-PLAN.md)", "shuffles": SHUF,
           "seed": SEED, "test count": len(KEPT), **compute(pages)}
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
