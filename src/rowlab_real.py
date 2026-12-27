"""Row-label test: THE ONE REAL RUN on the open recipe (pharmaceutical) pages. Do not run without the owner's yes.

It refuses to start unless results/rowlab_go.txt exists, refuses if results/rowlab_real.json already exists, refuses
if the planted proof (results/rowlab_planted.json) or the frozen plan (results/rowlab_plan.json) is missing, and
refuses if any fingerprint differs from the plan. Only then does it load pages, and only open pages (load() leaves
the held-back leaves out; the recipe leaves f99 and f102 are held back).

It writes counts, statistics, p values and the verdicts only: no label word is saved or printed.

    python -I src/rowlab_real.py
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
GO = RESULTS / "rowlab_go.txt"
OUT = RESULTS / "rowlab_real.json"
PLAN = RESULTS / "rowlab_plan.json"
PLANTED = RESULTS / "rowlab_planted.json"
SHUF = 10000
SEED = 20261231


def refuse(msg):
    print("REFUSED:", msg)
    sys.exit(1)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def build_labelset(rec, glyphs, rl):
    """Open recipe pages -> LabelSet of plant-label rows (typing order). Pages with no plant label are dropped."""
    pages = {}
    for p in rec:
        lines = [(l.kind, [tuple(glyphs(w)) for w in l.words if w]) for l in p.lines]
        rows = rl.rows_from_lines(lines)
        if rows:
            pages[p.name] = rows
    return rl.LabelSet(pages)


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
    import rowlab_core as rl
    from loader import glyphs, held_back_leaves, load

    pages = load()                                           # open pages only
    held = held_back_leaves()
    rec = [p for p in pages if p.section == "pharmaceutical"]
    assert rec and not any(p.leaf in held for p in rec)
    if [p.name for p in rec] != plan["open recipe pages"]:
        refuse("the open recipe pages differ from the plan")
    ls = build_labelset(rec, glyphs, rl)
    shape = ls.shape()
    if shape != plan["shape"]:
        refuse("the label rows' shape differs from the plan")

    res = rl.run_all(ls, SHUF, SEED)
    planted = json.loads(PLANTED.read_text(encoding="utf-8"))
    power = planted["power at the strong effect (question's own plant)"]
    v = rl.verdicts(res, power)
    out = {"what": "row-label test, one real run on the open recipe pages (plan: ROWLAB-PLAN.md)",
           "open recipe pages": [p.name for p in rec], "shape": shape, "shuffles": SHUF, "seed": SEED,
           "tests": res, "passes_holm": v["passes_holm"], "power at strong": power,
           "verdicts": v["verdicts"], "test count": len(rl.TESTS)}
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    for t in rl.TESTS:
        r = res[t]
        print(f"{t:8s} observed {r['observed']:.4f}  null {r['null_mean']:.4f}  p {r['p']:.5f}  "
              f"Holm {'pass' if v['passes_holm'][t] else 'no'}")
    print("verdicts:", v["verdicts"])


if __name__ == "__main__":
    main()
