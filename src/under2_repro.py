"""UNDER2 step 1: reproduce the headline numbers of UNDER.md and GEOMETRY.md with fresh code, then take each test
apart to see why they disagree. All open pages, as the old tests used. Nothing here reads a held-back leaf:
the typed text comes from loader.load() only, and the glyph-map rows are kept only for (page, line) pairs that
load() returned (and a held-back leaf in the map stops the run, as in under_run.py).

Fresh code, not imports of under_run.py / geometry_run.py, so a slip in either old script would show as a mismatch.

  A. UNDER.md: pairs (word of 3+ signs, source one sign away or identical, 1-3 or 6-10 lines above, same page,
     paragraph lines); share of pairs whose box middles are within 150 pixels sideways; null = box middles dealt at
     random among the words of each line.
  B. GEOMETRY.md: per word (2+ signs), "has an aligned twin d lines up" (same or one sign away, start column within 2
     signs, column = signs counted from the left); one line up against the "position+length shuffle".
     The old code's shuffle moves a word to another slot with the same length in the same THIRD OF THE PAGE (top,
     middle, bottom rows), not the same third of the line, as GEOMETRY.md says. It therefore moves words between lines.
  C. Diagnosis (added nulls, same count as B): (c1) shuffle words of the same length only WITHIN their own line,
     columns kept; (c2) the old page-third shuffle again. If (c1) gives ~1.0 while (c2) gives ~1.28, GEOMETRY's excess
     is "the line above shares words", not "sits straight above".
  D. The fade with distance, per eligible word (the old curve was a raw count, and fewer words have 8 lines above them
     than 1, so a raw count falls with distance even with no copying).

    cd C:/projects/voynich && python -I src/under2_repro.py
"""
import csv
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, glyphs, held_back_leaves, leaf_of, load

MAP = Path("C:/projects/voynich-gaps/open")
SEED = 20261227
OUT = ROOT / "results" / "under2_repro.json"


def one_sign(a, b):
    """True if a and b differ by exactly one sign (changed, added or dropped)."""
    la, lb = len(a), len(b)
    if la == lb:
        return sum(x != y for x, y in zip(a, b)) == 1
    if abs(la - lb) != 1:
        return False
    if la < lb:
        a, b = b, a
    for i in range(len(b) + 1):
        if a[:i] + a[i + 1:] == b:
            return True
    return False


# ---------------- A. UNDER ----------------
def map_pages(pages):
    info = {(p.name, str(l.number)): (p.language, l.kind[:1]) for p in pages for l in p.lines}
    held = held_back_leaves()
    out = defaultdict(lambda: defaultdict(list))
    with (MAP / "words.tsv").open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if leaf_of(r["page"]) in held:
                raise PermissionError("held-back leaf in map")
            ln = r["locus"].split(".", 1)[1]
            got = info.get((r["page"], ln))
            if got and got[1] == "P" and r["box_x0"] and r["box_x1"]:
                out[(r["page"], got[0])][ln].append((int(r["word"]), tuple(r["reading"].split()),
                                                     (int(r["box_x0"]) + int(r["box_x1"])) / 2))
    res = {}
    for key, ls in out.items():
        order = sorted(ls, key=lambda k: (not k.isdigit(), int(k) if k.isdigit() else 0, k))
        res[key] = [[(w, x) for _n, w, x in sorted(ls[k])] for k in order]
    return res


def under_repro(pages, draws=200):
    mp = map_pages(pages)
    rng = np.random.default_rng(SEED)
    out = {}
    for L in ("B", "A"):
        for kind in ("one sign away", "exact repeat"):
            for band, lo, hi in (("1 to 3", 1, 3), ("6 to 10", 6, 10)):
                n = close = 0
                null = np.zeros(draws)
                for (pg, lang), lines in mp.items():
                    if lang != L:
                        continue
                    pr = []
                    for i, line in enumerate(lines):
                        for j in range(max(0, i - hi), i - lo + 1):
                            for a, (wa, _) in enumerate(line):
                                if len(wa) < 3:
                                    continue
                                for b, (wb, _) in enumerate(lines[j]):
                                    if (wa == wb) if kind == "exact repeat" else one_sign(wa, wb):
                                        pr.append((i, a, j, b))
                    if not pr:
                        continue
                    xs = [np.array([x for _, x in l]) for l in lines]
                    I, A_, J, B_ = map(np.array, zip(*pr))
                    obs = np.array([abs(xs[i][a] - xs[j][b]) for i, a, j, b in pr])
                    close += int((obs < 150).sum())
                    n += len(pr)
                    for t in range(draws):
                        sh = [rng.permutation(x) for x in xs]
                        d = np.array([abs(sh[i][a] - sh[j][b]) for i, a, j, b in pr])
                        null[t] += (d < 150).sum()
                o = close / max(n, 1)
                nm = null / max(n, 1)
                out[f"{L}, {kind}, source {band} lines above"] = {
                    "pairs": n, "share close": round(o, 4), "null share": round(float(nm.mean()), 4),
                    "z": round(float((o - nm.mean()) / nm.std()), 1) if nm.std() else None}
    return out


