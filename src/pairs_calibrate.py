"""PAIRS test: set the fixed copier's settings so its word stock matches the manuscript's word counts.

    python -I src/pairs_calibrate.py

Uses only results/returns/wordcounts.json (plain counts, no word order) and the layout. No pair is counted. Tries a
grid of (fresh share, unchanged share, free-change share) on seed 999 (a seed the proof does not use) and keeps,
for each sample, the setting whose number of different words, one-off share and top-word share come nearest the
manuscript sample's. Writes results/pairs/copier_match.json with the target, the chosen setting and the figures
the copier then gives on two proof seeds.
Herbal pages have no count list of their own in that file; they use the Currier A list (nearly all plant pages are
Currier A) and are matched to the Currier A figures scaled to their size only through the copier itself.
"""
import itertools
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import pairs_texts as P  # noqa: E402
import returns_texts as RT  # noqa: E402
from loader import ROOT  # noqa: E402

GROUPS = {"all": "all", "Currier A": "A", "Currier B": "B", "herbal": "A"}


def group_meta(meta, g):
    if g == "all":
        return meta
    if g.startswith("Currier"):
        return [m for m in meta if m["language"] == g[-1]]
    return [m for m in meta if m["section"] == g]


def dist(s, t):
    return (abs(math.log(s["different words"] / t["different words"]))
            + 5 * abs(s["one-off share of different words"] - t["one-off share of different words"])
            + 0.5 * abs(math.log(s["top word share"] / t["top word share"])))


def main():
    meta, _ = RT.layout()
    out = {}
    for g, key in GROUPS.items():
        gm = group_meta(meta, g)
        if g == "herbal":
            target = None
        else:
            target = P.word_stats([w for w, n in P.counts_for(key).items() for _ in range(n)])
        if target is None:
            out[g] = {"setting": out["Currier A"]["setting"], "target": "Currier A list (no herbal list kept)"}
        else:
            best = None
            for new, exact, mut in itertools.product((0.01, 0.03, 0.06, 0.1), (0.35, 0.5, 0.65, 0.8),
                                                     (0.0, 0.05, 0.15, 0.3)):
                s = P.word_stats([w for p in P.copier(gm, 999, key=key, new=new, exact=exact, mut=mut) for w in p])
                d = dist(s, target)
                if best is None or d < best[0]:
                    best = (d, {"new": new, "exact": exact, "mut": mut}, s)
            out[g] = {"target": target, "setting": best[1], "distance": round(best[0], 3), "tuning seed 999": best[2]}
        out[g]["proof seeds 1 and 2"] = [P.word_stats([w for p in P.copier(gm, s, key=key, **out[g]["setting"])
                                                       for w in p]) for s in (1, 2)]
        out[g]["old project maker (controls.self_copy), seed 1"] = P.word_stats(
            [w for p in RT.selfcopy(gm, 1) for w in p])
        out[g]["Timm-Schinner-like maker, seed 1"] = P.word_stats([w for p in P.ts_like(gm, 1, key=key) for w in p])
        print(g, json.dumps(out[g]), flush=True)
    pub = RT.timm([10800])
    out["published copy sample (first 10,800 words)"] = P.word_stats([w for p in pub for w in p])
    (ROOT / "results" / "pairs").mkdir(parents=True, exist_ok=True)
    (ROOT / "results" / "pairs" / "copier_match.json").write_text(json.dumps(out, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
