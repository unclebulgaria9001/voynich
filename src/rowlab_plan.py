"""Row-label test: write the frozen plan file results/rowlab_plan.json (STRUCTURE ONLY, no statistic).

The shape the real run must find (row sizes and label lengths in signs) is taken from results/recipe_structure.json,
which holds counts and lengths only. No page is loaded here. Dummy words of the right length stand in for the labels,
so the same row code as the real run (rowlab_core.rows_from_lines and LabelSet.shape) gives the shape.

It also does a dry run of the real script's page-reading code (rowlab_real.build_labelset) on stand-in pages built
from the structure file, to check that the code path the real run uses gives the same shape.

    python -I src/rowlab_plan.py
"""
import hashlib
import json
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rowlab_core as rl
import rowlab_real
from loader import ROOT

RESULTS = ROOT / "results"
STRUCT = RESULTS / "recipe_structure.json"
FINGERPRINTED = ["src/rowlab_real.py", "src/rowlab_core.py", "src/loader.py", "results/rowlab_planted.json"]


def sha(rel):
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()


def main():
    struct = json.loads(STRUCT.read_text(encoding="utf-8"))
    pages = {}
    stand_in = []
    for name, d in struct["pages"].items():
        lines = [(l["kind"], [("x",) * n for n in l["lengths"]] if l["kind"][:1] == "L" else []) for l in d["line order"]]
        rows = rl.rows_from_lines(lines)
        if rows:
            pages[name] = rows
        # stand-in page for the real script's reader: words are dummy EVA strings of the right number of signs
        stand_in.append(SimpleNamespace(name=name, lines=[
            SimpleNamespace(kind=l["kind"], words=["o" * n for n in l["lengths"]]) for l in d["line order"]]))
    shape = rl.LabelSet(pages).shape()
    dry = rowlab_real.build_labelset(stand_in, lambda w: list(w), rl).shape()
    assert dry == shape, "the real script's reader gives a different shape"
    planted = json.loads((RESULTS / "rowlab_planted.json").read_text(encoding="utf-8"))
    out = {"what": "row-label test, frozen plan (ROWLAB-PLAN.md). Structure only: no statistic on any real label.",
           "open recipe pages": struct["open recipe pages"],
           "held-back recipe pages (never loaded)":
               struct["held-back recipe pages (names from data/holdout.json only, never loaded)"],
           "shape": shape,
           "tests": rl.TESTS, "test count": len(rl.TESTS), "alpha (Holm over all tests)": rl.ALPHA,
           "power gate": rl.POWER_GATE, "real shuffles": rowlab_real.SHUF, "real seed": rowlab_real.SEED,
           "power at the strong effect (from the proof)": planted["power at the strong effect (question's own plant)"],
           "false alarm (from the proof)": planted["false alarm (null, any question lead)"],
           "sha256": {rel: sha(rel) for rel in FINGERPRINTED},
           "sha256 for the record (not checked by the run)": {rel: sha(rel) for rel in
                                                               ["src/rowlab_plant.py", "src/rowlab_plan.py",
                                                                "src/rowlab_planted_summary.py"]}}
    (RESULTS / "rowlab_plan.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("test count", "sha256", "power at the strong effect (from the proof)",
                                          "false alarm (from the proof)")}, indent=1))
    print({k: v for k, v in shape.items() if not k.startswith("label lengths")})


if __name__ == "__main__":
    main()
