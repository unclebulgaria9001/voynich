"""Plants-come-twice test (TWICE-PLAN.md): the planted proof, on FAKE books only.

A fake book copies the real groups' structure (results/twice_structure.json): the same page names, leaves, sheets and
number of running words on every page. No word of any early plant, late plant or recipe page is read: only the
structure file is used for those pages.

The fake text is real Voynich running text from OUTSIDE the pages under test, all Currier B, open pages only:
  plant stand-in    the star pages (section "stars", Currier B)
  recipe stand-in   the bathing pages (section "balneological", Currier B)
  third source      the Currier B text-only and round-diagram pages (used for "other" and for the nearness drift)
  Currier A source  the only open Currier A pages outside the three groups (f1r, f58r, f58v; used for "language")
Every fake page is a run of consecutive words from its stand-in, starting at a random place (so a page holds together
as a real page does, and fake pages have no nearness to each other unless it is planted).

Cells (scenario, strength):
  null        nothing planted
  vocab       each late-page word is, with chance q, swapped for a random recipe stand-in word     (0.4 / 0.2 / 0.1)
  form        each late-page word of 3+ signs gets, with chance q each, the first two and the last two signs of
              random recipe stand-in words                                                         (0.6 / 0.4 / 0.2)
  length      each late-page word is, with chance q, swapped for a plant stand-in word whose length class is drawn
              from the recipe stand-in's lengths                                                   (0.6 / 0.4 / 0.2)
  other       each late-page word is, with chance q, swapped for a third-source word: late pages differ from the
              early pages in a way that has nothing to do with the recipe pages                    (0.4 / 0.2 / 0.1)
  language    each late-page word is, with chance q, swapped for a Currier A word from outside the groups: a
              change of writing style only, with nothing taken from the recipe stand-in            (0.4 / 0.2 / 0.1)
  common      each late-page word is, with chance 0.4, one of the 20 commonest plant stand-in words
  near_short  nearness only: on EVERY page each word is, with chance 0.3, swapped for a word from the third source
              laid along the book by leaf number, from a window 3 leaves either side of the page's leaf
  near_long   the same with a window 12 leaves either side (nearness reaching well past the 5-leaf rule)

    python -I src/twice_plant.py --cell null --reps 200 --start 0
    python -I src/twice_plant.py --cell vocab --strength strong --reps 200
"""
import argparse
import json
import sys
import time
import zlib
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import twice_core as tc
from loader import ROOT, glyphs, load

RESULTS = ROOT / "results"
STRUCT = RESULTS / "twice_structure.json"
SEED = 20261242
STRENGTH = {"vocab": {"strong": 0.4, "medium": 0.2, "weak": 0.1},
            "form": {"strong": 0.6, "medium": 0.4, "weak": 0.2},
            "length": {"strong": 0.6, "medium": 0.4, "weak": 0.2},
            "other": {"strong": 0.4, "medium": 0.2, "weak": 0.1},
            "language": {"strong": 0.4, "medium": 0.2, "weak": 0.1}}
SINGLE = {"null": None, "common": 0.4, "near_short": 0.3, "near_long": 0.3}
NEAR_WINDOW = {"near_short": 3, "near_long": 12}
LAST_LEAF = 116


def donors():
    """Open pages outside the plant and recipe sections, in book order. load() returns open pages only."""
    star, bath, third, a_out = [], [], [], []
    for p in load():
        if p.section in ("herbal", "pharmaceutical"):
            continue
        if p.language == "A":
            a_out += [tuple(glyphs(w)) for l in p.lines if l.kind[:1] != "L" for w in l.words
                      if w and not tc.BAD.search(w)]
            continue
        if p.language != "B":
            continue
        if p.section == "stars":
            star += tc.running_words(p, glyphs)
        elif p.section == "balneological":
            bath += tc.running_words(p, glyphs)
        elif p.section in ("text only", "cosmological"):
            third += [tuple(glyphs(w)) for l in p.lines if l.kind[:1] != "L" for w in l.words
                      if w and not tc.BAD.search(w)]
    return star, bath, third, a_out


def chunk(stream, n, rng):
    s = int(rng.integers(len(stream)))
    return [stream[(s + k) % len(stream)] for k in range(n)]


