"""FLAIR-PLAN.md step 3: the proof again, on MADE-UP books and MADE-UP columns, with the lookers' real merged marks in
place of invented ones and with the very code the real run uses (src/flair_core.py).

Made-up words are drawn from each writing style's pooled word list (src/sheet_plant.py). No real paragraph, line or
column is scored. The real order of the column is never tested: the column rows use the real signs in random order, or
made-up columns.

    python -I src/flair_proof.py --part letters --cells 0,1     # one or more rows at a time; rows are kept as they finish
    python -I src/flair_proof.py --part signs
    python -I src/flair_proof.py --part sum                     # gathers results/flair_proof.json
"""
import argparse
import json
import sys
import time
import zlib
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import flair_core as fc
from flair_power import SIGMA, draw_shapes, features
from loader import ROOT, glyphs, load
from sheet_plant import FieldMaker, word_lists

PARTS = ROOT / "results" / "flair_proof_parts"
OUT = ROOT / "results" / "flair_proof.json"
SEED, SHUF = 27122026, 999
# habit shares: sheet, page, letter (whole group), first on page, letter differently on each sheet
WORLDS = {"mild": (0.20, 0.20, 0.05, 0.05, 0.0), "nasty": (0.15, 0.25, 0.15, 0.15, 0.0),
          "letter": (0.15, 0.15, 0.40, 0.05, 0.0), "letter by sheet": (0.15, 0.15, 0.05, 0.05, 0.30)}
LETTERS = [  # name, world, shape habit, signs trade places, marks, books
    ("no effect, mild", "mild", 0.0, False, "real", 400),
    ("no effect, nasty", "nasty", 0.0, False, "real", 400),
    ("no effect, strong habit for the opening letter", "letter", 0.0, False, "real", 400),
    ("no effect, opening-letter habit that changes from sheet to sheet", "letter by sheet", 0.0, False, "real", 400),
    ("no effect, invented marks that are 95% the letter, strong letter habit", "letter", 0.0, False, "letter", 400),
    ("no effect, invented marks that are 95% the letter, letter habit changes by sheet", "letter by sheet", 0.0, False,
     "letter", 400),
    ("shape habit 0.10", "mild", 0.10, False, "real", 200),
    ("shape habit 0.20", "mild", 0.20, False, "real", 400),
    ("shape habit 0.40", "mild", 0.40, False, "real", 200),
    ("two common signs trade places in decorated paragraphs", "mild", 0.0, True, "real", 200),
    ("for comparison: shape habit 0.20, the plan's invented mixed marks on the same paragraphs", "mild", 0.20, False, "mixed", 200),
]


def seed(name, rep):
    return np.random.default_rng([SEED, zlib.crc32(name.encode()), rep])


def rate(ps, at):
    """Share at or under `at`, with a 95% range (Wilson)."""
    n, k = len(ps), int((np.array(ps) <= at + 1e-12).sum())
    f, z = k / n, 1.96
    mid, half = (f + z * z / 2 / n) / (1 + z * z / n), z * np.sqrt(f * (1 - f) / n + z * z / 4 / n / n) / (1 + z * z / n)
    return [round(f, 4), round(float(max(0, mid - half)), 4), round(float(min(1, mid + half)), 4)]


class Book:
    def __init__(self):
        self.lists = word_lists()
        self.makers = {s: FieldMaker(self.lists[s][0]) for s in self.lists}
        self.orders = json.loads((ROOT / "data/salt/salt_structure.json").read_text(encoding="utf-8"))["orders"]
        self.feats = {s: features(self.makers[s], self.lists[s][0], self.orders[s]["freq"]) for s in self.lists}

    def bodies(self, paras, shapes, world, rho, swap, rng):
        """As make_book() in flair_power.py, plus a letter habit that can change from sheet to sheet."""
        ws, wp, wl, wf, wls = WORLDS[world]
        X = np.zeros((len(paras), 63))
        for style in ("A", "B"):
            mine = [i for i, q in enumerate(paras) if q["style"] == style]
            fm, (_, f), M = self.makers[style], self.lists[style], self.feats[style]
            D, z = fm.dims(), {}

            def field(key):
                if key not in z:
                    z[key] = rng.standard_normal(D)
                return z[key]
            sw = [rng.choice(6, 2, replace=False) for _ in range(3)] if swap else None
            for i in mine:
                q = paras[i]
                h = (np.sqrt(1 - ws - wp - wl - wf - wls - rho) * rng.standard_normal(D) + np.sqrt(ws) * field(("s", q["sheet"]))
                     + np.sqrt(wp) * field(("p", q["page"])) + np.sqrt(wl) * field(("l", q["stratum"], q["letter"]))
                     + np.sqrt(wf) * field(("f", q["stratum"], q["n"] == 1)))
                if wls:
                    h = h + np.sqrt(wls) * field(("ls", q["sheet"], q["letter"]))
                if rho:
                    h = h + np.sqrt(rho) * field(("g", q["stratum"], int(shapes[i])))
                lp = np.log(f) + SIGMA * fm.to_words(h)
                p = np.exp(lp - lp.max())
                x = rng.multinomial(q["body_words"], p / p.sum()) @ M
                if swap and shapes[i] in (1, 2, 3):
                    a, b = sw[shapes[i] - 1]
                    for off in (0, 21, 42):
                        x[[off + a, off + b]] = x[[off + b, off + a]]
                X[i] = x
        return X


