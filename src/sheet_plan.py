"""Sheet test: write the frozen plan file results/sheet_plan.json (STRUCTURE ONLY, no statistic on any real word).

The design (usable leaves, blocks, conjugate pairs, comparison pairs, words per leaf) is built from
results/sheet_structure.json with the same code the real run uses (sheet_core.build_design). It also checks the real
script's word-gathering code on stand-in pages (dummy words).

    python -I src/sheet_plan.py
"""
import hashlib
import json
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sheet_core as sc
import sheet_real
from loader import ROOT

RESULTS = ROOT / "results"
FINGERPRINTED = ["src/sheet_real.py", "src/sheet_core.py", "src/sheet_structure.py", "src/loader.py",
                 "data/structure/bifolios.tsv", "results/sheet_planted.json"]
FOR_THE_RECORD = ["src/sheet_plant.py", "src/sheet_plan.py", "src/sheet_planted_summary.py",
                  "results/sheet_structure.json"]


def sha(rel):
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()


def main():
    struct = json.loads((RESULTS / "sheet_structure.json").read_text(encoding="utf-8"))
    design = sc.build_design(struct["leaves"])
    shape = json.loads(json.dumps(sc.design_shape(design)))

    # dry run of the real script's word gathering on stand-in pages: one dummy word per paragraph word
    stand_in = []
    for l in struct["leaves"]:
        if l["leaf"] in design["usable leaves"]:
            stand_in.append(SimpleNamespace(leaf=l["leaf"], lines=[
                SimpleNamespace(kind="P0", words=["o"] * l["paragraph_words"]),
                SimpleNamespace(kind="L0", words=["x"])]))
    got = sheet_real.leaf_words(stand_in, design["usable leaves"], lambda w: list(w))
    assert {n: len(w) for n, w in got.items()} == design["words per leaf"], "word gathering differs"

    # the go file must not exist at plan time (the refusal itself is checked by running sheet_real.py separately)
    assert not (RESULTS / "sheet_go.txt").exists(), "the go file must not exist at plan time"

    by = {l["leaf"]: l for l in struct["leaves"]}
    sheets_used = []
    for a, b in design["conjugate pairs"]:
        sheets_used.append({"sheet": by[a]["sheet"], "leaves": [a, b], "block": "/".join(
            map(str, (by[a]["quire"], by[a]["section"], by[a]["language"], by[a]["hand"]))),
            "distance": abs(by[a]["position_in_quire"] - by[b]["position_in_quire"]),
            "words": [by[a]["paragraph_words"], by[b]["paragraph_words"]],
            "in C1": any(c["pair"] == [a, b] for c in design["C1 pairs"]),
            "in C2": any(c["pair"] == [a, b] for c in design["C2 pairs"])})
    sheets_out = []
    for l in struct["leaves"]:
        if int(l["leaf"][1:]) < int(l["conjugate"][1:]):
            pa, pb = l, by[l["conjugate"]]
            used = [pa["leaf"], pb["leaf"]] in design["conjugate pairs"]
            why = "used" if used else "; ".join(sorted({
                f"{x['leaf']} {x['status']}" for x in (pa, pb) if x["status"] != "open"} | {
                f"{x['leaf']} fold-out" for x in (pa, pb) if x["status"] == "open" and x["foldout"]} | {
                f"{x['leaf']} not one section/style/scribe or text only" for x in (pa, pb)
                if x["status"] == "open" and not x["foldout"] and not sc.usable(x)} | (
                {"leaves differ in section, style or scribe"} if sc.usable(pa) and sc.usable(pb) else set())))
            sheets_out.append({"sheet": pa["sheet"], "leaves": [pa["leaf"], pb["leaf"]], "status": why})
    planted = json.loads((RESULTS / "sheet_planted.json").read_text(encoding="utf-8"))
    out = {"what": "sheet test, frozen plan (SHEET-PLAN.md). Structure only: no statistic on any real word.",
           "shape": shape, "design": {k: design[k] for k in ("blocks", "C1 pairs", "C2 pairs", "n per type")},
           "sheets used": sheets_used, "every sheet and why it is in or out": sheets_out,
           "tests": sc.TESTS, "test count": len(sc.TESTS), "alpha (Holm over all tests)": sc.ALPHA,
           "power gate": sc.POWER_GATE, "power gate uses": "medium planted sheet effect (rho 0.3)",
           "real shuffles": sheet_real.SHUF, "real seed": sheet_real.SEED, "samples per leaf": sc.R,
           "power gate values": planted["power gate values (medium sheet effect, Holm pass rate)"],
           "false alarm (from the proof)": planted["false alarm (nothing planted, any test passes Holm)"],
           "sha256": {rel: sha(rel) for rel in FINGERPRINTED},
           "sha256 for the record (not checked by the run)": {rel: sha(rel) for rel in FOR_THE_RECORD}}
    (RESULTS / "sheet_plan.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("test count", "sha256", "power gate values", "false alarm (from the proof)")}, indent=1))
    print("conjugate pairs:", len(design["conjugate pairs"]), "C1:", len(design["C1 pairs"]),
          "C2:", len(design["C2 pairs"]))
    for s in sheets_out:
        print(s)


if __name__ == "__main__":
    main()