# ---------------- B/C. GEOMETRY ----------------
def geo_lines(page):
    out = []
    for line in page.lines:
        if not line.kind or line.kind[0] != "P":
            continue
        row, col = [], 0
        for w in line.words:
            g = tuple(glyphs(w))
            if g:
                row.append((g, col))
                col += len(g)
        if row:
            out.append(row)
    return out


def twins(lines, dmax=8, col=2):
    """per gap d: (words with an aligned twin d lines up, words that have a line d up)."""
    hit = np.zeros(dmax + 1)
    elig = np.zeros(dmax + 1)
    for r, row in enumerate(lines):
        for w, c in row:
            if len(w) < 2:
                continue
            for d in range(1, dmax + 1):
                if r - d < 0:
                    break
                elig[d] += 1
                for o, oc in lines[r - d]:
                    if len(o) >= 2 and abs(oc - c) <= col and (o == w or one_sign(o, w)):
                        hit[d] += 1
                        break
    return hit, elig


def shuffle_page_third(lines, rng):
    """The old GEOMETRY null as coded: same (third of the PAGE's rows, word length), columns of slots kept."""
    n = len(lines)
    third = lambda r: 0 if r < n / 3 else (2 if r >= 2 * n / 3 else 1)
    buckets, slots = defaultdict(list), []
    for r, row in enumerate(lines):
        for k, (w, c) in enumerate(row):
            buckets[(third(r), len(w))].append(w)
            slots.append((r, k, c, (third(r), len(w))))
    for b in buckets.values():
        rng.shuffle(b)
    idx = defaultdict(int)
    new = [[None] * len(row) for row in lines]
    for r, k, c, key in slots:
        new[r][k] = (buckets[key][idx[key]], c)
        idx[key] += 1
    return new


def shuffle_within_line(lines, rng):
    """Words of the same length swap places only inside their own line; columns kept."""
    new = []
    for row in lines:
        bylen = defaultdict(list)
        for w, c in row:
            bylen[len(w)].append(w)
        for b in bylen.values():
            rng.shuffle(b)
        idx = defaultdict(int)
        nr = []
        for w, c in row:
            nr.append((bylen[len(w)][idx[len(w)]], c))
            idx[len(w)] += 1
        new.append(nr)
    return new


def geometry_repro(pages, draws=100):
    rng = random.Random(SEED)
    out = {}
    for name, L in (("Currier B", "B"), ("Currier A", "A")):
        pls = [pl for p in pages if p.language == L and len(pl := geo_lines(p)) >= 2]
        hit = np.zeros(9)
        elig = np.zeros(9)
        for pl in pls:
            h, e = twins(pl)
            hit += h
            elig += e
        g = {"pages": len(pls), "aligned one line up": int(hit[1]),
             "raw count by gap": [int(x) for x in hit[1:]],
             "share of eligible words by gap": [round(float(h / e), 4) for h, e in zip(hit[1:], elig[1:])],
             "raw near/far (old measure)": round(float(hit[1] / hit[5:9].mean()), 2),
             "per-word near/far": round(float((hit[1] / elig[1]) / (hit[5:9].sum() / elig[5:9].sum())), 2)}
        for nname, fn in (("old page-third shuffle", shuffle_page_third), ("within-line shuffle", shuffle_within_line)):
            vals = []
            for _ in range(draws):
                s = 0
                for pl in pls:
                    s += twins(fn(pl, rng), dmax=1)[0][1]
                vals.append(s)
            vals = np.array(vals)
            g[nname] = {"null mean": round(float(vals.mean()), 1), "ratio": round(float(hit[1] / vals.mean()), 3),
                        "z": round(float((hit[1] - vals.mean()) / vals.std()), 2)}
        out[name] = g
    return out


def main():
    pages = load()
    res = {"note": "UNDER2 step 1, all open pages (as the old tests). Fresh reimplementation.",
           "seed": SEED, "UNDER": under_repro(pages), "GEOMETRY": geometry_repro(pages)}
    OUT.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
