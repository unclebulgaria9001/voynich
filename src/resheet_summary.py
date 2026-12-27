"""Put the proof files together: which items clear the power bar, and the full Holm rule over the kept ones.

The bar: at least 0.6 of fakes at the strictest Holm mark (0.05 / number of counted tests), with the published size of
effect on top of a medium sheet effect (0.3 of the page-to-page spread, SHEET-PLAN.md's medium). Items under the bar
are dropped, weakest first, and the mark is worked out again. Reads only files made from fake books.

    python -I src/resheet_summary.py
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import resheet_core as rc
from loader import ROOT

R = ROOT / "results"
it = {}
for part in ("rates", "guess", "labels"):
    it.update(json.loads((R / f"resheet_proof_{part}.json").read_text(encoding="utf-8"))["items"])
arr = {}
for k, v in it.items():
    c = v["cells"]
    if k == "4 labels":
        for t in ("4a", "4b"):
            arr[t + " labels"] = {"effect": c["page tie on a sheet tie, published lift"][t]["p"],
                                  "strong sheet": c["page tie on a double sheet tie, published lift"][t]["p"],
                                  "none": c["sheet tie 0.5" if t == "4a" else "nothing"][t]["p"]}
    else:
        arr[k] = {"effect": c["sheet 0.3, published size"]["new"]["p"], "strong sheet": c["sheet 0.5, published size"]["new"]["p"],
                  "none": c["sheet 0.5, no group effect"]["new"]["p"]}
kept, dropped = list(arr), []
while True:
    mark = .05 / len(kept)
    pw = {k: float((np.array(arr[k]["effect"]) <= mark + 1e-12).mean()) for k in kept}
    low = min(pw, key=pw.get)
    if pw[low] >= rc.POWER_GATE:
        break
    dropped.append({"item": low, "power": round(pw[low], 3), "mark": round(mark, 5)})
    kept.remove(low)
rng = np.random.default_rng(1)


def joint(col, n=4000):
    hit, anyhit = {k: 0 for k in kept}, 0
    for _ in range(n):
        h = rc.holm({k: arr[k][col][rng.integers(len(arr[k][col]))] for k in kept})
        anyhit += any(h.values())
        for k in kept:
            hit[k] += h[k]
    return {**{k: round(v / n, 3) for k, v in hit.items()}, "any": round(anyhit / n, 3)}


out = {"kept": kept, "dropped in this order": dropped, "strictest mark": .05 / len(kept),
       "power at the strictest mark": {k: round(v, 3) for k, v in pw.items()},
       "power at the strictest mark, stronger sheet effect (0.5)":
           {k: round(float((np.array(arr[k]["strong sheet"]) <= .05 / len(kept) + 1e-12).mean()), 3) for k in kept},
       "Holm, all effects real (items drawn apart)": joint("effect"), "Holm, none real (sheet effect 0.5 only)": joint("none")}
(R / "resheet_proof_summary.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
print(json.dumps(out, indent=1))
