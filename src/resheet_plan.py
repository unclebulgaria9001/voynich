"""Freeze the sheet re-check plan: rehearse the run's code on a scrambled stand-in book, then save the structure and the
fingerprints in results/resheet_plan.json. No corrected statistic is worked out with the real labels in place.

    python -I src/resheet_plan.py
"""
import copy
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import resheet_core as rc
import resheet_real as rr
from loader import ROOT, load

FILES = ["src/resheet_real.py", "src/resheet_core.py", "src/loader.py", "src/pagetail_run.py", "src/hands2_run.py",
         "src/labelref_run.py", "src/nearcopy_run.py", "data/tie_split.json", "data/holdout.json",
         "data/transliteration/ZL3b-n.txt"]


def stand_in(pages, rng):
    """Every word is dealt again over the whole book: paragraph words inside a writing style, all other words apart."""
    pages = copy.deepcopy(pages)
    pools, slots = {}, {}
    for p in pages:
        for l in p.lines:
            k = (l.kind[:1], p.language)
            if l.kind[:1] == "L":
                k = "L"
            pools.setdefault(k, []).extend(l.words)
            slots.setdefault(k, []).append(l)
    for k, ws in pools.items():
        rng.shuffle(ws)
        it = iter(ws)
        for l in slots[k]:
            l.words = [next(it) for _ in l.words]
    return pages


def main():
    pages = load()
    for s in range(3):
        r = rr.compute(stand_in(pages, random.Random(s)), 2000)
        print("rehearsal", s, {k: round(v["p"], 3) for k, v in r["tests"].items()}, r["verdicts"])
    plan = {"what": "structure and fingerprints for RESHEET-PLAN.md", "shape": rr.shape(rc, pages),
            "sha256": {f: rr.sha(ROOT / f) for f in FILES}}
    (ROOT / "results" / "resheet_plan.json").write_text(json.dumps(plan, indent=1), encoding="utf-8")
    for f, h in plan["sha256"].items():
        print(h, f)


if __name__ == "__main__":
    main()
