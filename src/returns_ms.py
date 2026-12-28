"""RETURNS test: the ONE run on the manuscript. NOT RUN. It must not be run until RETURNS-PLAN.md (the published,
non-draft plan) is public, and then it is run once.

What it does, in order:
  1. Refuses to start unless RETURNS-PLAN.md exists in the project root (the draft is RETURNS-PLAN.draft.md) and the
     flag --once is given. Writes nothing to the manuscript files; reads text only through loader.load() (open
     pages only; never held-back pages).
  2. Builds the pages exactly as returns_layout.py did (paragraph lines only, book order) and checks that every
     page's word total matches results/returns/layout.json, so the run uses the layout the proof used.
  3. Normalises words with the EVA merge (returns_core.eva_merge_word: -aiin to -ain, ee to e before -y/-dy, first
     t to k, first sh to ch).
  4. For each sample the proof found big enough (results/returns/decision.json, recommendation "run"), computes the
     figure with returns_core.score_text, same settings as the proof (G, TAU, D, seed 7).
  5. Reads each figure against that sample's marks fixed in decision.json and writes lead / nothing / cannot tell.
     A sample whose recommendation was "DO NOT RUN" is not computed at all.
Output: results/returns/ms_result.json.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import numpy as np  # noqa: E402

import returns_core as C  # noqa: E402
import returns_decide as RD  # noqa: E402
import returns_proof as RP  # noqa: E402
import returns_texts as T  # noqa: E402
from loader import ROOT, load  # noqa: E402


def main():
    if "--once" not in sys.argv or not (ROOT / "RETURNS-PLAN.md").exists():
        raise SystemExit("Not allowed yet: publish RETURNS-PLAN.md first, then run once with --once.")
    out_path = ROOT / "results" / "returns" / "ms_result.json"
    if out_path.exists():
        raise SystemExit("Already run once; see results/returns/ms_result.json.")
    meta, _ = T.layout()
    pages = []
    for p in load():                                   # open pages only
        lines = [l for l in p.lines if l.kind[:1] == "P" and l.words]
        if lines:
            pages.append((p.name, [w for l in lines for w in l.words]))
    assert [n for n, _ in pages] == [m["page"] for m in meta], "page list differs from the proof layout"
    assert [len(w) for _, w in pages] == T.sizes(meta), "word totals differ from the proof layout"
    decision = json.loads(RD.OUT.read_text(encoding="utf-8"))
    result = {}
    for sample, idx in RP.samples(meta).items():
        d = (decision.get(sample) or {}).get(RD.FIG)
        if not d or d["recommendation"] != "run":
            result[sample] = {"computed": False, "why": "proof said DO NOT RUN for this sample"}
            continue
        words = [pages[i][1] for i in idx]
        sheets = [meta[i]["bifolio"] for i in idx]
        r = C.score_text(words, sheets, merge="eva", rng=np.random.default_rng(7))
        r["verdict"] = RD.verdict(r[RD.FIG], d["marks (fix half)"])
        r["marks"] = d["marks (fix half)"]
        result[sample] = r
    out_path.write_text(json.dumps(result, indent=1), encoding="utf-8")
    print(json.dumps({k: v.get("verdict", "not computed") for k, v in result.items()}, indent=1))


if __name__ == "__main__":
    main()
