"""Recount of claim B's two observed shares from the recipe-label run (RECIPE-RESULT.md).

This is a recount of numbers already published in results/recipe_real.json, written separately so it does not
import recipe_core. It is not a new test: it works out no chance value and no shuffle, only the two observed shares.

  label words  : every word on a label line (kind starting "L") of the open recipe (pharmaceutical) pages
  running text : every word on a paragraph line (kind starting "P") of the open Currier A pages outside the
                 recipe section (the definition in RECIPE-PLAN.md, 6,720 words)
  B_unseen     : share of label words that never occur in the running text
  B_atmost1    : share of label words that occur at most once in the running text

Words are compared as whole EVA strings, which is the same as comparing them sign by sign.
Run: python -I src/recipe_b_recount.py   (open pages only; held-back leaves are never loaded)
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from loader import load  # noqa: E402  (open pages only)

pages = load()
recipe = [p for p in pages if p.section == "pharmaceutical"]
labels = [w for p in recipe for l in p.lines if l.kind[:1] == "L" for w in l.words if w]
running = Counter(w for p in pages if p.language == "A" and p.section != "pharmaceutical"
                  for l in p.lines if l.kind[:1] == "P" for w in l.words if w)

unseen = sum(1 for w in labels if running[w] == 0)
atmost1 = sum(1 for w in labels if running[w] <= 1)
out = {
    "what": "recount of claim B's observed shares (not a new test; no chance values worked out)",
    "open recipe pages": [p.name for p in recipe],
    "label words": len(labels),
    "running-text words": sum(running.values()),
    "never in running text": unseen,
    "at most once in running text": atmost1,
    "B_unseen share": round(unseen / len(labels), 4),
    "B_atmost1 share": round(atmost1 / len(labels), 4),
}
(ROOT / "results/recipe_b_recount.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
print(json.dumps(out, indent=1))
