"""Could Currier A have shown the line-break result? Currier B cut to A's number of line breaks.

LINEBREAK.md: in Currier B the word-level link (what the whole previous word adds about the next word's first sign,
beyond its last sign) is found inside a line and lost at the line break. In Currier A (1,015 breaks) it could not be
told. Here random Currier B pages are taken until A's number of break-spanning pairs is reached, and the same
like-for-like comparison as linebreak_matched.py is run on each cut ("word" layer only):

  cross   : the across-break value above its own shuffle (200 shuffles here; 1,000 in the original)
  within  : the within-line pairs of the same pages, cut to the number of breaks, 40 times (30 shuffles each;
            200 x 100 in the original)
  found   : the across-break value sits at or below 5% or fewer of the within-line draws (B as a whole: 0.5%)

Also reported for each cut: the within-line value at that size, to compare with A's (+0.0155, range -0.013 to 0.043).

    python -I src/a_power_linebreak.py
"""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import linebreak_matched as lm
import linebreak_run as lb
from loader import ROOT, load

SEED = 20261230
CUTS = 30
S_CROSS = 200
SUBS = 40
S_SUB = 30
A_BREAKS = 1015


def main():
    pages = load()
    rng = random.Random(SEED)
    per = []
    for page, lines in lb.voynich_lines([p for p in pages if p.language == "B"], "B"):
        per.append((lb.within_rows(lines, page), lb.cross_rows(lines, page)))
    res = []
    for c in range(CUTS):
        order = per[:]
        rng.shuffle(order)
        within, cross = [], []
        for w, x in order:
            if len(cross) >= A_BREAKS:
                break
            within += w
            cross += x
        cross = cross[:A_BREAKS] if len(cross) > A_BREAKS else cross
        c_val, c_z = lm.above_null(cross, "word", S_CROSS, rng)
        subs = [lm.above_null(rng.sample(within, len(cross)), "word", S_SUB, rng)[0] for _ in range(SUBS)]
        below = sum(s <= c_val for s in subs) / SUBS
        res.append({"cross": c_val, "cross z": c_z, "within mean": sum(subs) / SUBS, "share of within draws at or below cross": below})
        print(c, json.dumps({k: round(v, 4) for k, v in res[-1].items()}), flush=True)

    def q(key, f):
        xs = sorted(r[key] for r in res)
        return round(xs[min(len(xs) - 1, int(f * len(xs)))], 4)
    out = {"settings": {"seed": SEED, "cuts": CUTS, "cross shuffles": S_CROSS, "within draws": SUBS,
                        "shuffles per within draw": S_SUB, "breaks per cut": A_BREAKS},
           "share of cuts where the line-break loss is found (5% rule)": round(sum(r["share of within draws at or below cross"] <= 0.05 for r in res) / CUTS, 3),
           "share of cuts where it is found at a looser 10% rule": round(sum(r["share of within draws at or below cross"] <= 0.10 for r in res) / CUTS, 3),
           "within-line value at A's size, 10% / middle / 90% of cuts": [q("within mean", f) for f in (0.1, 0.5, 0.9)],
           "across-break value, 10% / middle / 90% of cuts": [q("cross", f) for f in (0.1, 0.5, 0.9)],
           "A (linebreak_matched.json)": {"cross": 0.0072, "within mean": 0.0155, "share of within draws at or below cross": 0.305},
           "cuts": [{k: round(v, 4) for k, v in r.items()} for r in res]}
    (ROOT / "results" / "a_power_linebreak.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "cuts"}, indent=1))


if __name__ == "__main__":
    main()
