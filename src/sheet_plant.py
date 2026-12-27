"""Sheet test (SHEET-PLAN.md): the planted proof, on FAKE leaves only.

The fake leaves copy the real structure (results/sheet_structure.json): the same usable leaves, the same gathering,
sheet, position, section, style and scribe, and the same number of paragraph words on each leaf. No real leaf's own
words are used: every fake word is drawn from a word list for its Currier style (all open paragraph text of that
style pooled, so the list carries no sheet, leaf or page information).

How a fake leaf is made. Each word w of the list has a base share f(w). A leaf's shares are
    f(w) * exp(SIGMA * h(w)),   h = sqrt(1 - rho) * own(leaf) + sqrt(rho) * shared(...)
where own(leaf) and shared(...) are random "habit fields". A habit field gives every word a value made of parts tied
to its first sign, its last sign, the signs it contains, and the word itself, so a habit shifts both spelling and
vocabulary. Then the leaf's words are drawn from its shares.

Cells (what "shared" is, and rho):
  null      nothing shared (rho 0): each leaf its own habit only
  sheet     the two leaves of one sheet share a field; rho 0.5 / 0.3 / 0.15 (strong / medium / weak)
  near      nearness only: a field that drifts smoothly along the book's leaf order (correlation exp(-d/2) for leaves
            d apart), rho 0.6. No sheet effect
  scribe    scribe only: all leaves of one scribe share a field, rho 0.6. No sheet effect
  quire     gathering only: all leaves of one gathering share a field, rho 0.6. No sheet effect
  depth     outer-to-inner drift: a field that drifts smoothly with the sheet's depth in its gathering (outermost
            sheet 1, next 2, ...; correlation exp(-step/1.5)), the same drift in every gathering, rho 0.6. Both leaves
            of a sheet have the same depth, so this is NOT free of a sheet effect; it shows what the test cannot split
  --quiet   halves SIGMA (leaves differ half as much in habit), for null and sheet medium

    python -I src/sheet_plant.py --cell null --reps 200 --start 0
    python -I src/sheet_plant.py --cell sheet --strength medium --reps 200 --start 0
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sheet_core as sc
from loader import ROOT, glyphs, load

RESULTS = ROOT / "results"
STRUCT = RESULTS / "sheet_structure.json"
SHUF = 1000                     # shuffles per test in the proof (the real run uses 10,000)
SEED = 20261227
SIGMA = 0.9                     # habit strength; see calibrate() and SHEET-PLAN.md
ALPHA_F, BETA_W = 0.5, 0.7      # weight of the sign parts and of the word part in a habit field
RHO = {"sheet": {"strong": 0.5, "medium": 0.3, "weak": 0.15},
       "near": {"strong": 0.6}, "scribe": {"strong": 0.6}, "quire": {"strong": 0.6}, "depth": {"strong": 0.6},
       "null": {"none": 0.0}}


def word_lists():
    """Currier style -> (list of words as sign tuples, base shares). Open pages only; paragraph lines only."""
    counts = {"A": {}, "B": {}}
    for p in load():
        if p.language not in counts:
            continue
        for l in p.lines:
            if l.kind[:1] == "P":
                for w in l.words:
                    if w:
                        t = tuple(glyphs(w))
                        counts[p.language][t] = counts[p.language].get(t, 0) + 1
    out = {}
    for s, c in counts.items():
        words = sorted(c)
        f = np.array([c[w] for w in words], dtype=float)
        out[s] = (words, f / f.sum())
    return out


class FieldMaker:
    """Random habit fields over one style's word list."""

    def __init__(self, words):
        self.words = words
        signs = sorted({g for w in words for g in w})
        si = {g: i for i, g in enumerate(signs)}
        self.K = len(signs)
        self.V = len(words)
        self.first = np.array([si[w[0]] for w in words])
        self.last = np.array([si[w[-1]] for w in words])
        C = np.zeros((self.V, self.K))
        for i, w in enumerate(words):
            for g in w:
                C[i, si[g]] += 1.0 / len(w)
        self.contain = C

    def dims(self):
        return 3 * self.K + self.V

    def to_words(self, z):
        """z: (..., dims) standard normal parts -> (..., V) field values."""
        K = self.K
        zs, ze, zc, zw = z[..., :K], z[..., K:2 * K], z[..., 2 * K:3 * K], z[..., 3 * K:]
        return ALPHA_F * (zs[..., self.first] + ze[..., self.last] + zc @ self.contain.T) + BETA_W * zw


def ar1(n, dims, phi, rng):
    """n steps of a smooth drift (each step correlation phi with the one before), unit spread."""
    x = np.empty((n, dims))
    x[0] = rng.standard_normal(dims)
    s = np.sqrt(1 - phi * phi)
    for t in range(1, n):
        x[t] = phi * x[t - 1] + s * rng.standard_normal(dims)
    return x


