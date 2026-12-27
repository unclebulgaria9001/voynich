"""Recipe-label test: the planted proof and power, on FAKE recipe pages only.

The fake pages copy the real open recipe pages' structure (results/recipe_structure.json): the order of label and
paragraph lines, how many words each has, and the length in signs of every word. The words themselves are drawn from
the open Currier A paragraph text OUTSIDE the recipe section (Voynich-like words with real frequencies). For each fake
case those source pages are split at random: about a third fill the fake pages, the rest stand in for the running
text of claim B. Fake herbal first lines (claim D) copy the real first lines' lengths and are filled the same way.

No real recipe-page word is read: only the structure file is used for those pages.

Cells (scenario, strength):
  null            nothing planted
  reuse           each fake page leans on its own favourite words (labels too), no row tie, no names
  A strong/medium/weak       each label is copied into its own row's paragraph(s) with chance 0.6 / 0.3 / 0.15
  Awrong ...      the same, but the true pairing is the first-pass rule R1 while the test uses R2
  Aend ...        the same as A, but each copy has its last sign changed (a blind spot of exact matching)
  B ...           each label is a rare made-up name with chance 0.6 / 0.3 / 0.15
  C ...           each jar label is one of 4 related jar words (same first two signs) with chance 0.8 / 0.5 / 0.3
  D ...           each label is copied into a random herbal first line with chance 0.5 / 0.25 / 0.1
Copies get copying errors at the rate the two typed copies disagree (ZODIAC-PLAN.md): 1.3% of signs changed, 3.9% of
words with a sign added or lost.

    python -I src/recipe_plant.py --cell null --reps 300 --start 0
    python -I src/recipe_plant.py --cell A --strength strong --reps 200
"""
import argparse
import json
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import recipe_core as rc
from loader import ROOT, glyphs, load

RESULTS = ROOT / "results"
STRUCT = RESULTS / "recipe_structure.json"
SHUF = 1000                    # shuffles per test in the proof (the real run uses 10,000)
SEED = 20261229
POOL_SHARE = 0.35
SUB, INDEL = 0.013, 0.039
STRENGTH = {"A": {"strong": 0.6, "medium": 0.3, "weak": 0.15},
            "Awrong": {"strong": 0.6, "medium": 0.3, "weak": 0.15},
            "Aend": {"strong": 0.6, "medium": 0.3, "weak": 0.15},
            "B": {"strong": 0.6, "medium": 0.3, "weak": 0.15},
            "C": {"strong": 0.8, "medium": 0.5, "weak": 0.3},
            "D": {"strong": 0.5, "medium": 0.25, "weak": 0.1}}
REUSE_SHARE, REUSE_FAVS = 0.3, 60


def source_pages():
    """Open Currier A paragraph text outside the recipe section, page by page (glyph tuples)."""
    out = []
    for p in load():
        if p.language == "A" and p.section != "pharmaceutical":
            ws = [tuple(glyphs(w)) for l in p.lines if l.kind[:1] == "P" for w in l.words]
            ws = [w for w in ws if w]
            if ws:
                out.append(ws)
    return out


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
            self.by[rc.lclass(len(w))].append(w)
        self.types = {c: sorted(set(v)) for c, v in self.by.items()}

    def _cls(self, n):
        c = rc.lclass(n)
        while c not in self.by:
            c = c - 1 if c > 2 else c + 1
        return c

    def draw(self, n, favs=None):
        c = self._cls(n)
        if favs is not None and self.rng.random() < REUSE_SHARE:
            f = [w for w in favs if rc.lclass(len(w)) == c]
            if f:
                return f[self.rng.integers(len(f))]
        v = self.by[c]
        return v[self.rng.integers(len(v))]

    def rare_type(self, n):
        v = self.types[self._cls(n)]
        return v[self.rng.integers(len(v))]


