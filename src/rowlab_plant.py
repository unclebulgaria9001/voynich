"""Row-label test (ROWLAB-PLAN.md): the planted proof, on FAKE recipe pages only.

The fake pages copy the real open recipe pages' structure (results/recipe_structure.json): the order of label and
paragraph lines, the line kinds, how many words each label line has, and the length in signs of every label word.
No real recipe-page word is read: only the structure file is used for those pages.

Fake label words are real Voynich LABEL words from outside the recipe section (open pages only, every label kind,
659 words), drawn at random by length class, so the fakes have label spelling habits (many start with o, and so on).

Cells (scenario, strength):
  null       nothing planted
  begin      each row gets its own 2-sign beginning; each label in the row carries it with chance q (0.8 / 0.5 / 0.3)
  end        the same with a 2-sign ending
  shift      as begin, but the true rows are the tested rows with every row boundary moved by one label
             (the first label of each row, after the first, really belongs to the row before): a wrong row guess
  page       each PAGE gets its own 2-sign beginning or ending, carried by each label with chance q (0.8 / 0.5),
             whatever its row: a page effect with no row effect (the row tests must stay quiet)
  reuse      each page leans on its own 10 favourite label words (30% of its labels): page habit, no row effect
  copy       each label, after the first in its row, is with chance q (0.6 / 0.3 / 0.15) a copy of the label just
             before it with one sign changed: plain copying of a neighbour, no shared part planned
Planted labels also get copying errors at the rate the project's two typed copies disagree (ZODIAC-PLAN.md): 1.3% of
signs changed, 3.9% of words with a sign added or lost. Labels of 1 or 2 signs are never given a planted part.

    python -I src/rowlab_plant.py --cell null --reps 250 --start 0
    python -I src/rowlab_plant.py --cell begin --strength strong --reps 200
"""
import argparse
import json
import sys
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rowlab_core as rl
from loader import ROOT, glyphs, load

RESULTS = ROOT / "results"
STRUCT = RESULTS / "recipe_structure.json"
SHUF = 1000                    # shuffles per test in the proof (the real run uses 10,000)
SEED = 20261232
SUB, INDEL = 0.013, 0.039
STRENGTH = {"begin": {"strong": 0.8, "medium": 0.5, "weak": 0.3},
            "end": {"strong": 0.8, "medium": 0.5, "weak": 0.3},
            "shift": {"strong": 0.8, "medium": 0.5, "weak": 0.3},
            "page": {"strong": 0.8, "medium": 0.5, "weak": 0.3},
            "copy": {"strong": 0.6, "medium": 0.3, "weak": 0.15}}
REUSE_SHARE, REUSE_FAVS = 0.3, 10


def source_labels():
    """Open label words outside the recipe section (glyph tuples). load() returns open pages only."""
    return [tuple(glyphs(w)) for p in load() if p.section != "pharmaceutical"
            for l in p.lines if l.kind[:1] == "L" for w in l.words if w]


def structure_lines(struct):
    """page name -> list of (kind, label lengths) in line order (paragraph lines keep only their kind)."""
    return {name: [(l["kind"], l["lengths"] if l["kind"][:1] == "L" else []) for l in d["line order"]]
            for name, d in struct["pages"].items()}


def noisy(w, rng, signs):
    w = [s if rng.random() > SUB else signs[rng.integers(len(signs))] for s in w]
    if rng.random() < INDEL:
        if rng.random() < 0.5 and len(w) > 1:
            del w[rng.integers(len(w))]
        else:
            w.insert(int(rng.integers(len(w) + 1)), signs[rng.integers(len(signs))])
    return tuple(w)


class Drawer:
    def __init__(self, tokens, rng):
        self.rng = rng
        self.by = defaultdict(list)
        for w in tokens:
            self.by[rl.lclass(len(w))].append(w)

    def draw(self, n):
        c = rl.lclass(n)
        while c not in self.by:
            c = c - 1 if c > 2 else c + 1
        v = self.by[c]
        return v[self.rng.integers(len(v))]


def with_part(w, part, where, rng, signs):
    """w with its first (where='begin') or last two signs replaced by part, then copying noise."""
    if len(w) < 3:
        return w
    w = part + w[2:] if where == "begin" else w[:-2] + part
    return noisy(w, rng, signs)