def make_fake(design, leaves_by_name, lists, makers, cell, rho, sigma, rng):
    """One fake set: leaf name -> list of words (sign tuples)."""
    names = design["usable leaves"]
    out = {}
    for style in ("A", "B"):
        mine = [n for n in names if leaves_by_name[n]["language"] == style]
        if not mine:
            continue
        fm = makers[style]
        words, f = lists[style]
        D = fm.dims()
        own = rng.standard_normal((len(mine), D))
        shared = np.zeros((len(mine), D))
        if cell == "sheet":
            keys = sorted({leaves_by_name[n]["sheet"] for n in mine})
            z = dict(zip(keys, rng.standard_normal((len(keys), D))))
            shared = np.array([z[leaves_by_name[n]["sheet"]] for n in mine])
        elif cell == "scribe":
            keys = sorted({leaves_by_name[n]["hand"] for n in mine})
            z = dict(zip(keys, rng.standard_normal((len(keys), D))))
            shared = np.array([z[leaves_by_name[n]["hand"]] for n in mine])
        elif cell == "quire":
            keys = sorted({leaves_by_name[n]["quire"] for n in mine})
            z = dict(zip(keys, rng.standard_normal((len(keys), D))))
            shared = np.array([z[leaves_by_name[n]["quire"]] for n in mine])
        elif cell == "near":
            drift = ar1(117, D, np.exp(-1 / 2.0), rng)
            shared = np.array([drift[int(n[1:])] for n in mine])
        elif cell == "depth":
            drift = ar1(8, D, np.exp(-1 / 1.5), rng)
            shared = np.array([drift[int(leaves_by_name[n]["sheet"].split("s")[1])] for n in mine])
        h = np.sqrt(1 - rho) * own + np.sqrt(rho) * shared
        vals = fm.to_words(h)
        logf = np.log(f)
        for k, n in enumerate(mine):
            lp = logf + sigma * vals[k]
            p = np.exp(lp - lp.max())
            p /= p.sum()
            pick = rng.choice(len(words), size=leaves_by_name[n]["paragraph_words"], p=p)
            out[n] = [words[i] for i in pick]
    return out


def calibrate(design, leaves_by_name, lists, makers, sigma, rng, reps=20):
    """Spread across fake herbal style A scribe 1 leaves of the share of words containing 'e' (fake data only)."""
    sds = []
    for _ in range(reps):
        fake = make_fake(design, leaves_by_name, lists, makers, "null", 0.0, sigma, rng)
        x = [np.mean(["e" in "".join(w) for w in fake[n]]) for n in design["usable leaves"]
             if design["type of leaf"][n] == "herbal/A/1"]
        sds.append(np.std(x))
    return float(np.mean(sds))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cell", required=True, choices=list(RHO))
    ap.add_argument("--strength", default=None)
    ap.add_argument("--reps", type=int, default=100)
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--calibrate", action="store_true")
    a = ap.parse_args()
    strength = a.strength or next(iter(RHO[a.cell]))
    rho = RHO[a.cell][strength]
    sigma = SIGMA / 2 if a.quiet else SIGMA

    struct = json.loads(STRUCT.read_text(encoding="utf-8"))
    design = sc.build_design(struct["leaves"])
    by_name = {l["leaf"]: l for l in struct["leaves"]}
    lists = word_lists()
    makers = {s: FieldMaker(lists[s][0]) for s in lists}
    if a.calibrate:
        rng = np.random.default_rng(SEED - 1)
        for s in (SIGMA / 2, SIGMA, SIGMA * 1.5):
            print(f"sigma {s:.2f}: spread of the 'contains e' share across fake herbal A leaves "
                  f"{calibrate(design, by_name, lists, makers, s, rng, 10):.3f}")
        return
    tester = sc.Tester(design)
    tag = f"{a.cell}_{strength}{'_quiet' if a.quiet else ''}"
    rows = []
    t0 = time.time()
    for rep in range(a.start, a.start + a.reps):
        seed = SEED + 7919 * rep + 104729 * (sorted(RHO).index(a.cell) + 1) + (13 if a.quiet else 0) \
            + {"strong": 0, "medium": 1, "weak": 2, "none": 3}[strength] * 31
        rng = np.random.default_rng(seed)
        fake = make_fake(design, by_name, lists, makers, a.cell, rho, sigma, rng)
        samples = sc.LeafSamples(fake, design, seed + 1)
        mats, _ = sc.pair_matrices(samples, design)
        res = tester.run(mats, SHUF, seed + 2)
        passed = sc.holm({t: res[t]["p"] for t in sc.TESTS})
        rows.append({"rep": rep, "p": {t: res[t]["p"] for t in sc.TESTS},
                     "obs": {t: res[t]["observed"] for t in sc.TESTS}, "holm": passed})
    out = {"cell": a.cell, "strength": strength, "rho": rho, "sigma": sigma, "shuffles": SHUF,
           "reps": len(rows), "start": a.start, "seconds": round(time.time() - t0, 1), "rows": rows}
    path = RESULTS / f"sheet_planted_{tag}_{a.start}.json"
    path.write_text(json.dumps(out), encoding="utf-8")
    lead = {t: np.mean([r["holm"][t] for r in rows]) for t in sc.TESTS}
    raw = {t: np.mean([r["p"][t] <= 0.05 for r in rows]) for t in sc.TESTS}
    print(tag, "reps", len(rows), "sec", out["seconds"], "Holm pass", lead, "raw p<=0.05", raw)


if __name__ == "__main__":
    main()