def make_case(struct_pages, src, rng, scenario, q):
    star, bath, third, a_out, by_len, common, common_w = src
    pages = []
    for name, d in struct_pages.items():
        stream = bath if d["group"] == "recipe" else star
        pages.append({"name": name, "role": d["group"], "leafno": tc.leaf_number(d["leaf"]),
                      "sheet": f"{d['quire']}{d['bifolio']}", "words": chunk(stream, d["running words"], rng)})
    pick = lambda v: v[int(rng.integers(len(v)))]
    for p in pages:
        w = p["words"]
        if scenario in NEAR_WINDOW:
            half = NEAR_WINDOW[scenario] * len(third) / LAST_LEAF
            c = p["leafno"] / LAST_LEAF * len(third)
            lo, hi = int(max(0, c - half)), int(min(len(third), c + half + 1))
            for k in range(len(w)):
                if rng.random() < q:
                    w[k] = third[int(rng.integers(lo, hi))]
            continue
        if p["role"] != "late" or scenario == "null":
            continue
        for k in range(len(w)):
            if scenario == "vocab" and rng.random() < q:
                w[k] = pick(bath)
            elif scenario == "other" and rng.random() < q:
                w[k] = pick(third)
            elif scenario == "language" and rng.random() < q:
                w[k] = pick(a_out)
            elif scenario == "length" and rng.random() < q:
                w[k] = pick(by_len[tc.lclass(len(pick(bath)))])
            elif scenario == "common" and rng.random() < q:
                w[k] = common[int(rng.choice(len(common), p=common_w))]
            elif scenario == "form" and len(w[k]) >= 3:
                x = list(w[k])
                if rng.random() < q:
                    d = pick(bath)
                    while len(d) < 3:
                        d = pick(bath)
                    x[:2] = d[:2]
                if rng.random() < q:
                    d = pick(bath)
                    while len(d) < 3:
                        d = pick(bath)
                    x[-2:] = d[-2:]
                w[k] = tuple(x)
    return tc.Book(pages)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cell", required=True, choices=list(STRENGTH) + list(SINGLE))
    ap.add_argument("--strength", default="none", choices=["strong", "medium", "weak", "none"])
    ap.add_argument("--reps", type=int, default=200)
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--outdir", default=str(RESULTS), help="pilot runs write outside the project")
    a = ap.parse_args()
    q = STRENGTH[a.cell][a.strength] if a.cell in STRENGTH else SINGLE[a.cell]
    struct = json.loads(STRUCT.read_text(encoding="utf-8"))
    star, bath, third, a_out = donors()
    by_len = defaultdict(list)
    for w in star:
        by_len[tc.lclass(len(w))].append(w)
    top = Counter(star).most_common(20)
    common = [w for w, _ in top]
    cw = np.array([c for _, c in top], float)
    src = (star, bath, third, a_out, by_len, common, cw / cw.sum())
    seed0 = SEED + zlib.crc32(f"{a.cell}/{a.strength}".encode()) % 100000 * 1000
    cases = []
    t0 = time.time()
    for r in range(a.start, a.start + a.reps):
        rng = np.random.default_rng(seed0 + r)
        book = make_case(struct["pages in groups"], src, rng, a.cell, q)
        res = tc.run_all(book, seed0 + r + 7)
        v = tc.verdicts(res, tc.ALL_TESTS)          # quick look only; the summary applies the frozen rules
        cases.append({"p": {t: res[t]["p"] for t in tc.ALL_TESTS + tc.GATES},
                      "passes_holm": v["passes_holm"], "gate_tripped": v["gate_tripped"], "verdicts": v["verdicts"]})
    out = {"cell": a.cell, "strength": a.strength, "q": q, "start": a.start, "reps": a.reps, "seed0": seed0,
           "donor words": {"star": len(star), "bath": len(bath), "third": len(third),
                                                                                "currier A outside": len(a_out)},
           "seconds": round(time.time() - t0, 1), "cases": cases}
    path = Path(a.outdir) / f"twice_planted_{a.cell}_{a.strength}_{a.start}.json"
    path.write_text(json.dumps(out), encoding="utf-8")
    lead = {qq: sum(c["verdicts"][qq] == "lead" for c in cases) / len(cases) for qq in ("Q1", "Q2")}
    gate = sum(any(c["gate_tripped"].values()) for c in cases) / len(cases)
    print(a.cell, a.strength, "lead rate", lead, "any gate tripped", round(gate, 3), "s", out["seconds"])


if __name__ == "__main__":
    main()