def make_case(struct, src, rng, scenario, q):
    order = rng.permutation(len(src))
    k = int(round(POOL_SHARE * len(src)))
    pool = [w for i in order[:k] for w in src[i]]
    running = Counter(w for i in order[k:] for w in src[i])
    dr = Drawer(pool, rng)
    signs = sorted({s for w in pool for s in w})
    truth_rule = "R1" if scenario == "Awrong" else "R2"
    truth = []
    for name, d in struct["pages"].items():
        favs = None
        if scenario == "reuse":
            favs = [pool[i] for i in rng.integers(len(pool), size=REUSE_FAVS)]
        lines = [(l["kind"], [dr.draw(n, favs) for n in l["lengths"]], l["starts_par"], l["ends_par"])
                 for l in d["line order"]]
        truth.append(rc.page_from_lines(name, lines, rule=truth_rule))
    herbal = [[dr.draw(n) for n in v["lengths"]] for v in struct["herbal first lines (lengths only)"].values()]

    if scenario in ("A", "Awrong", "Aend"):
        for p in truth:
            for g in p.groups:
                words = [(pi, wi) for pi, para in enumerate(g.paras) for wi in range(len(para))]
                if not words:
                    continue
                for w, _k in g.labels:
                    if rng.random() < q:
                        same = [(pi, wi) for pi, wi in words if rc.lclass(len(g.paras[pi][wi])) == rc.lclass(len(w))]
                        pick = same or words
                        pi, wi = pick[rng.integers(len(pick))]
                        c = noisy(w, rng, signs)
                        if scenario == "Aend":        # the copy ends differently (like a changed word ending)
                            c = c[:-1] + (signs[rng.integers(len(signs))],)
                        g.paras[pi][wi] = c
    elif scenario == "B":
        for p in truth:
            for g in p.groups:
                for i, (w, kind) in enumerate(g.labels):
                    if rng.random() < q:
                        base = list(dr.rare_type(len(w)))
                        j = int(rng.integers(len(base)))
                        base[j] = signs[rng.integers(len(signs))]
                        g.labels[i] = (tuple(base), kind)
    elif scenario == "C":
        stem = dr.draw(int(rng.integers(5, 7)))[:2]
        jarvocab = [stem + dr.draw(int(rng.integers(3, 6)))[:int(rng.integers(2, 5))] for _ in range(4)]
        for p in truth:
            for g in p.groups:
                for i, (w, kind) in enumerate(g.labels):
                    if kind == "Lc" and rng.random() < q:
                        g.labels[i] = (noisy(jarvocab[rng.integers(4)], rng, signs), kind)
    elif scenario == "D":
        for p in truth:
            for w, _k, _g in p.labels():
                if rng.random() < q:
                    line = herbal[rng.integers(len(herbal))]
                    line[rng.integers(len(line))] = noisy(w, rng, signs)
    elif scenario not in ("null", "reuse"):
        raise ValueError(scenario)

    pages = [rc.regrouped(p) for p in truth] if truth_rule == "R1" else truth
    return rc.Book(pages, running, [w for line in herbal for w in line])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cell", required=True, choices=["null", "reuse", "A", "Awrong", "Aend", "B", "C", "D"])
    ap.add_argument("--strength", default="none", choices=["none", "strong", "medium", "weak"])
    ap.add_argument("--reps", type=int, default=200)
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--match", default="", help="design-stage only: e.g. A=exact,D=exact (file name gets _x)")
    a = ap.parse_args()
    for kv in filter(None, a.match.split(",")):
        k, v = kv.split("=")
        rc.MATCH[k] = v
    q = STRENGTH[a.cell][a.strength] if a.cell in STRENGTH else 0.0
    struct = json.loads(STRUCT.read_text(encoding="utf-8"))
    src = source_pages()
    t0 = time.time()
    cases = []
    tag = f"{a.cell}_{a.strength}" + ("_x" + a.match.replace("=", "").replace(",", "") if a.match else "")
    for r in range(a.start, a.start + a.reps):
        seed = SEED + 7919 * r + sum(map(ord, tag)) * 104729
        rng = np.random.default_rng(seed)
        book = make_case(struct, src, rng, a.cell, q)
        res = rc.run_all(book, SHUF, seed + 1)
        v = rc.verdicts(res)
        cases.append({"rep": r, "p": {k: (x["p"] if x else None) for k, x in res.items()},
                      "observed": {k: (x["observed"] if x else None) for k, x in res.items()},
                      "null_mean": {k: (x["null_mean"] if x else None) for k, x in res.items()},
                      "passes_holm": v["passes_holm"], "lead": {c: v["verdicts"][c] == "lead" for c in "ABCD"}})
    out = {"cell": a.cell, "strength": a.strength, "rate": q, "match": dict(rc.MATCH), "shuffles": SHUF, "seed": SEED,
           "reps": a.reps, "start": a.start, "seconds": round(time.time() - t0, 1),
           "shape": rc.describe(book), "cases": cases}
    path = RESULTS / f"recipe_planted_{tag}_{a.start}.json"
    path.write_text(json.dumps(out), encoding="utf-8")
    n = len(cases)
    print(tag, n, "cases", out["seconds"], "s")
    for c in "ABCD":
        print(f"  claim {c} lead: {sum(x['lead'][c] for x in cases)}/{n}")
    for t in rc.TESTS:
        print(f"  {t:11s} p<=0.05: {sum(1 for x in cases if x['p'][t] is not None and x['p'][t] <= 0.05)}/{n}"
              f"  Holm: {sum(x['passes_holm'][t] for x in cases)}/{n}")


if __name__ == "__main__":
    main()
