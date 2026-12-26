"""Currier A version of width_run.py's "margin" part: does a spelling form drift with place in the line?

Typed text only (no glyph map). For each of the four switches (pagetail_run.SWITCHES), lines of five or more
words, place in the line = word index / (words - 1). Two versions: all words, and the first and last word of the
line left out. The link is a correlation with each page's own mean taken out of both place and form; p is from
2,000 shuffles of place inside each page (same code as width_run.py). Run for A and, as a check that the copy
matches the original, for B.

    python -I src/a_margin_run.py
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, load, glyphs
from pagetail_run import SWITCHES
from width_run import demean, perm_p

SEED = 20261226


def main():
    rng = np.random.default_rng(SEED)
    pages = load()
    out = {}
    for lang in ("A", "B"):
        typed = defaultdict(dict)
        for p in pages:
            if p.language == lang:
                for l in p.lines:
                    if l.kind[:1] == "P":
                        typed[p.name][str(l.number)] = list(l.words)
        res = {}
        for name, fn in SWITCHES.items():
            for label, lo_cut in (("all words", 0), ("first and last word of the line left out", 1)):
                x, y, grp = [], [], []
                for page, ls in typed.items():
                    for ws in ls.values():
                        n = len(ws)
                        if n < 5:
                            continue
                        for i, w in enumerate(ws):
                            if i < lo_cut or i > n - 1 - lo_cut:
                                continue
                            r = fn(tuple(glyphs(w)))
                            if r:
                                x.append(i / (n - 1)); y.append(r[1]); grp.append(page)
                r, p = perm_p(demean(x, grp), demean(y, grp), rng, grp)
                xa, ya = np.array(x), np.array(y)
                res[f"{name}, {label}"] = {
                    "words": len(x), "pages": len(set(grp)),
                    "second-form share, left third": round(float(ya[xa < 1 / 3].mean()), 3),
                    "middle third": round(float(ya[(xa >= 1 / 3) & (xa <= 2 / 3)].mean()), 3),
                    "right third": round(float(ya[xa > 2 / 3].mean()), 3),
                    "r, place in line against second form, inside pages": None if r is None else round(r, 3),
                    "p": None if p is None else round(p, 4)}
        out[lang] = res
    (ROOT / "results" / "a_margin.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for lang, res in out.items():
        for k, v in res.items():
            print(lang, k, json.dumps(v))


if __name__ == "__main__":
    main()
