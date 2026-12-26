"""ALTLINES plant: a known every-second-line word in shuffled explore bathing layout. Do the tests catch it, and stay
quiet with none?   python -I src/altlines_plant.py  -> results/altlines_plant.json
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from altlines_common import SEED, WORD, from_pages, lag_stats, pages_of, present, run_stats, save  # noqa: E402

REPS, S = 200, 2000


def main():
    t = from_pages(pages_of("balneological", "explore"))
    rate = float(present(t, WORD).mean())
    rng = np.random.default_rng(SEED + 1)
    stats = lag_stats(t)
    out = {"lines": len(t), "background rate (qokedy explore line rate)": rate, "repeats": REPS, "shuffles": S,
           "cases": []}
    cases = [("alternate", 0.0), ("alternate", 0.1), ("alternate", 0.2), ("alternate", 0.35), ("cluster", 0.35)]
    for kind, s in cases:
        hits = {k: {"p<0.01": 0, "p<0.0033": 0} for k in stats}
        m1_up = 0
        for _ in range(REPS):
            x = (rng.random(len(t)) < rate).astype(float)
            extra = np.zeros(len(t), bool)
            for pid in np.unique(t.para):
                idx = np.nonzero(t.para == pid)[0]
                if kind == "alternate":
                    ph = rng.integers(2)
                    sel = idx[(np.arange(len(idx)) % 2) == ph]
                    extra[sel] = rng.random(len(sel)) < s
                else:                                   # runs of 2 neighbouring lines
                    starts = idx[rng.random(len(idx)) < s / 2]
                    for a in starts:
                        extra[a] = True
                        if a + 1 <= idx[-1]:
                            extra[a + 1] = True
            x = np.maximum(x, extra.astype(float))
            r = run_stats(x, stats, t.page, S, rng, two_sided=("M1",))
            for k in stats:
                if r[k]["observed"] > r[k]["shuffle_mean"]:
                    hits[k]["p<0.01"] += r[k]["p"] < 0.01
                    hits[k]["p<0.0033"] += r[k]["p"] < 0.01 / 3
            m1_up += r["M1"]["observed"] > r["M1"]["shuffle_mean"] and r["M1"]["p"] < 0.05
        row = {"plant": kind, "strength": s,
               "share of repeats reaching": {k: {a: b / REPS for a, b in v.items()} for k, v in hits.items()},
               "share with M1 above chance (two-sided p<0.05)": m1_up / REPS}
        out["cases"].append(row)
        print(row, flush=True)
    print(save("altlines_plant.json", out))


if __name__ == "__main__":
    main()
