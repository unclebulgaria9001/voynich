"""Round 17 wheel search: THE ONE REAL RUN on the open wheels 67r2, 68r1 and 68r2 (WHEEL-PLAN.md). Do not run
without the owner's yes.

Refuses to start unless results/wheel_go.txt exists; refuses if results/wheel_real.json already exists; refuses
if the frozen plan (results/wheel_plan.json) or the planted proof (results/wheel_planted.json) is missing, if
any fingerprinted file differs from the plan, or if the label sets it finds differ in structure from the plan. Only
open pages are loaded (load() leaves the held-back leaves out), and only the families the proof kept are searched.

It writes scores, chance values, the identity of the best hypothesis of each mapping type (list name, label set,
reading, sign inventory, start, direction) and the verdicts. It never writes or prints a label word or a
sign-for-letter table. A best hypothesis is a candidate to test on a wheel not used here, never a reading.

    python -I src/wheel_real.py             (both families)
    python -I src/wheel_real.py --part A    (then --part C; whichever finishes last writes the result)
"""
import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
GO = RESULTS / "wheel_go.txt"
OUT = RESULTS / "wheel_real.json"
PLAN = RESULTS / "wheel_plan.json"
PLANTED = RESULTS / "wheel_planted.json"
SEED = 20261727
B_REAL = 2000
R_REAL = 1000


def refuse(msg):
    print("REFUSED:", msg)
    sys.exit(1)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", choices=["A", "C"])
    a = ap.parse_args()
    if not GO.exists():
        refuse(f"{GO.name} does not exist; the owner has not said yes")
    if OUT.exists():
        refuse(f"{OUT.name} already exists; the search runs once only")
    if not PLAN.exists() or not PLANTED.exists():
        refuse("the frozen plan or the planted proof is missing")
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    for rel, want in plan["sha256"].items():
        if sha(ROOT / rel) != want:
            refuse(f"{rel} differs from the frozen plan")
    planted = json.loads(PLANTED.read_text(encoding="utf-8"))
    kept = planted["families kept for the real run"]
    power = planted["power at the reference setting (sub_ref)"]
    fams = [f for f in kept if a.part in (None, f)]
    part_path = RESULTS / f"wheel_real_part_{a.part}.json" if a.part else None
    if part_path and part_path.exists():
        refuse(f"{part_path.name} already exists")

    sys.path.insert(0, str(ROOT / "src"))
    import wheel_core as cc
    import wheel_structure as cs
    from loader import glyphs, held_back_leaves, load

    pages = load()                                            # open pages only
    held = held_back_leaves()
    assert not any(p.leaf in held for p in pages)
    by_name = {p.name: p for p in pages}
    structure = plan["structure"]
    labelsets = {}
    for key, spec in cs.TARGETS.items():
        ls = cs.target_lines(by_name[spec["page"]], spec)
        got = {"labels": len(ls), "words per label line": [len(l.words) for l in ls],
               "joined length in signs": [sum(len(glyphs(w)) for w in l.words) for l in ls]}
        for k, v in got.items():
            if structure[key][k] != v:
                refuse(f"label set {key} differs from the plan ({k})")
        labelsets[key] = [list(l.words) for l in ls]
    exclude = set(cs.TARGET_PAGES) | set(cs.RESERVED)
    pool = cc.build_pool(pages, glyphs, exclude)
    del pages, by_name
    if len(pool) != plan["decoy pool lines"]:
        refuse("the decoy pool differs from the plan")
    lists = cc.load_lists()

    res = {}
    for fam in fams:
        t0 = time.time()
        prep = cc.Prepared(fam, lists[fam], structure)
        maker = cc.DecoyMaker(pool, structure, prep.sets)
        rng = np.random.default_rng([SEED, ord(fam)])
        D = cc.null_matrix(prep, maker, B_REAL, rng)
        mine = {s: labelsets[s] for s in prep.sets}
        best, where = prep.evaluate(mine, want_best=True)
        scores = [best[t] for t in prep.types]
        m, fp = cc.family_p(scores, D)
        chk = cc.check_p(prep, mine, scores, R_REAL, rng)
        per_type = {t: (1 + int((D[:, j] >= scores[j] - 1e-12).sum())) / (B_REAL + 1)
                    for j, t in enumerate(prep.types)}
        res[fam] = {"types": prep.types, "best score per type": {t: round(best[t], 4) for t in prep.types},
                    "best hypothesis per type (candidate to test, not a reading)":
                        {t: list(map(str, where[t])) for t in prep.types},
                    "chance value per type (against decoys)": per_type, "min-p": m, "family p": fp,
                    "check p (order shuffle)": chk, "decoy sets": B_REAL, "order shuffles": R_REAL,
                    "decoy score summary": {t: {"mean": round(float(D[:, j].mean()), 4),
                                                "max": round(float(D[:, j].max()), 4)}
                                            for j, t in enumerate(prep.types)},
                    "hypotheses searched": prep.hypotheses(), "seconds": round(time.time() - t0, 1)}
        print(fam, "family p", fp, "check p", chk)

    if part_path:
        part_path.write_text(json.dumps({"part": a.part, "results": res}, indent=1), encoding="utf-8")
        parts = [RESULTS / f"wheel_real_part_{f}.json" for f in kept]
        if not all(p.exists() for p in parts):
            print("part written; the other part is still to run")
            return
        res = {}
        for p in parts:
            res.update(json.loads(p.read_text(encoding="utf-8"))["results"])
    fam_p = {f: res[f]["family p"] for f in res}
    chk_p = {f: res[f]["check p (order shuffle)"] for f in res}
    v, passed = cc.verdicts(fam_p, chk_p, power)
    out = {"what": "round 17 wheel search, the one real run (plan: WHEEL-PLAN.md)", "seed": SEED,
           "families searched": sorted(res), "results": res, "power at the reference setting": power,
           "Holm over the counted families (others of round 17 at p = 1 in this file)": passed,
           "verdicts": v, "not run": cc.NOT_RUN}
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("verdicts:", v)


if __name__ == "__main__":
    main()