def letter_marks(paras, rng):
    """Invented: the drawn shape is the typed opening sign over again, 95 times in 100."""
    own = {"t": 0, "p": 1, "k": 2, "f": 3, "other": 4}
    s = np.array([own[q["letter"]] for q in paras])
    odd = rng.random(len(s)) < 0.05
    s[odd] = rng.integers(0, 4, odd.sum())
    return s


def wrong_some(shapes, rng):
    """5 in 100 agreed marks are wrong: the made-up text follows the true shape, the test sees the merged mark."""
    t = shapes.copy()
    w = (rng.random(len(t)) < 0.05) & (t < 4)
    t[w] = rng.integers(0, 4, w.sum())
    return t


def letters(which, part):
    paras, real, _ = fc.marks()
    book = Book()
    for ci in which:
        name, world, rho, swap, kind, reps = LETTERS[ci]
        t0, rows = time.time(), []
        path = PARTS / f"letters_{ci}_{part}.json"
        lo, hi = part * 100, min(reps, part * 100 + 100)
        for rep in range(lo, hi):
            rng = seed(name, rep)
            shapes = (real if kind == "real" else letter_marks(paras, rng) if kind == "letter" else
                      draw_shapes(paras, "even", rng, True))
            X = book.bodies(paras, wrong_some(shapes, rng), world, rho, swap, rng)
            r = fc.letters_test(X, paras, shapes, SHUF, rng, refit=True)
            rows.append([r["p page shuffle"], r["p same-letter shuffle"], r["p same-letter shuffle, re-fitted form"],
                         r["share from pairs on different pages"], r["paragraphs that can move, page shuffle"],
                         r["paragraphs that can move, same-letter shuffle"]])
        path.write_text(json.dumps({"cell": name, "rows": rows}), encoding="utf-8")
        a = np.array([x[:3] for x in rows])
        print(ci, name, len(rows), "page<=.05/.01", (a[:, 0] <= .05).mean(), (a[:, 0] <= .01).mean(), "guard<=.05",
              (a[:, 1] <= .05).mean(), "refit", (a[:, 2] <= .05).mean(), "lead", ((a[:, 0] <= .01) & (a[:, 1] <= .05)).mean(),
              round(time.time() - t0), "s", flush=True)


# ------------------------------------------------------------------------------------------------ signs
def fake_column(pool, used, q, rng):
    """A made-up column as long as the real one. With chance q the next sign is one step round the ring from the last;
    else it is a fresh draw from the real column's own signs. The signs the lookers disagreed on are lost as in life."""
    twin = {4: (4, 12), 12: (4, 12)}
    col = []
    for _ in range(len(used)):
        if col and col[-1] and rng.random() < q:
            at = int(rng.choice(col[-1]))
            nxt = (at - 1 + int(rng.choice([-1, 1]))) % fc.RING + 1
            col.append(list(twin.get(nxt, (nxt,))))
        else:
            col.append(pool[rng.integers(len(pool))])
    return [c if u else [] for c, u in zip(col, used)]


