"""Round 58, a later check: writers who reuse words from nearby, measured on six figures at once. Made-up books only (src/round46_make4.py).

    python -X utf8 -I src/round58_near.py K OF       # 20 fresh books of each writer
    python -X utf8 -I src/round58_near.py            # -> results/round58/near.json

The bands: "bursts" and "runs of 3" from src/round58_check.py, far pairs from src/round58_far.py, and Round 52's last score with Round 46's allowed gap.
They were fixed before these books were made. The writers were chosen on other books (start numbers 41001 to 41006).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round46_habits4 as h4  # noqa: E402
import round46_make4 as make  # noqa: E402
import round58_clumps as c  # noqa: E402

WRITERS = {"almost never reuses": {"phrase": .014, "phrase longest": 2},
           "2 words, from anywhere": {"phrase": .1, "phrase longest": 2, "phrase from": 10 ** 6},
           "2 words, from the last 800": {"phrase": .09, "phrase longest": 2, "phrase from": 800},
           "2 words, from the last 1,500": {"phrase": .09, "phrase longest": 2, "phrase from": 1500},
           "2 or 3 words, from the last 1,500": {"phrase": .05, "phrase longest": 3, "phrase from": 1500}}
BANDS = {h4.BURSTS: (.095, .12), "runs of 3 come back": (-1, .005), "far word pairs, score": (4.8, 10.8), "far word pairs, harder score": (1.8, 5.8), "halves alike, no look-alikes": (.043, .093)}

if __name__ == "__main__":
    if len(sys.argv) > 1:
        k, of = map(int, sys.argv[1:])
        with (c.OUT / f"near_{k}.jsonl").open("w", encoding="utf-8", newline="") as f:
            for name, seed in [(w, 42001 + i) for i in range(20) for w in WRITERS][k::of]:
                got = h4.habits(make.write(seed, WRITERS[name]))
                f.write(json.dumps({"writer": name, "seed": seed, **{b: got[b] for b in BANDS}}) + chr(10))
                f.flush()
    else:
        rows = [json.loads(x) for p in sorted(c.OUT.glob("near_*.jsonl")) for x in p.open(encoding="utf-8")]
        ok = lambda r, b: r[b] is not None and BANDS[b][0] <= r[b] <= BANDS[b][1]  # noqa: E731
        out = {"bands": BANDS, "table": {}, "books": rows}
        for w in WRITERS:
            g = [r for r in rows if r["writer"] == w]
            out["table"][w] = {"books": len(g), "in all": sum(all(ok(r, b) for b in BANDS) for r in g), "in each": {b: sum(ok(r, b) for r in g) for b in BANDS},
                               "middle": {b: round(float(np.median([r[b] for r in g if r[b] is not None])), 4) for b in BANDS}}
        (c.OUT / "near.json").write_text(json.dumps(out, indent=1) + chr(10), encoding="utf-8", newline="")
        print(json.dumps(out["table"], indent=1))
