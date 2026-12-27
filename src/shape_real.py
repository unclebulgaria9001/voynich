"""Word-shape sheet test: THE ONE REAL RUN on the open leaves. Do not run without the owner's yes.

It refuses to start unless results/shape_go.txt exists, refuses if results/shape_real.json already exists, refuses if
the planted proof summary (results/shape_planted.json) or the frozen plan (results/shape_plan.json) is missing, and
refuses if any fingerprint differs from the plan. Only then does it load pages, and only open pages (load() leaves the
held-back leaves out). It then refuses if the usable leaves, their word counts or the pairs differ from the plan
(they are the sheet test's own).

ONE counted test: the sheet test's C1 on the swap-proof shape value (src/shape_core.py), 10,000 shuffles.
It writes statistics, the p value and the verdict only: no word is saved or printed.

    python -I src/shape_real.py
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
GO = RESULTS / "shape_go.txt"
OUT = RESULTS / "shape_real.json"
PLAN = RESULTS / "shape_plan.json"
PLANTED = RESULTS / "shape_planted.json"
SHEET_REAL = RESULTS / "sheet_real.json"
SHUF = 10000
SEED = 20261230


def refuse(msg):
    print("REFUSED:", msg)
    sys.exit(1)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def analyse(words, design, passes_rule, sign_spreads, shuf=SHUF, seed=SEED):
    """The whole analysis, on whatever leaf words it is given (the plan dry-runs it on made-up books).
    sign_spreads: the published number of chance-spreads of the sheet test's sign value (for the ratio only)."""
    import numpy as np
    import shape_core as hc
    import sheet_core as sc

    book = hc.Book(words, design, seed + 1)
    mats, raw = book.matrices({"shape value": hc.SHAPE_MEASURES})
    res = hc.c1_tests(sc.Tester(design), mats, shuf, seed + 2)["shape value"]
    verdict = hc.read_rule(res["p"]) if passes_rule else "cannot tell"

    # descriptive only, not tested
    names = design["usable leaves"]
    ix = {n: i for i, n in enumerate(names)}
    pairs = [tuple(p) for p in design["within-block pairs"]]
    look = {p: i for i, p in enumerate(pairs)}
    M = mats["shape value"]
    per_measure, per_sheet = {}, []
    for c in design["C1 pairs"]:
        a, b = c["pair"]
        per_sheet.append(float(M[ix[a], ix[b]] - np.mean([M[ix[x], ix[y]] for x, y in c["others"]])))
    for m in hc.SHAPE_MEASURES:
        d = []
        for c in design["C1 pairs"]:
            a, b = c["pair"]
            d.append(raw[m][look[(a, b)]] - np.mean([raw[m][look[tuple(o)]] for o in c["others"]]))
        per_measure[m] = float(np.mean(d))
    spreads = (res["observed"] - res["null_mean"]) / res["null_sd"]
    return {"test": res, "marks": {"P_HIGH": hc.P_HIGH, "P_LOW": hc.P_LOW}, "verdict": verdict,
            "descriptive only (not tested)": {
                "shape value, chance-spreads above chance": float(spreads),
                "published sign value, chance-spreads above chance": sign_spreads,
                "ratio of the two": float(spreads / sign_spreads),
                "sheets leaning to 'more alike'": int(sum(v > 0 for v in per_sheet)),
                "sheets": len(per_sheet),
                "mean same-sheet minus other-pair difference, per measure (raw units)": per_measure}}


def main():
    if not GO.exists():
        refuse(f"{GO.name} does not exist; the owner has not said yes")
    if OUT.exists():
        refuse(f"{OUT.name} already exists; the test runs once only")
    if not PLANTED.exists() or not PLAN.exists():
        refuse("the planted proof or the frozen plan is missing")
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    for rel, want in plan["sha256"].items():
        if sha(ROOT / rel) != want:
            refuse(f"{rel} differs from the frozen plan")

    sys.path.insert(0, str(ROOT / "src"))
    import sheet_core as sc
    import sheet_structure as ss
    from loader import glyphs, held_back_leaves, load
    from sheet_real import leaf_words

    pages = load()                                           # open pages only
    held = held_back_leaves()
    assert not any(p.leaf in held for p in pages)
    leaves, mismatches = ss.build_leaves(pages)
    if mismatches:
        refuse("the transliteration headers no longer agree with the sheet table")
    design = sc.build_design(leaves)
    if json.loads(json.dumps(sc.design_shape(design))) != plan["shape"]:
        refuse("the usable leaves, word counts or pairs differ from the plan")
    words = leaf_words(pages, design["usable leaves"], glyphs)
    if {n: len(w) for n, w in words.items()} != design["words per leaf"]:
        refuse("word counts differ from the plan")

    planted = json.loads(PLANTED.read_text(encoding="utf-8"))
    c1 = json.loads(SHEET_REAL.read_text(encoding="utf-8"))["tests"]["C1"]
    sign_spreads = (c1["observed"] - c1["null_mean"]) / c1["null_sd"]
    out = {"what": "word-shape sheet test, one real run on the open leaves (plan: SHAPE-PLAN.md)",
           "shuffles": SHUF, "seed": SEED, "test count": 1,
           "planted proof passes the rule": planted["passes the rule"]}
    out.update(analyse(words, design, planted["passes the rule"], sign_spreads))
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    r = out["test"]
    print(f"shape value C1: observed {r['observed']:.4f}  null {r['null_mean']:.4f}  spread {r['null_sd']:.4f}  "
          f"p {r['p']:.5f}")
    print("verdict:", out["verdict"])


if __name__ == "__main__":
    main()
