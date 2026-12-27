"""Word-shape sheet test (SHAPE-PLAN.md): freeze the plan. Writes results/shape_plan.json: the design the real run
must find again (the sheet test's own, copied from results/sheet_plan.json), the marks, the fingerprints the real
run checks, and a dry run of the real script's analysis on two MADE-UP books. No real page's words are analysed.

    python -I src/shape_plan.py
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import shape_core as hc
import shape_plant as hp
import shape_real as hr
import sheet_core as sc
import sheet_plant as sp
from loader import ROOT

RESULTS = ROOT / "results"
CHECKED = ["src/shape_real.py", "src/shape_core.py", "src/sheet_core.py", "src/sheet_structure.py",
           "src/sheet_real.py", "src/loader.py", "data/structure/bifolios.tsv", "results/shape_planted.json",
           "results/sheet_real.json"]
RECORD = ["src/shape_plant.py", "src/shape_planted_summary.py", "src/shape_size.py", "src/shape_plan.py",
          "src/sheet_plant.py", "src/salt_core.py", "results/sheet_structure.json", "results/sheet_plan.json",
          "results/shape_size.json"]


def main():
    sheet_plan = json.loads((RESULTS / "sheet_plan.json").read_text(encoding="utf-8"))
    planted = json.loads((RESULTS / "shape_planted.json").read_text(encoding="utf-8"))
    struct = json.loads(hp.STRUCT.read_text(encoding="utf-8"))
    design = sc.build_design(struct["leaves"])
    assert json.loads(json.dumps(sc.design_shape(design))) == sheet_plan["shape"]
    by = {l["leaf"]: l for l in struct["leaves"]}
    lists = sp.word_lists()
    makers = {s: sp.FieldMaker(lists[s][0]) for s in lists}
    common = hp.common_signs(lists)
    dry = {}
    for label, kind, x, sigma in (("made-up book, small swap on a quarter of the sheets", "swap2", 0.25, 0.9),
                                  ("made-up book, reference habit in signs only", "habitsign", 0.5, 0.7)):
        rng = np.random.default_rng(61270001)
        book = hp.make_book(kind, x, 0.0, design, by, lists, makers, common, rng, sigma)
        r = hr.analyse(book, design, planted["passes the rule"], 3.96)
        dry[label] = {"p": r["test"]["p"], "verdict": r["verdict"],
                      "chance-spreads": round(r["descriptive only (not tested)"]
                                              ["shape value, chance-spreads above chance"], 2)}
        print(label, dry[label])
    out = {"what": "word-shape sheet test: the frozen plan (SHAPE-PLAN.md)",
           "shape": sheet_plan["shape"],
           "test": "C1 of the sheet test on the swap-proof shape value, one-sided, 10,000 shuffles, seed 20261230",
           "shape value": hc.SHAPE_VALUE, "measures": hc.SHAPE_MEASURES,
           "marks": {"P_HIGH": hc.P_HIGH, "P_LOW": hc.P_LOW}, "test count": 1,
           "planted proof passes the rule": planted["passes the rule"],
           "dry run of the real analysis on made-up books": dry,
           "sha256": {f: hr.sha(ROOT / f) for f in CHECKED},
           "sha256 for the record (not checked by the run)": {f: hr.sha(ROOT / f) for f in RECORD}}
    (RESULTS / "shape_plan.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for f, h in out["sha256"].items():
        print(h, f)


if __name__ == "__main__":
    main()
