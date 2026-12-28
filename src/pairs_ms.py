"""PAIRS test: the ONE run on the manuscript. NOT RUN. Do not run it until PAIRS-PLAN.md (the published, non-draft
plan) is public; then run it once with --run-once.

What it does, in order:
  1. Refuses to start unless PAIRS-PLAN.md exists in the project root (the draft is PAIRS-PLAN.draft.md), the flag
     --run-once is given, and results/pairs/ms_result.json does not exist yet. It reads manuscript text only
     through loader.load() (open pages only; never held-back pages) and writes nothing but ms_result.json.
  2. Builds the pages as src/returns_layout.py did (paragraph lines only, book order) and checks that the page list
     and every page's word total match results/returns/layout.json, so the run uses the layout the proof used.
  3. No spelling merge: page and sheet spelling habits can only lower the figure (they break far matches), and the
     same-page shuffle keeps whatever a page's habits do. Words are used as transliterated.
  4. For each sample whose proof said "run" in results/pairs/decision.json (at most four: all, Currier A,
     Currier B, plant pages), computes the chosen figure with pairs_core.score (same G, TOP, number of shuffles,
     seed 7) and reads it against that sample's marks fixed on the fix half. A sample whose recommendation was
     "DO NOT RUN" is not computed at all.
Output: results/pairs/ms_result.json, with lead / nothing / cannot tell for each computed sample.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import pairs_core as C  # noqa: E402
import pairs_decide as D  # noqa: E402
import returns_texts as RT  # noqa: E402
from loader import ROOT, load  # noqa: E402
from pairs_calibrate import group_meta  # noqa: E402


def main():
    if "--run-once" not in sys.argv or not (ROOT / "PAIRS-PLAN.md").exists():
        raise SystemExit("Not allowed: publish PAIRS-PLAN.md first, then run once with --run-once.")
    out_path = ROOT / "results" / "pairs" / "ms_result.json"
    if out_path.exists():
        raise SystemExit("Already run once; see results/pairs/ms_result.json.")
    meta, _ = RT.layout()
    pages = []
    for p in load():                                   # open pages only
        lines = [l for l in p.lines if l.kind[:1] == "P" and l.words]
        if lines:
            pages.append((p.name, [w for l in lines for w in l.words]))
    assert [n for n, _ in pages] == [m["page"] for m in meta], "page list differs from the proof layout"
    assert [len(w) for _, w in pages] == RT.sizes(meta), "word totals differ from the proof layout"
    by_name = dict(pages)
    decision = json.loads((ROOT / "results" / "pairs" / "decision.json").read_text(encoding="utf-8"))
    fig = decision["chosen figure"]
    result = {"figure": fig}
    for g in D.GROUPS:
        d = decision["samples"].get(g)
        if not d or d["recommendation"] != "run":
            result[g] = {"computed": False, "why": "proof said DO NOT RUN for this sample"}
            continue
        gm = group_meta(meta, g)
        words = [by_name[m["page"]] for m in gm]
        sheets = [m["bifolio"] for m in gm]
        r = C.score(words, sheets, seed=7)
        result[g] = {"score": r[fig + " score"], "marks": d["marks (fix half)"],
                     "verdict": D.verdict(r[fig + " score"], d["marks (fix half)"])}
    out_path.write_text(json.dumps(result, indent=1), encoding="utf-8")
    print(json.dumps({k: (v.get("verdict", "not computed") if isinstance(v, dict) else v) for k, v in result.items()},
                     indent=1))


if __name__ == "__main__":
    main()
