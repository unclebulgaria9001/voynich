"""Round 17 wheel search: freeze the plan. Writes results/wheel_plan.json with the settings, the structure the real
run must find, the number of hypotheses searched, the test count and the SHA-256 fingerprints of every file the real
run uses. Loads no page.

    python -I src/wheel_plan.py
"""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import wheel_core as cc
import wheel_real as cr
from loader import ROOT

RESULTS = ROOT / "results"
FILES = ["src/wheel_real.py", "src/wheel_core.py", "src/wheel_structure.py", "src/loader.py",
         "data/wheels/lists.json", "results/wheel_planted.json"]


def sha(rel):
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()


def main():
    struct = json.loads((RESULTS / "wheel_structure.json").read_text(encoding="utf-8"))
    planted = json.loads((RESULTS / "wheel_planted.json").read_text(encoding="utf-8"))
    if not planted["proof complete"]:
        sys.exit("REFUSED: the planted proof is not finished; still to run: " + ", ".join(planted["cells still to run"]))
    lists = cc.load_lists()
    hyp = {}
    for fam in cc.FAMILIES:
        hyp[fam] = cc.Prepared(fam, lists[fam], struct["targets"]).hypotheses()
    kept = planted["families kept for the real run"]
    plan = {
        "what": "round 17 wheel search, frozen plan (WHEEL-PLAN.md)",
        "families": {f: {"label sets": cc.FAMILIES[f]["sets"], "mapping types": cc.FAMILIES[f]["types"],
                         "candidate lists": list(json.loads((ROOT / "data/wheels/lists.json").read_text(
                             encoding="utf-8"))[cc.FAMILIES[f]["lists"]])} for f in cc.FAMILIES},
        "families kept for the real run": kept,
        "not run (cannot tell)": cc.NOT_RUN,
        "hypotheses searched per family": hyp,
        "hypotheses searched in all (kept families)": sum(hyp[f]["total"] for f in kept),
        "counted tests (Holm set of round 17)": list(cc.HOLM_SET),
        "counted tests in this run": kept,
        "pass marks": {"Holm over": list(cc.HOLM_SET), "alpha": cc.ALPHA, "check (order shuffle) at most":
                       cc.CHECK_MARK, "power bar": cc.POWER_BAR},
        "settings": {"seed": cr.SEED, "decoy sets": cr.B_REAL, "order shuffles": cr.R_REAL},
        "structure": struct["targets"],
        "decoy pool lines": struct["decoy pool"]["label lines"],
        "reserved wheels": struct["reserved wheels (not used in this round at all)"],
        "sha256": {f: sha(f) for f in FILES},
    }
    (RESULTS / "wheel_plan.json").write_text(json.dumps(plan, indent=1), encoding="utf-8")
    print(json.dumps({k: plan[k] for k in ("families kept for the real run", "hypotheses searched per family",
                                           "hypotheses searched in all (kept families)", "sha256")}, indent=1))


if __name__ == "__main__":
    main()
