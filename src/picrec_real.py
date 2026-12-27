"""Picture-count recipe tests: THE ONE REAL RUN on the open recipe pages. Do not run without the owner's yes.

It refuses to start unless results/picrec_go.txt exists, refuses if results/picrec_real.json already exists, refuses
if the planted proof (results/picrec_planted.json) or the frozen plan (results/picrec_plan.json) is missing, and
refuses if any fingerprint differs from the plan. Only then does it load pages, and only open pages (load() leaves the
held-back leaves out; the recipe leaves f99 and f102 are held back).

It works out the one counted test (Q1) and writes counts, the statistic, p values and the verdicts. Q2 and Q3 are
"cannot tell" by the plan (too few usable units) and nothing is computed for them. No word is saved or printed: only
how many words each passage has.

    python -I src/picrec_real.py
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
GO = RESULTS / "picrec_go.txt"
OUT = RESULTS / "picrec_real.json"
PLAN = RESULTS / "picrec_plan.json"
PLANTED = RESULTS / "picrec_planted.json"


def refuse(msg):
    print("REFUSED:", msg)
    sys.exit(1)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def typed_from_pages(pages):
    """Pages (objects with .name and .lines; each line has .kind, .words, .starts_paragraph, .ends_paragraph) ->
    page name -> typed structure (label runs; paragraphs with line and word counts)."""
    sys.path.insert(0, str(ROOT / "src"))
    import picrec_core as pc
    out = {}
    for p in pages:
        lines = [(l.kind, len([w for w in l.words if w]), bool(l.starts_paragraph), bool(l.ends_paragraph))
                 for l in p.lines]
        out[p.name] = pc.typed_structure(lines)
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
    import picrec_core as pc
    from loader import held_back_leaves, load

    pages = load()                                           # open pages only
    held = held_back_leaves()
    rec = [p for p in pages if p.section == "pharmaceutical"]
    assert rec and not any(p.leaf in held for p in rec)
    if [p.name for p in rec] != plan["open recipe pages"]:
        refuse("the open recipe pages differ from the plan")
    typed = typed_from_pages(rec)
    if {k: pc.shape_only(v) for k, v in typed.items()} != plan["typed shape"]:
        refuse("the label runs or paragraph line counts differ from the plan")

    counts = {c: pc.read_counter(RESULTS / "blindcount" / f"counter_{c}.json") for c in pc.COUNTERS}
    units = pc.q1_units(counts)
    words = [sum(typed[p]["paras"][x]["words"] for x in paras) for p, g, d, paras in units]
    q = pc.Q1([u[0] for u in units])
    d = {c: [u[2][c] for u in units] for c in pc.COUNTERS}
    res = pc.q1_result(q, d, words)
    planted = json.loads(PLANTED.read_text(encoding="utf-8"))
    power = planted["Q1 power at the strong tie (the power bar)"]
    v = pc.verdicts(res, power)
    out = {"what": "picture-count recipe tests, one real run (plan: PICREC-PLAN.md)",
           "open recipe pages": [p.name for p in rec],
           "Q1 units": [{"page": p, "group": g + 1, "drawings (one)": dd["one"], "drawings (two)": dd["two"],
                         "passage words": w} for (p, g, dd, _), w in zip(units, words)],
           "Q1": res, "arrangements": int(len(q.perms)), "Q1 power at strong": power,
           "test count": len(pc.TESTS), "alpha": pc.ALPHA, "verdicts": v}
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    for c in pc.COUNTERS:
        print(f"Q1 counter {c}: statistic {res[c]['statistic']}  p {res[c]['p']:.5f}")
    print("Q1 p used (larger):", res["p (larger of the two, both must pass)"])
    print("verdicts:", v)


if __name__ == "__main__":
    main()
