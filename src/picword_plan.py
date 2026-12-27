"""Round 17, families E and F: freeze the plan. Writes results/picword_plan.json with the settings, the page word
counts the real run must find (structure only), the test count and the SHA-256 fingerprints. Reads word COUNTS of
the kept group's pages, never the words.

    python -I src/picword_plan.py
"""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import picword_pairs as pp
import picword_real as pr
from loader import ROOT, held_back_leaves, load

RESULTS = ROOT / "results"
FILES = ["src/picword_real.py", "src/picword_pairs.py", "src/loader.py", "data/picword/pictures.json",
         "data/picword/drawn.json", "results/picword_drawn.json", "results/picword_planted.json"]


def sha(rel):
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()


def main():
    pages = load()
    assert not any(p.leaf in held_back_leaves() for p in pages)
    meta = pp.meta_of(pages)
    table = json.loads(pp.PICS.read_text(encoding="utf-8"))
    design = pp.Design(table, meta)
    by_name = {p.name: p for p in pages}
    counts = [[sum(len([w for w in l.words if "?" not in w]) for l in by_name[x].lines if l.kind[:1] == "P")
               for x in g["names"]] for g in design.groups]
    planted = json.loads((RESULTS / "picword_planted.json").read_text(encoding="utf-8"))
    plan = {"what": "round 17 families E and F, frozen plan (PICWORD-PLAN.md)",
            "families": {"E": "a drawn thing has a word: fixed at cannot tell by the eligibility rule",
                         "F": "similar pictures, shared words: kept groups " + ", ".join(g["group"] for g in design.groups)},
            "power at the reference setting": planted["power at the reference setting"],
            "counted tests (Holm set of round 17)": ["A", "C", "E", "F"],
            "hypotheses in F": "4 (shared words or spelling habits, all cross-sheet pairs or matched for distance)",
            "settings": {"seed": pr.SEED, "sheet shuffles": pp.P_REAL, "samples per page": pp.SAMPLES,
                         "sample size cap": pp.CAP, "distance bands": pp.BANDS},
            "cross-sheet pairs per kept group": {g["group"]: int(len(g["iu"])) for g in design.groups},
            "smallest paragraph word count in the kept group": min(min(c) for c in counts),
            "paragraph words per page": counts,
            "sha256": {f: sha(f) for f in FILES}}
    (RESULTS / "picword_plan.json").write_text(json.dumps(plan, indent=1), encoding="utf-8")
    print(json.dumps({k: plan[k] for k in ("power at the reference setting", "cross-sheet pairs per kept group",
                                           "smallest paragraph word count in the kept group", "sha256")}, indent=1))


if __name__ == "__main__":
    main()
