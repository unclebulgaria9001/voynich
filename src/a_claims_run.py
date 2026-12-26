"""Currier A against Currier B on the counted claims of the second blind reading (read2_count.py).

read2_count.py counted the readers' claims on 15 Currier B sheets against the line maker. Here the claims that need
only the real text are counted on the real Currier A text and the real Currier B text. Because several of them
depend on how much text there is (distinct words per 1,000 most of all), A is also compared with Currier B cut down
to A's size: random B pages are taken in random order until A's word count is reached (the last page cut at a line),
200 times. The same is done inside the herbal section only, where both languages have pages, at 80% of the size of the
smaller of the two (herbal A and herbal B each drawn 200 times).

Verdict for each claim: "same" if A falls inside the middle 95% of the B draws at A's size, otherwise "A higher" /
"A lower". Signs are counted as signs (ch, sh and the like are one sign), as in read2_count.py.

    python -I src/a_claims_run.py
"""
import json
import random
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from line_make import page_rows
from line_make3 import one_away
from loader import ROOT, load

SEED = 20261228
DRAWS = 200
GAL = {"t", "k", "p", "f"}
FRONT = {"y", "d", "s"}
LOCAL = 80          # words at the start of a page for the local reuse measure


def measures(text, shape):
    """text: pages -> lines -> sign-tuples; shape: pages -> lines -> (starts_paragraph, n). Copied from read2_count.py,
    with pages in place of sheets, the line-maker parts and the sheet-swing parts left out, and three additions."""
    words = [w for pg in text for line in pg for w in line]
    n = len(words)
    freq = Counter(words)
    top10 = {w for w, _c in freq.most_common(10)}
    m = {}
    m["q not at the start of its word (per 1000 words)"] = 1000 * sum("q" in w[1:] for w in words) / n
    qs = sum(w.count("q") for w in words)
    m["share of q signs that start their word"] = sum(w[0] == "q" for w in words) / max(1, qs)
    m["q not followed by o (per 1000 words)"] = 1000 * sum(any(a == "q" and b != "o" for a, b in zip(w, w[1:] + ("",))) for w in words) / n
    later = [w for pg, sh in zip(text, shape) for line, (st, _k) in zip(pg, sh) if not st for w in line]
    m["p or f words outside a paragraph's first line (per 1000)"] = 1000 * sum(any(s in ("p", "f") for s in w) for w in later) / len(later)
    first = [w for pg, sh in zip(text, shape) for line, (st, _k) in zip(pg, sh) if st for w in line]
    m["p or f words on a paragraph's first line (per 1000)"] = 1000 * sum(any(s in ("p", "f") for s in w) for w in first) / max(1, len(first))
    m["two tall signs side by side in a word (per 1000)"] = 1000 * sum(any(a in GAL and b in GAL for a, b in zip(w, w[1:])) for w in words) / n
    firsts = [line[0] for pg in text for line in pg if len(line) > 1]
    m["line-first word starts with two of y, d, s (per 1000 line starts)"] = 1000 * sum(len(w) > 2 and w[0] in FRONT and w[1] in FRONT for w in firsts) / len(firsts)
    pairs = [(a, b) for pg in text for line in pg for a, b in zip(line, line[1:])]
    same = [a for a, b in pairs if a == b]
    m["same word twice in a row (per 1000 pairs)"] = 1000 * len(same) / len(pairs)
    m["  of those, one of the ten commonest words (share)"] = sum(a in top10 for a in same) / max(1, len(same))
    m["  of those, a rare word, 3 uses or fewer (share)"] = sum(freq[a] <= 3 for a in same) / max(1, len(same))
    runs = sum(a == b == c for pg in text for line in pg for a, b, c in zip(line, line[1:], line[2:]))
    m["same word three times in a row (per 1000 words)"] = 1000 * runs / n
    m["neighbours one sign apart (per 1000 pairs)"] = 1000 * sum(one_away(a, b) for a, b in pairs) / len(pairs)
    le = ls = lp = share = 0
    for pg in text:
        for up, lo in zip(pg, pg[1:]):
            lp += 1
            le += up[-1] == lo[-1]
            ls += up[0] == lo[0]
            share += len(set(up) & set(lo)) / len(set(lo))
    m["two lines in a row end with the same word (per 1000 line pairs)"] = 1000 * le / lp
    m["two lines in a row start with the same word (per 1000 line pairs)"] = 1000 * ls / lp
    m["share of a line's words also in the line above"] = share / lp
    m["a word comes back later in its line, not next to itself (per 1000 words)"] = 1000 * sum(
        sum(w in line[:max(0, i - 1)] for i, w in enumerate(line)) for pg in text for line in pg) / n
    m["different words per 1000 words"] = 1000 * len(freq) / n
    m["share of words used once"] = sum(c == 1 for c in freq.values()) / n
    loc = []
    for pg in text:
        ws = [w for line in pg for w in line][:LOCAL]
        if len(ws) == LOCAL:
            loc.append(len(set(ws)))
    m[f"different words in the first {LOCAL} words of a page (pages that long)"] = float(np.mean(loc)) if loc else None
    mf = [(i == len(line) - 1) for pg in text for line in pg for i, w in enumerate(line) if w[-1] == "m"]
    m["words ending in m that are not last in the line (share)"] = 1 - sum(mf) / max(1, len(mf))
    m["words ending in m (per 1000)"] = 1000 * len(mf) / n
    last_share = sum(len(line) > 0 for pg in text for line in pg) / n
    m["m words last in the line, times the share of all words that are last"] = (sum(mf) / max(1, len(mf))) / last_share
    m["words with three e in a row (per 1000)"] = 1000 * sum(any(w[i:i + 3] == ("e", "e", "e") for i in range(len(w))) for w in words) / n
    m["words of 1 to 3 signs (share)"] = sum(len(w) <= 3 for w in words) / n
    return m


