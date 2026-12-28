"""TIE3: the one manuscript run of the width tests. WRITTEN, NOT RUN.

    python -I src/tie3_ms.py --run-once      # only after TIE3-PLAN.md (not the draft) is published

What it does, once:
- reads the text ONLY through loader.load() (open pages; held-back pages are never asked for), via
  tie3_gen.layout(): Currier B paragraph lines, unsure spaces kept as spaces;
- uses pairs across SURE spaces that have a measured width in results/gaps_table.csv (the REDUCED size; the real
  text has no full size, because the gap map lacks about one word in six);
- works out the four tests of TIE3-PLAN.md with tie3_core.all_stats and gives each verdict by the marks frozen
  for the reduced size in results/tie3_proof.json; also prints the share of the link that is the same at narrow
  and wide spaces, and the fraction that fades (no verdict on the share: see the plan's limits);
- writes results/tie3_ms.json.

It refuses to run while only the draft plan exists, and refuses a second run if results/tie3_ms.json exists.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import numpy as np

from loader import ROOT
from tie3_core import all_stats
from tie3_gen import layout

PLAN = ROOT / "TIE3-PLAN.md"
PROOF = ROOT / "results/tie3_proof.json"
OUT = ROOT / "results/tie3_ms.json"
TESTS = {
    "1 fade (does part of the link fade with width?)": "fade_z",
    "2 neighbour (width follows the word?)": "nb_gamma_z",
    "3 family difference (is the fading part changed?)": "fam_diff",
    "4 family overall, calibrated (changed?)": "fam_all_cal",
}


def main():
    if "--run-once" not in sys.argv:
        raise SystemExit("Not run: pass --run-once, and only after the plan is published.")
    if not PLAN.exists():
        raise SystemExit("TIE3-PLAN.md (the published plan, not the draft) does not exist yet.")
    if OUT.exists():
        raise SystemExit("results/tie3_ms.json exists: the run happens once.")
    proof = json.loads(PROOF.read_text(encoding="utf-8"))
    marks = {name: proof["sizes"]["reduced"]["tests"][name]["marks"] for name in TESTS}
    lines, pages, kinds, widths = layout()             # open pages only, through loader.load()
    widths = [np.array(w, dtype=float) for w in widths]
    stats = all_stats(lines, widths, pages, None, seed=0)
    out = {"marks (reduced size)": marks, "statistics": stats, "verdicts": {}}
    for name, key in TESTS.items():
        hi, lo = marks[name]["lead if above"], marks[name]["nothing if below"]
        v = stats[key]
        out["verdicts"][name] = "lead" if v > hi else ("nothing" if v < lo else "cannot tell")
    tn, tw = stats["theta_narrow"], stats["theta_wide"]
    out["fraction of the link that fades (no verdict)"] = (tn - tw) / tn if tn else None
    OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