def make_case(slines, src, rng, scenario, q):
    dr = Drawer(src, rng)
    signs = sorted({s for w in src for s in w})
    long_words = [w for w in src if len(w) >= 4]

    def part(where):
        w = long_words[rng.integers(len(long_words))]
        return w[:2] if where == "begin" else w[-2:]

    pages = {}
    for name, lines in slines.items():
        favs = [dr.draw(int(n)) for n in rng.choice([4, 5, 5, 6, 6, 7], size=REUSE_FAVS)] if scenario == "reuse" \
            else None
        filled = []
        for kind, lengths in lines:
            ws = []
            for n in lengths:
                w = dr.draw(n)
                if favs is not None and rng.random() < REUSE_SHARE:
                    f = [x for x in favs if rl.lclass(len(x)) == rl.lclass(n)]
                    w = f[rng.integers(len(f))] if f else w
                ws.append(w)
            filled.append((kind, ws))
        rows = rl.rows_from_lines(filled)
        if rows:
            pages[name] = rows

    if scenario in ("begin", "end", "shift"):
        where = "end" if scenario == "end" else "begin"
        for name, rows in pages.items():
            flat = [(ri, k) for ri, r in enumerate(rows) for k in range(len(r))]
            true_row = []
            for ri, k in flat:
                true_row.append(ri - 1 if scenario == "shift" and k == 0 and ri > 0 else ri)
            parts = {tr: part(where) for tr in set(true_row)}
            for (ri, k), tr in zip(flat, true_row):
                if rng.random() < q:
                    rows[ri][k] = with_part(rows[ri][k], parts[tr], where, rng, signs)
    elif scenario == "page":
        for name, rows in pages.items():
            where = "begin" if rng.random() < 0.5 else "end"
            pt = part(where)
            for r in rows:
                for k in range(len(r)):
                    if rng.random() < q:
                        r[k] = with_part(r[k], pt, where, rng, signs)
    elif scenario == "copy":
        for name, rows in pages.items():
            for r in rows:
                for k in range(1, len(r)):
                    if rng.random() < q:
                        c = list(r[k - 1])
                        j = int(rng.integers(len(c)))
                        c[j] = signs[(signs.index(c[j]) + 1 + rng.integers(len(signs) - 1)) % len(signs)]
                        r[k] = noisy(tuple(c), rng, signs)
    elif scenario not in ("null", "reuse"):
        raise ValueError(scenario)
    return rl.LabelSet(pages)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cell", required=True, choices=["null", "begin", "end", "shift", "page", "reuse", "copy"])
    ap.add_argument("--strength", default="none", choices=["none", "strong", "medium", "weak"])
    ap.add_argument("--reps", type=int, default=200)
    ap.add_argument("--start", type=int, default=0)
    a = ap.parse_args()
    q = STRENGTH[a.cell][a.strength] if a.cell in STRENGTH else 0.0
    struct = json.loads(STRUCT.read_text(encoding="utf-8"))
    slines = structure_lines(struct)
    src = source_labels()
    t0 = time.time()
    tag = f"{a.cell}_{a.strength}"
    cases = []
    for r in range(a.start, a.start + a.reps):
        seed = SEED + 7919 * r + sum(map(ord, tag)) * 104729
        rng = np.random.default_rng(seed)
        ls = make_case(slines, src, rng, a.cell, q)
        res = rl.run_all(ls, SHUF, seed + 1)
        v = rl.verdicts(res)
        cases.append({"rep": r, "p": {k: x["p"] for k, x in res.items()},
                      "observed": {k: x["observed"] for k, x in res.items()},
                      "null_mean": {k: x["null_mean"] for k, x in res.items()},
                      "passes_holm": v["passes_holm"],
                      "lead": {f: v["verdicts"][f] == "lead" for f in rl.FAMILIES.values()}})
    out = {"cell": a.cell, "strength": a.strength, "rate": q, "shuffles": SHUF, "seed": SEED, "reps": a.reps,
           "start": a.start, "seconds": round(time.time() - t0, 1), "source label words": len(src),
           "shape": ls.shape(), "cases": cases}
    path = RESULTS / f"rowlab_planted_{tag}_{a.start}.json"
    path.write_text(json.dumps(out), encoding="utf-8")
    n = len(cases)
    print(tag, n, "cases", out["seconds"], "s")
    for f in rl.FAMILIES.values():
        print(f"  {f:9s} lead: {sum(x['lead'][f] for x in cases)}/{n}")
    for t in rl.TESTS:
        print(f"  {t:8s} p<=0.05: {sum(1 for x in cases if x['p'][t] <= 0.05)}/{n}"
              f"  Holm: {sum(x['passes_holm'][t] for x in cases)}/{n}")


if __name__ == "__main__":
    main()
