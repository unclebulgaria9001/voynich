"""Round 17, families E and F: THE ONE REAL RUN (PICWORD-PLAN.md). Do not run without the owner's yes.

Refuses to start unless results/picword_go.txt exists; refuses if results/picword_real.json already exists; refuses
if the frozen plan (results/picword_plan.json) or the planted proof (results/picword_planted.json) is missing, or
if any fingerprinted file differs from the plan.

Family E is fixed at "cannot tell" by the eligibility rule (results/picword_drawn.json: no drawn thing passed), so
nothing is computed for it. Family F is computed only if its planted power at the reference setting reached 0.6:
on the kept group (herbal pages, Currier A, scribe 1) with the frozen picture table data/picword/pictures.json,
2,000 sheet shuffles. Only open pages are loaded. It writes correlations, chance values and verdicts, never a word.

    python -I src/picword_real.py
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
GO = RESULTS / "picword_go.txt"
OUT = RESULTS / "picword_real.json"
PLAN = RESULTS / "picword_plan.json"
PLANTED = RESULTS / "picword_planted.json"
SEED = 20261777
POWER_BAR = 0.6


def refuse(msg):
    print("REFUSED:", msg)
    sys.exit(1)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def holm(ps, alpha=0.05):
    order = sorted(ps, key=lambda k: ps[k])
    out, stop = {}, False
    for i, k in enumerate(order):
        ok = not stop and ps[k] <= alpha / (len(order) - i)
        stop = stop or not ok
        out[k] = ok
    return out


def main():
    if not GO.exists():
        refuse(f"{GO.name} does not exist; the owner has not said yes")
    if OUT.exists():
        refuse(f"{OUT.name} already exists; the test runs once only")
    if not PLAN.exists() or not PLANTED.exists():
        refuse("the frozen plan or the planted proof is missing")
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    for rel, want in plan["sha256"].items():
        if sha(ROOT / rel) != want:
            refuse(f"{rel} differs from the frozen plan")
    power = json.loads(PLANTED.read_text(encoding="utf-8"))["power at the reference setting"]

    sys.path.insert(0, str(ROOT / "src"))
    import picword_pairs as pp
    from loader import held_back_leaves, load

    pages = load()                                              # open pages only
    held = held_back_leaves()
    assert not any(p.leaf in held for p in pages)
    meta = pp.meta_of(pages)
    table = json.loads(pp.PICS.read_text(encoding="utf-8"))
    design = pp.Design(table, meta)
    by_name = {p.name: p for p in pages}
    res = {"E": {"computed": False, "why": "no drawn thing passed the eligibility rule (results/picword_drawn.json)"}}
    if power.get("F", 0) >= POWER_BAR:
        words = [[[w for l in by_name[x].lines if l.kind[:1] == "P" for w in l.words if "?" not in w]
                  for x in g["names"]] for g in design.groups]
        counts = [[len(w) for w in g] for g in words]
        if counts != plan["paragraph words per page"]:
            refuse("page word counts differ from the plan")
        rng = np.random.default_rng(SEED)
        r = pp.test(design, pp.prepare(design, words, rng), pp.P_REAL, rng)
        res["F"] = {"computed": True, "correlations (W1K1, W1K2, W2K1, W2K2)": r["r"], "min-p": r["minp"],
                    "family p": r["p"], "sheet shuffles": pp.P_REAL}
    else:
        res["F"] = {"computed": False, "why": "planted power under the bar"}
    ps = {f: 1.0 for f in ("A", "C", "E", "F")}
    if res["F"]["computed"]:
        ps["F"] = res["F"]["family p"]
    passed = holm(ps)
    verdicts = {"E": "cannot tell",
                "F": ("lead" if passed["F"] else "nothing") if res["F"]["computed"] else "cannot tell"}
    out = {"what": "round 17 families E and F, the one real run (plan: PICWORD-PLAN.md)", "seed": SEED,
           "results": res, "power at the reference setting": power,
           "Holm over A, C, E, F (A and C at p = 1 in this file)": passed, "verdicts": verdicts}
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("verdicts:", verdicts)


if __name__ == "__main__":
    main()
