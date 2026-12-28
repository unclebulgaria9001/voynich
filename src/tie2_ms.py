"""TIE2: the one manuscript run of the chosen-or-changed test. WRITTEN, NOT RUN.

    python -I src/tie2_ms.py --run-once      # only after TIE2-PLAN.md (not the draft) is published

What it does, once:
- reads the text ONLY through loader.load() (open pages; held-back pages are never asked for);
- takes the Currier B paragraph lines, with unsure spaces kept as spaces (commas="split");
- uses pairs across SURE spaces only (unsure spaces and drawings are left out);
- computes the main version of the statistic (tie2_core.score, version named in results/tie2_proof.json)
  and gives the verdict by the pass marks frozen there;
- also prints the other three versions, which do not enter the verdict;
- writes results/tie2_ms.json.

It refuses to run while only the draft plan exists, and refuses a second run if results/tie2_ms.json exists.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from loader import ROOT, glyphs, load
from tie2_core import pooled_score, score

PLAN = ROOT / "TIE2-PLAN.md"
PROOF = ROOT / "results/tie2_proof.json"
OUT = ROOT / "results/tie2_ms.json"
VERSIONS = {
    "strata": lambda x, g: score(x, g),
    "strata, no n l r": lambda x, g: score(x, g, drop_ends=("n", "l", "r")),
    "middle only": lambda x, g: score(x, g, strata=(0,)),
    "no strata": lambda x, g: pooled_score(x, g),
}


def manuscript_lines():
    lines, gaps = [], []
    for p in load():                                   # open pages only
        if p.language != "B":
            continue
        for l in p.lines:
            if l.kind[0] == "P" and l.words:
                lines.append([tuple(glyphs(w)) for w in l.words])
                gaps.append([g == "." for g in l.gaps])
    return lines, gaps


def main():
    if "--run-once" not in sys.argv:
        raise SystemExit("Not run: pass --run-once, and only after the plan is published.")
    if not PLAN.exists():
        raise SystemExit("TIE2-PLAN.md (the published plan, not the draft) does not exist yet.")
    if OUT.exists():
        raise SystemExit("results/tie2_ms.json exists: the run happens once.")
    proof = json.loads(PROOF.read_text(encoding="utf-8"))
    marks = proof["marks (lead above, nothing below)"]
    main_version = proof["main version"]
    lines, gaps = manuscript_lines()
    out = {"main version": main_version, "marks": marks, "versions": {}}
    for name, f in VERSIONS.items():
        r = f(lines, gaps)
        hi, lo = marks[name]
        r["verdict by its own marks"] = "lead" if r["dll"] > hi else ("nothing" if r["dll"] < lo else "cannot tell")
        out["versions"][name] = r
    out["verdict"] = out["versions"][main_version]["verdict by its own marks"]
    OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
