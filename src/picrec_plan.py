"""Picture-count recipe tests: write the frozen plan file results/picrec_plan.json (STRUCTURE ONLY, no statistic).

The typed shape the real run must find (label runs with label counts, paragraphs with line counts) comes from
results/recipe_structure.json; the join from picrec_core.JOIN; power and false alarm from results/picrec_planted.json.
No page is loaded and no word count of any paragraph is written.

    python -I src/picrec_plan.py
"""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import picrec_core as pc
import picrec_join
from loader import ROOT

RESULTS = ROOT / "results"
FINGERPRINTED = ["src/picrec_real.py", "src/picrec_core.py", "src/loader.py",
                 "results/blindcount/counter_one.json", "results/blindcount/counter_two.json",
                 "results/picrec_planted.json"]
FOR_THE_RECORD = ["src/picrec_plant.py", "src/picrec_join.py", "src/picrec_plan.py", "results/picrec_join.json"]


def sha(rel):
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()


def main():
    struct = json.loads((RESULTS / "recipe_structure.json").read_text(encoding="utf-8"))
    typed = picrec_join.typed_shapes(struct)
    planted = json.loads((RESULTS / "picrec_planted.json").read_text(encoding="utf-8"))
    join = json.loads((RESULTS / "picrec_join.json").read_text(encoding="utf-8"))
    out = {"what": "picture-count recipe tests, frozen plan (PICREC-PLAN.md). Structure only: no statistic on any "
                   "real passage or label.",
           "open recipe pages": struct["open recipe pages"],
           "held-back recipe pages (never loaded)":
               struct["held-back recipe pages (names from data/holdout.json only, never loaded)"],
           "typed shape": typed,
           "join": pc.JOIN,
           "Q1 counts": join["Q1 counts"], "Q2 counts": join["Q2 counts"], "Q3 counts": join["Q3 counts"],
           "tests": pc.TESTS, "test count": len(pc.TESTS), "alpha (Holm over all counted tests)": pc.ALPHA,
           "power gate": pc.POWER_GATE,
           "Q1 power at the strong tie (from the proof)": planted["Q1 power at the strong tie (the power bar)"],
           "Q1 false alarm (from the proof)": planted["Q1 false alarm (nothing planted)"],
           "Q2 power at strong with the real margins (from the proof)":
               planted["Q2 power at strong with the real margins (the power bar)"],
           "worth running": {"Q1": True, "Q2": False, "Q3": False},
           "fixed verdicts before the run": {"Q2": "cannot tell", "Q3": "cannot tell"},
           "sha256": {rel: sha(rel) for rel in FINGERPRINTED},
           "sha256 for the record (not checked by the run)": {rel: sha(rel) for rel in FOR_THE_RECORD}}
    (RESULTS / "picrec_plan.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for k, v in out["sha256"].items():
        print(v, k)
    for k, v in out["sha256 for the record (not checked by the run)"].items():
        print(v, k, "(record)")


if __name__ == "__main__":
    main()
