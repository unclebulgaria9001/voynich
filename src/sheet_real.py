"""Sheet test: THE ONE REAL RUN on the open leaves. Do not run without the owner's yes.

It refuses to start unless results/sheet_go.txt exists, refuses if results/sheet_real.json already exists, refuses if
the planted proof summary (results/sheet_planted.json) or the frozen plan (results/sheet_plan.json) is missing, and
refuses if any fingerprint differs from the plan. Only then does it load pages, and only open pages (load() leaves the
held-back leaves out). It then refuses if the usable leaves, their word counts or the pairs differ from the plan.

It writes statistics, p values and the verdicts only: no word is saved or printed.

    python -I src/sheet_real.py
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
GO = RESULTS / "sheet_go.txt"
OUT = RESULTS / "sheet_real.json"
PLAN = RESULTS / "sheet_plan.json"
PLANTED = RESULTS / "sheet_planted.json"
SHUF = 10000
SEED = 20261228


def refuse(msg):
    print("REFUSED:", msg)
    sys.exit(1)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def leaf_words(pages, names, glyphs):
    """Open pages -> leaf name -> paragraph words as sign tuples, for the named leaves only."""
    want = set(names)
    out = {n: [] for n in names}
    for p in pages:
        if p.leaf in want:
            for l in p.lines:
                if l.kind[:1] == "P":
                    out[p.leaf].extend(tuple(glyphs(w)) for w in l.words if w)
    return out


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

    samples = sc.LeafSamples(words, design, SEED + 1)
    mats, raw = sc.pair_matrices(samples, design)
    res = sc.Tester(design).run(mats, SHUF, SEED + 2)
    planted = json.loads(PLANTED.read_text(encoding="utf-8"))
    power = planted["power gate values (medium sheet effect, Holm pass rate)"]
    v = sc.verdicts(res, power)

    # descriptive only, not tested: each measure's conjugate-minus-other-pairs difference (C1 layout, raw units)
    pairs = [tuple(p) for p in design["within-block pairs"]]
    look = {p: i for i, p in enumerate(pairs)}
    desc = {}
    for m in sc.PRIMARY + sc.SECONDARY:
        d = []
        for c in design["C1 pairs"]:
            a, b = c["pair"]
            others = [raw[m][look[tuple(o)]] for o in c["others"]]
            d.append(raw[m][look[(a, b)]] - sum(others) / len(others))
        desc[m] = sum(d) / len(d)
    out = {"what": "sheet test, one real run on the open leaves (plan: SHEET-PLAN.md)",
           "shape": plan["shape"], "shuffles": SHUF, "seed": SEED, "tests": res,
           "passes_holm": v["passes_holm"], "power gate values": power, "verdicts": v["verdicts"],
           "test count": len(sc.TESTS),
           "descriptive only (not tested): mean conjugate minus other-pair value, per measure": desc}
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    for t in sc.TESTS:
        r = res[t]
        print(f"{t}: observed {r['observed']:.4f}  null {r['null_mean']:.4f}  p {r['p']:.5f}  "
              f"Holm {'pass' if v['passes_holm'][t] else 'no'}")
    print("verdicts:", v["verdicts"])


if __name__ == "__main__":
    main()