def rows_of(pages):
    rows = page_rows(pages)
    return [[ws for _s, ws in r] for r in rows], [[(s, len(ws)) for s, ws in r] for r in rows]


def cut(text, shape, target, rng):
    """Random pages in random order until target words; the last page cut at a line."""
    order = list(range(len(text)))
    rng.shuffle(order)
    t2, s2, got = [], [], 0
    for i in order:
        if got >= target:
            break
        pg, sh = [], []
        for line, s in zip(text[i], shape[i]):
            if got >= target:
                break
            pg.append(line)
            sh.append(s)
            got += len(line)
        if pg:
            t2.append(pg)
            s2.append(sh)
    return t2, s2


def size(text):
    return sum(len(line) for pg in text for line in pg)


def summary(draws):
    out = {}
    for k in draws[0]:
        xs = sorted(d[k] for d in draws if d[k] is not None)
        out[k] = [round(xs[int(0.025 * len(xs))], 3), round(float(np.mean(xs)), 3), round(xs[int(0.975 * len(xs)) - 1], 3)]
    return out


def verdict(a, rng3):
    lo, _m, hi = rng3
    return "same" if lo <= a <= hi else ("A higher" if a > hi else "A lower")


def main():
    rng = random.Random(SEED)
    pages = load()
    A = [p for p in pages if p.language == "A"]
    B = [p for p in pages if p.language == "B"]
    tA, sA = rows_of(A)
    tB, sB = rows_of(B)
    nA = size(tA)
    realA, realB = measures(tA, sA), measures(tB, sB)
    drawsB = [measures(*cut(tB, sB, nA, rng)) for _ in range(DRAWS)]
    rangeB = summary(drawsB)

    tAh, sAh = rows_of([p for p in A if p.section == "herbal"])
    tBh, sBh = rows_of([p for p in B if p.section == "herbal"])
    nh = int(0.8 * min(size(tAh), size(tBh)))       # below both, so both vary from draw to draw
    rangeAh = summary([measures(*cut(tAh, sAh, nh, rng)) for _ in range(DRAWS)])
    rangeBh = summary([measures(*cut(tBh, sBh, nh, rng)) for _ in range(DRAWS)])

    out = {"sizes": {"A words": nA, "A pages": len(tA), "B words": size(tB), "B pages": len(tB),
                     "herbal: A words": size(tAh), "herbal: A pages": len(tAh), "herbal: B words": size(tBh),
                     "herbal: B pages": len(tBh), "herbal: size both were cut to": nh}, "claims": {}}
    for k in realA:
        a = realA[k]
        ov = "no overlap" if rangeAh[k][2] < rangeBh[k][0] or rangeBh[k][2] < rangeAh[k][0] else "overlap"
        out["claims"][k] = {"A": round(a, 3), "B (all)": round(realB[k], 3),
                            "B cut to A's size: low, mean, high": rangeB[k], "verdict": verdict(a, rangeB[k]),
                            "herbal only, both cut to the same size: A low, mean, high": rangeAh[k],
                            "herbal only: B low, mean, high": rangeBh[k], "herbal ranges": ov}
    (ROOT / "results" / "a_claims.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out["sizes"]))
    for k, r in out["claims"].items():
        bA = r["B cut to A's size: low, mean, high"]
        print(f"{k:75} A {r['A']:>8}  B {r['B (all)']:>8}  B@A {bA}  {r['verdict']:9}"
              f" | herbal A {r['herbal only, both cut to the same size: A low, mean, high']} B {r['herbal only: B low, mean, high']} {r['herbal ranges']}")


if __name__ == "__main__":
    main()
