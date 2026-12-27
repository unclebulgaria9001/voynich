"""Plants-come-twice test: write the frozen plan file results/twice_plan.json (STRUCTURE ONLY, no statistic).

The groups the real run must find (pages, sheets, running-word counts) are taken from results/twice_structure.json,
which holds names, tags and counts only. No page is loaded here.

It also does a dry run of the real script's page-reading code (twice_real.build_book) on stand-in pages built from
the structure file (dummy words of the right number), to check that the code path the real run uses gives the same
groups and counts.

    python -I src/twice_plan.py
"""
import hashlib
import json
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import twice_core as tc
import twice_real
from loader import ROOT

RESULTS = ROOT / "results"
FINGERPRINTED = ["src/twice_real.py", "src/twice_core.py", "src/loader.py", "results/twice_planted.json"]
RECORD = ["src/twice_plant.py", "src/twice_plan.py", "src/twice_planted_summary.py", "src/twice_structure.py",
          "results/twice_structure.json"]


def sha(rel):
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()


def main():
    struct = json.loads((RESULTS / "twice_structure.json").read_text(encoding="utf-8"))
    stand_in = []
    for name, d in struct["pages in groups"].items():
        stand_in.append(SimpleNamespace(
            name=name, leaf=d["leaf"], quire=d["quire"], bifolio=d["bifolio"], section=d["section"],
            language=d["language"], hand=d["hand"],
            lines=[SimpleNamespace(kind="P0", words=["o"] * d["running words"])]))
    dry = twice_real.build_book(stand_in, lambda w: list(w), tc).shape()
    assert dry == struct["shape"], "the real script's reader gives different groups or counts"
    planted = json.loads((RESULTS / "twice_planted.json").read_text(encoding="utf-8"))
    out = {"what": "plants-come-twice test, frozen plan (TWICE-PLAN.md). Structure only: no statistic on any real "
                   "early plant, late plant or recipe page.",
           "shape": struct["shape"],
           "left out": {k: {"language": v["language"], "hand": v["hand"]}
                        for k, v in struct["plant and recipe pages left out"].items()},
           "candidate tests": tc.ALL_TESTS, "counted family": planted["counted family"],
           "test count": {"decisions under Holm": len(planted["counted family"]), "nearness gates": len(tc.GATES)},
           "alpha (Holm over the counted family)": tc.ALPHA, "gate alpha (uncorrected)": tc.GATE_ALPHA,
           "power gate": tc.POWER_GATE, "leaves excluded either side": tc.EXCLUDE_WITHIN,
           "gate near and far (leaves)": [tc.GATE_NEAR, tc.GATE_FAR], "reference draws": tc.K_DRAWS,
           "smoothing": tc.SMOOTH, "real seed": twice_real.SEED,
           "power at the strong effect (from the proof)": planted["power at the strong effect (each test's own plant)"],
           "false alarm (from the proof)": planted["false alarm (null, any question lead)"],
           "sha256": {rel: sha(rel) for rel in FINGERPRINTED},
           "sha256 for the record (not checked by the run)": {rel: sha(rel) for rel in RECORD}}
    (RESULTS / "twice_plan.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("counted family", "test count", "sha256",
                                          "power at the strong effect (from the proof)",
                                          "false alarm (from the proof)")}, indent=1))


if __name__ == "__main__":
    main()
