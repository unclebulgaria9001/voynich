"""Plants-come-twice test: THE ONE REAL RUN on the open early plant, late plant and recipe pages. Do not run without
the owner's yes.

It refuses to start unless results/twice_go.txt exists, refuses if results/twice_real.json already exists, refuses
if the planted proof (results/twice_planted.json) or the frozen plan (results/twice_plan.json) is missing, and refuses
if any fingerprint differs from the plan. Only then does it load pages, and only open pages (load() leaves the
held-back leaves out). It refuses if the groups, sheets or word counts differ from the plan.

It writes counts, statistics, p values and the verdicts only: no word is saved or printed.

    python -I src/twice_real.py
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
GO = RESULTS / "twice_go.txt"
OUT = RESULTS / "twice_real.json"
PLAN = RESULTS / "twice_plan.json"
PLANTED = RESULTS / "twice_planted.json"
SEED = 20261241


def refuse(msg):
    print("REFUSED:", msg)
    sys.exit(1)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def build_book(pages, glyphs, tc):
    """Open loader pages -> twice_core.Book. Only pages that fall in a group are kept."""
    out = []
    for p in pages:
        leafno = tc.leaf_number(p.leaf)
        role = tc.role_of(p.section, p.language, p.hand, leafno)
        if role:
            out.append({"name": p.name, "role": role, "leafno": leafno, "sheet": f"{p.quire}{p.bifolio}",
                        "words": tc.running_words(p, glyphs)})
    return tc.Book(out)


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
    import twice_core as tc
    from loader import glyphs, held_back_leaves, load

    pages = load()                                           # open pages only
    held = held_back_leaves()
    assert not any(p.leaf in held for p in pages)
    book = build_book(pages, glyphs, tc)
    shape = book.shape()
    if shape != plan["shape"]:
        refuse("the groups, sheets or word counts differ from the plan")

    planted = json.loads(PLANTED.read_text(encoding="utf-8"))
    family = planted["counted family"]
    power = planted["power at the strong effect (each test's own plant)"]
    res = tc.run_all(book, SEED, tests=family)               # only the frozen family, plus the three gates
    v = tc.verdicts(res, family, power)
    out = {"what": "plants-come-twice test, one real run (plan: TWICE-PLAN.md)", "shape": shape, "seed": SEED,
           "tests": res, "passes_holm": v["passes_holm"], "gate_tripped": v["gate_tripped"],
           "power at strong": power, "verdicts": v["verdicts"],
           "counted family": family,
           "test count": {"decisions under Holm": len(family), "nearness gates": len(tc.GATES)}}
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    for t in family:
        print(f"{t:10s} p {res[t]['p']:.4f}  Holm {'pass' if v['passes_holm'][t] else 'no'}")
    for g in tc.GATES:
        print(f"{g:12s} p {res[g]['p']:.4f}")
    print("verdicts:", v["verdicts"])


if __name__ == "__main__":
    main()
