"""Gather the smoke-test results of any_first_look.py into results/any_smoke_summary.json.

    python -I src/any_smoke_check.py

Run after:
    python -I src/any_smoke_make.py
    python -I src/any_first_look.py data/any/smoke/latin_plain.txt
    python -I src/any_first_look.py data/any/smoke/latin_subst.txt
    python -I src/any_first_look.py data/any/smoke/latin_shuffled.txt
    python -I src/any_first_look.py data/any/smoke/latin_1753_plain.txt
    python -I src/any_first_look.py --voynich

For the substitution text it also checks the solver's key against the true key: the share of letters (counted
in the text) that the solver put back right.
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT  # noqa: E402

RESULTS = ROOT / "results"
SMOKE = ROOT / "data/any/smoke"
EXPECTED = {"latin_plain": "plain language", "latin_subst": "simple substitution",
            "latin_shuffled": "random", "latin_1753_plain": "plain language", "voynich_explore": "no early exit"}


def main():
    rows = []
    for name, want in EXPECTED.items():
        r = json.loads((RESULTS / f"any_{name}.json").read_text(encoding="utf-8"))
        row = {"text": name, "expected": want, "verdict": r["verdict"], "stop": r["stop"],
               "as expected": r["verdict"].startswith(want), "why": r.get("why"), "seconds": r["seconds"]}
        if name == "latin_subst":
            true = {v: k for k, v in json.loads((SMOKE / "latin_subst.key.json").read_text(encoding="utf-8")).items()}
            sub = next(x for x in r["checks"] if x["check"] == "3 simple substitution")
            key = sub["best key"]
            text = Counter("".join(Path(SMOKE / "latin_subst.txt").read_text(encoding="utf-8").split()))
            text = Counter({k: v for k, v in text.items() if k in true})
            right = sum(n for s, n in text.items() if key.get(s) == true[s])
            row["letters put back right"] = right / sum(text.values())
            row["signs put back right"] = f"{sum(key.get(s) == true[s] for s in true)} of {len(true)}"
            row["wrong signs"] = {s: {"solver": key.get(s), "true": true[s], "count": text[s]}
                                  for s in true if key.get(s) != true[s]}
        if "pointers" in r and "partly read" in r["pointers"]:
            row["pointer"] = r["pointers"]["partly read"]
        rows.append(row)
    out = {"tests": rows, "all as expected": all(r["as expected"] for r in rows)}
    (RESULTS / "any_smoke_summary.json").write_text(json.dumps(out, indent=1, ensure_ascii=False),
                                                    encoding="utf-8", newline="\n")
    for r in rows:
        print(f"{r['text']:18} want {r['expected']:20} got {r['verdict']}" +
              (f"  letters right {r['letters put back right']:.1%}" if "letters put back right" in r else ""))


if __name__ == "__main__":
    main()
