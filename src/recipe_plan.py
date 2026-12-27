"""Recipe-label test: write the frozen plan (settings, open pages, shape, fingerprints) to results/recipe_plan.json.

The shape is counts only (from the open recipe pages' structure: how many labels, groups, paragraph words), the same
counts the real run must find before it computes anything. No statistic is computed here.

    python -I src/recipe_plan.py
"""
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recipe_core as rc
from loader import ROOT, glyphs, load

RESULTS = ROOT / "results"
FILES = ["src/recipe_real.py", "src/recipe_core.py", "src/loader.py"]


def sha(rel):
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()


def main():
    struct = json.loads((RESULTS / "recipe_structure.json").read_text(encoding="utf-8"))
    pages = load()
    # Shape only: built from the structure file's lengths (no real word is used), plus real corpus sizes.
    fake = []
    for name, d in struct["pages"].items():
        lines = [(l["kind"], [("x",) * n for n in l["lengths"]], l["starts_par"], l["ends_par"])
                 for l in d["line order"]]
        fake.append(rc.page_from_lines(name, lines, rule="R2"))
    running = Counter()
    running[("x",)] = struct["Currier A paragraph text outside the recipe section"]["words"]
    herbal = [("x",)] * sum(len(v["lengths"]) for v in struct["herbal first lines (lengths only)"].values())
    shape = rc.describe(rc.Book(fake, running, herbal))
    planted = json.loads((RESULTS / "recipe_planted.json").read_text(encoding="utf-8"))
    out = {
        "written": "2026-12-26",
        "status": "plan only; the real run has NOT been done; results/recipe_go.txt was NOT created",
        "open recipe pages": struct["open recipe pages"],
        "held-back recipe pages (never loaded)": struct["held-back recipe pages (names from data/holdout.json only, never loaded)"],
        "shape": shape,
        "tests": rc.TESTS, "claim of each test": rc.CLAIM_OF, "test count": len(rc.TESTS),
        "correction": "Holm across all 7 tests, family-wise 0.05, one-sided shuffle p = (1 + null >= observed) / (1 + shuffles)",
        "shuffles (real run)": 10000, "seed (real run)": 20261228,
        "match rule": rc.MATCH, "pairing rule": "R2 (see recipe_core.py docstring)",
        "power gate": rc.POWER_GATE,
        "power at strong (planted)": planted["power at the strong effect (claim's own plant)"],
        "false alarm (planted, nothing planted)": planted["false alarm (any claim called a lead, nothing planted)"],
        "reading rules": {
            "A": "lead if A_row passes Holm; if only A_page passes: cannot tell (same-page reuse can do that alone)",
            "B, C, D": "lead if any of the claim's tests passes Holm",
            "all": "a claim whose planted power at the strong effect is under 0.6 is 'cannot tell' whatever it shows; "
                   "otherwise no pass = 'nothing'",
        },
        "command": "python -I src/recipe_real.py",
        "sha256": {rel: sha(rel) for rel in FILES},
    }
    (RESULTS / "recipe_plan.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))
    assert [p.name for p in pages if p.section == "pharmaceutical"] == struct["open recipe pages"]


if __name__ == "__main__":
    main()
