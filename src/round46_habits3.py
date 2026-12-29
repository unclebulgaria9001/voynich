"""Round 46, third method: the published habits it is tuned to. Made-up books only; opens no text itself.

    python -X utf8 -I src/round46_habits3.py fresh 35001 35020 work/par/r46/third/habits_fresh.jsonl

The 76 habits of src/round46_habits2.py with eight more, counted once on the manuscript by src/round46_look.py (results/round46/fronts.json).
Target: the middle of the two typed copies. The allowed gaps were written before the third method was tuned.
"different words" now aims at that same count (7,097 and 6,982): the older figure 7,915 was made on another cut of the text (32,284 words).
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round46_habits as hb  # noqa: E402
import round46_habits2 as h2  # noqa: E402
import round46_make3 as mk  # noqa: E402

FRONTS = "results/round46/fronts.json"
ALONE = {"qo": (37, 20), "o": (97, 50), "d": (37, 20), "y": (182, 70), "s": (258, 80), "ch": (6, 6), "sh": (13, 8)}
MORE = {f"{k} standing alone, times": (v, FRONTS, tol, "rule" if k in mk.LONE else "free") for k, (v, tol) in ALONE.items()}
MORE["words that start with qo, times"] = (5127, FRONTS, 800, "free")
TARGETS = {**h2.TARGETS, "different words": (7040, FRONTS, 800, "free"), **MORE}


def habits(book, full=True, light=True):
    out = h2.habits(book, full=full, light=light)
    c = Counter(w for _p, _l, ws in mk.rows(book) for w in ws)
    for k in ALONE:
        out[f"{k} standing alone, times"] = c[k]
    out["words that start with qo, times"] = sum(n for w, n in c.items() if w.startswith("qo"))
    return out


def miss(got):
    keep, h2.TARGETS = h2.TARGETS, TARGETS
    try:
        return h2.miss(got)
    finally:
        h2.TARGETS = keep


def show(got):
    keep, hb.TARGETS = hb.TARGETS, TARGETS
    try:
        return hb.show(got)
    finally:
        hb.TARGETS = keep


if __name__ == "__main__":
    a, b, path = int(sys.argv[2]), int(sys.argv[3]), Path(sys.argv[4])
    done = {json.loads(r)["book"] for r in path.read_text(encoding="utf-8").splitlines()} if path.exists() else set()
    for s in range(a, b + 1):
        if s not in done:
            with path.open("a", encoding="utf-8", newline="\n") as f:
                f.write(json.dumps({"book": s, **habits(mk.write(s), light=False)}) + "\n")
assert np
