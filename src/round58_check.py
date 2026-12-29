"""Round 58: do fresh made-up books of three phrase-reusing writers fall where the manuscript's figures are? Reads no manuscript.

    python -X utf8 -I src/round58_check.py K OF       # makes the books
    python -X utf8 -I src/round58_check.py            # -> results/round58/check.json

The bands were fixed before these books were made. They come from figures already published:
    bursts      0.095 to 0.12     Round 50: 0.110 and 0.105
    all         0.045 to 0.11     Round 53's own band; 0.066 and 0.062
    without     0.02 to 0.045     Round 53: 0.029 and 0.034
    runs of 3   0.005 or less     RECIPES.md: 0.001 to 0.003, the ranges reach 0.005
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round58_clumps as c  # noqa: E402

KINDS = (("plain", 0), ("pairs again", .3), ("short phrases", .2), ("phrases", .15))
BANDS = {"bursts": (.095, .12), "all": (.045, .11), "without": (.02, .045), "runs of 3": (-1, .005)}
BOOKS = 24


def fits(r, k):
    return r[k] is not None and BANDS[k][0] <= r[k] <= BANDS[k][1]


if __name__ == "__main__":
    if len(sys.argv) > 1:
        k, of = map(int, sys.argv[1:])
        with (c.OUT / f"check_{k}.jsonl").open("w", encoding="utf-8", newline="") as f:
            for kind, m, seed in [(a, m, 5000 + i) for i in range(BOOKS) for a, m in KINDS][k::of]:
                f.write(json.dumps({"kind": kind, "much": m, "seed": seed, **c.figures(c.book(kind, m, seed))}) + chr(10))
                f.flush()
    else:
        rows = [json.loads(x) for p in sorted(c.OUT.glob("check_*.jsonl")) for x in p.open(encoding="utf-8")]
        out = {"bands": BANDS, "table": {}, "books": rows}
        for kind, m in KINDS:
            g = [r for r in rows if r["kind"] == kind]
            out["table"][kind] = {"share": m, "books": len(g), "in each band": {k: sum(fits(r, k) for r in g) for k in BANDS}, "in all four": sum(all(fits(r, k) for k in BANDS) for r in g),
                                  "lowest, middle, highest": {k: [round(float(x), 4) for x in np.percentile([r[k] for r in g if r[k] is not None], [0, 50, 100])] for k in (*BANDS, "clumps", "level", "runs of 2")}}
        (c.OUT / "check.json").write_text(json.dumps(out, indent=1) + chr(10), encoding="utf-8", newline="")
        print(json.dumps(out["table"], indent=1))
