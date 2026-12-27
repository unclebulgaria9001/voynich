"""Recipe-label test: THE ONE REAL RUN on the open recipe (pharmaceutical) pages. Do not run without the owner's yes.

It refuses to start unless results/recipe_go.txt exists, refuses if results/recipe_real.json already exists, refuses
if the planted proof (results/recipe_planted.json) or the frozen plan (results/recipe_plan.json) is missing, and
refuses if any code fingerprint differs from the plan. Only then does it load pages, and only open pages (load()
leaves the held-back leaves out; f99 and f102 are held back from this section).

It writes counts, statistics, p values and the verdicts only: no label word or paragraph word is saved or printed.

    python -I src/recipe_real.py
"""
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
GO = RESULTS / "recipe_go.txt"
OUT = RESULTS / "recipe_real.json"
PLAN = RESULTS / "recipe_plan.json"
PLANTED = RESULTS / "recipe_planted.json"
SHUF = 10000
SEED = 20261228


def refuse(msg):
    print("REFUSED:", msg)
    sys.exit(1)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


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
    import recipe_core as rc
    from loader import glyphs, held_back_leaves, load

    pages = load()                                           # open pages only
    held = held_back_leaves()
    rec = [p for p in pages if p.section == "pharmaceutical"]
    assert rec and not any(p.leaf in held for p in rec)
    if [p.name for p in rec] != plan["open recipe pages"]:
        refuse("the open recipe pages differ from the plan")
    book_pages = []
    for p in rec:
        lines = [(l.kind, [tuple(glyphs(w)) for w in l.words if w], l.starts_paragraph, l.ends_paragraph)
                 for l in p.lines]
        book_pages.append(rc.page_from_lines(p.name, lines, rule="R2"))
    running = Counter(tuple(glyphs(w)) for p in pages if p.language == "A" and p.section != "pharmaceutical"
                      for l in p.lines if l.kind[:1] == "P" for w in l.words if w)
    herbal_first = []
    for p in pages:
        if p.section == "herbal":
            pl = [l for l in p.lines if l.kind[:1] == "P" and l.words]
            if pl:
                herbal_first.extend(tuple(glyphs(w)) for w in pl[0].words if w)
    book = rc.Book(book_pages, running, herbal_first)
    shape = rc.describe(book)
    if shape != plan["shape"]:
        refuse("the book's shape differs from the plan")

    res = rc.run_all(book, SHUF, SEED)
    planted = json.loads(PLANTED.read_text(encoding="utf-8"))
    power = planted["power at the strong effect (claim's own plant)"]
    v = rc.verdicts(res, power)
    out = {"what": "recipe-label test, one real run on the open recipe pages (plan: RECIPE-PLAN.md)",
           "open recipe pages": [p.name for p in rec], "shape": shape, "shuffles": SHUF, "seed": SEED,
           "match": rc.MATCH, "tests": res, "passes_holm": v["passes_holm"], "power at strong": power,
           "verdicts": v["verdicts"], "test count": len(rc.TESTS)}
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    for t in rc.TESTS:
        r = res[t]
        print(f"{t:11s} observed {r['observed']:.4f}  null {r['null_mean']:.4f}  p {r['p']:.5f}  "
              f"Holm {'pass' if v['passes_holm'][t] else 'no'}")
    print("verdicts:", v["verdicts"])


if __name__ == "__main__":
    main()