def signs(reps=1000):
    out = {}
    _, _, column = fc.marks()
    used = [r["used"] for r in column]
    pool = [r["ring places"] for r in column if r["used"]]
    pages = load()
    rare = fc.rare_places(pages, glyphs)
    assert rare["places"] == fc.RARE_PLACES
    out["ring's rare shapes in the typed book (57v and 66r left out)"] = rare
    n = sum(used)

    def put(test, name, ps, **more):
        out.setdefault(test, []).append({"cell": name, "columns": len(ps), "p<=0.05": rate(ps, 0.05), "p<=0.01": rate(ps, 0.01), **more})
        print(test, out[test][-1], flush=True)

    # R1: made-up columns; q = share of rare ring shapes
    need = next(k for k in range(n + 1) if fc.tail(n, k, max(rare["rate in the book"], fc.FLOOR)) <= 0.01)
    out["R1: rare shapes needed for a lead, of signs used"] = [need, n]
    for name, q in (("no effect: rare shapes at the book rate", rare["rate in the book"]),
                    ("no effect: 1 in 100 (the floor)", 0.01),
                    ("no effect: the rate among signs that stand alone elsewhere", rare["rate among signs standing alone"]),
                    ("1 sign in 20", 0.05), ("1 sign in 10", 0.10), ("1 sign in 5", 0.20)):
        ps = []
        for rep in range(4000):
            rng = seed("R1" + name, rep)
            col = [[fc.RARE_PLACES[0]] if rng.random() < q else [1] for _ in used]
            ps.append(fc.r1(col, used, rare["rate in the book"])["p"])
        put("R1", name, ps)

    # R2
    trip = {}                                  # which sign follows which inside ordinary words: a text-like column
    ring = next(l for p in pages if p.name == "f57v" for l in p.lines if len(l.words) == 68).words
    place = {}
    for i, w in enumerate(ring):
        place.setdefault(glyphs(w)[0], set()).add(i % 17 + 1)
    for p in pages:
        if p.name in ("f57v", "f66r") or p.language != "B":
            continue
        for l in p.lines:
            if l.kind[:1] == "P":
                g = [x for w in l.words for x in glyphs(w)]
                for a, b in zip(g, g[1:]):
                    trip.setdefault(a, {}).setdefault(b, 0)
                    trip[a][b] += 1
    trip = {a: (list(d), np.array(list(d.values()), float) / sum(d.values())) for a, d in trip.items()}
    for name, q in (("no effect: the real signs in random order", None), ("no effect: made-up columns", 0.0),
                    ("no effect: signs follow each other as in ordinary text", "text"),
                    ("next-door 1.5 steps in 10", 0.15), ("next-door 3 steps in 10", 0.30), ("next-door 5 steps in 10", 0.50)):
        ps = []
        for rep in range(reps):
            rng = seed("R2" + name, rep)
            if q is None:
                col = [r["ring places"] if r["used"] else [] for r in column]
                col = [col[i] for i in rng.permutation(len(col))]
            elif q == "text":
                g, col = "o", []
                for u in used:
                    while True:
                        b, pr = trip.get(g, trip["o"])
                        g = b[rng.choice(len(b), p=pr)]
                        if g in place or rng.random() < 0.2:       # mostly ring shapes, as single-sign columns have
                            break
                    col.append(sorted(place.get(g, [])) if u else [])
            else:
                col = fake_column(pool, used, q, rng)
            ps.append(fc.r2(col, SHUF, rng)["p"])
        put("R2", name, ps)

    # R3 and R4: folio 66 recto's lines (lengths only) with the real merged signs beside them
    rows = fc.line_rows(column)
    a, b = [r["s1"] for r in rows], [r["s2"] for r in rows]
    page = next(p for p in pages if p.name == "f66r")
    lines = [l for l in page.lines if l.kind[:1] == "P" and l.words]
    lens = [len(lines[r["line"] - 1].words) - 1 for r in rows]
    opens = [lines[r["line"] - 1].starts_paragraph for r in rows]
    at = np.array([r["line"] for r in rows])
    kinds = sorted(set(a))
    m, book = len(rows), Book()
    fm, (_, f), M = book.makers["B"], book.lists["B"], book.feats["B"]
    out["R3 and R4: lines used, shortest and median line without its first word, pairs same / different / unclear"] = [
        m, int(min(lens)), float(np.median(lens)), [int(x) // 2 for x in (fc.same_diff(a, b)[0].sum(), fc.same_diff(a, b)[1].sum())]]

    def true_marks(rng):
        t = np.array([kinds.index(x) for x in a])
        w = rng.random(m) < 0.05
        t[w] = rng.integers(0, len(kinds), w.sum())
        return t

    def drift(rng, dims, phi=0.7):
        x = [rng.standard_normal(dims)]
        for _ in range(33):
            x.append(phi * x[-1] + np.sqrt(1 - phi * phi) * rng.standard_normal(dims))
        return np.array(x)[at]

    from collections import Counter
    first_in, first_open = Counter(), Counter()
    for p in pages:
        if p.language == "B" and p.name != "f66r":
            for l in p.lines:
                if l.kind[:1] == "P" and l.words:
                    (first_open if l.starts_paragraph else first_in)[glyphs(l.words[0])[0]] += 1

    def draw_first(rng, open_line):
        c = first_open if open_line else first_in
        return list(c)[rng.choice(len(c), p=np.array(list(c.values()), float) / sum(c.values()))]

    def first_signs(rng, obey, sticky):
        t = true_marks(rng)
        table = [draw_first(rng, False) for _ in kinds]
        s = []
        for i in range(m):
            if rng.random() < obey:
                s.append(table[t[i]])
            elif s and rng.random() < sticky:
                s.append(s[-1])
            else:
                s.append(draw_first(rng, opens[i]))
        return s

    D = fm.dims()
    for name, kind, k in (("no effect", "habit", 0.0), ("no effect: neighbouring lines alike", "drift", 0.4),
                          ("no effect: the line's own first sign sets a habit", "first", 0.4),
                          ("only a table for first signs (half the lines), and a first-sign habit", "first+table", 0.4),
                          ("every line turned on a disc by its sign", "disc", 1.0), ("half the lines turned", "disc", 0.5),
                          ("a quarter of the lines turned", "disc", 0.25), ("shared habit 0.40", "habit", 0.4),
                          ("shared habit 0.20", "habit", 0.2)):
        ps = []
        for rep in range(400):
            rng = seed("R3" + name, rep)
            t = true_marks(rng)
            pf, share = rng.standard_normal(D), 0.0
            extra = np.zeros((m, D))
            if kind == "habit" and k:
                share, extra = k, rng.standard_normal((len(kinds), D))[t]
            elif kind == "drift":
                share, extra = k, drift(rng, D)
            elif kind.startswith("first"):
                s = first_signs(rng, 0.5 if "table" in kind else 0.0, 0.0)
                fields = {g: rng.standard_normal(D) for g in sorted(set(s))}
                share, extra = k, np.array([fields[g] for g in s])
            X = np.zeros((m, 63))
            for i in range(m):
                h = np.sqrt(0.4) * pf + np.sqrt(0.6 - share) * rng.standard_normal(D) + np.sqrt(share) * extra[i]
                lp = np.log(f) + SIGMA * fm.to_words(h)
                p = np.exp(lp - lp.max())
                x = rng.multinomial(lens[i], p / p.sum()) @ M
                if kind == "disc" and rng.random() < k:
                    for off in (0, 21, 42):
                        x[off:off + 20] = np.roll(x[off:off + 20], (t[i] + 1) % 20)
                X[i] = x
            ps.append(fc.pairs_test(fc.line_likeness(X), a, b, SHUF, rng)["p"])
        put("R3", name, ps)
    for name, obey, sticky in (("no effect", 0.0, 0.0), ("no effect: a line often starts like the line above", 0.0, 0.4),
                               ("3 lines in 10 obey a table", 0.3, 0.0), ("half the lines obey", 0.5, 0.0),
                               ("8 lines in 10 obey", 0.8, 0.0)):
        ps = []
        for rep in range(reps):
            rng = seed("R4" + name, rep)
            ps.append(fc.pairs_test(fc.first_same(first_signs(rng, obey, sticky)), a, b, SHUF, rng)["p"])
        put("R4", name, ps)
    (PARTS / "signs.json").write_text(json.dumps(out, indent=1), encoding="utf-8")


def gather():
    out = {"what": "FLAIR-PLAN.md step 3: made-up books and columns only, with the real merged marks", "shuffles": SHUF,
           "rates are": "[share, low end, high end of the 95% range]", "letters": [], "signs": json.loads((PARTS / "signs.json").read_text(encoding="utf-8"))}
    for ci, (name, world, rho, swap, kind, reps) in enumerate(LETTERS):
        rows = [r for part in range((reps + 99) // 100) for r in json.loads((PARTS / f"letters_{ci}_{part}.json").read_text(encoding="utf-8"))["rows"]]
        assert len(rows) == reps
        a = np.array([r[:3] for r in rows])
        both = np.where((a[:, 0] <= 0.01) & (a[:, 1] <= 0.05), 0.0, 1.0)
        sh = [r[3] for r in rows if r[3] is not None and r[0] <= 0.01]
        out["letters"].append({"cell": name, "marks": kind, "books": reps, "page shuffle p<=0.05": rate(a[:, 0], 0.05),
                               "page shuffle p<=0.01": rate(a[:, 0], 0.01), "same-letter shuffle p<=0.05": rate(a[:, 1], 0.05),
                               "same-letter shuffle p<=0.01": rate(a[:, 1], 0.01),
                               "re-fitted same-letter form p<=0.05": rate(a[:, 2], 0.05),
                               "lead (page 0.01 and same-letter 0.05)": rate(both, 0.5),
                               "share of the number from different pages, median when page p<=0.01": float(np.median(sh)) if sh else None,
                               "paragraphs that can move, page and same-letter, mean": [float(np.mean([r[4] for r in rows])), float(np.mean([r[5] for r in rows]))]})
        print(json.dumps(out["letters"][-1]))
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", choices=["letters", "signs", "sum"], required=True)
    ap.add_argument("--cells", default="")
    ap.add_argument("--block", type=int, default=0, help="which hundred books")
    a = ap.parse_args()
    PARTS.mkdir(exist_ok=True)
    if a.part == "letters":
        letters([int(c) for c in a.cells.split(",")], a.block)
    elif a.part == "signs":
        signs()
    else:
        gather()
