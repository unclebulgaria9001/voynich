"""Round 63, the fit: a loop of small regressions that moves a made-up scribe towards the published habits of the manuscript.

    python -X utf8 -I src/round63_loop.py run NAME [LOOPS]        # NAME is one of KINDS; writes work/par/r63/loop/NAME.json after each loop, starts again where it stopped
    python -X utf8 -I src/round63_loop.py open NAME ...            # the kept-back habits, once, at the end

Made-up books only. Each loop: 48 books in opposite pairs, every dial moved up or down by chance; a straight-line fit of each habit on the dials;
the step that brings the FIT habits nearest; 15 new books at the new place. The step is kept only if those new books are nearer. If not, the moves are halved.
One cause is one group and has one vote. KEPT habits are never read by the loop: it stores that they were left out.
"""
import json
import os
import random
import statistics
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round46_habits3 as h3  # noqa: E402
import round63_scribe as sc  # noqa: E402

OUT = sc.ROOT / "work/par/r63/loop"
if os.environ.get("LOOP_OUT"):
    OUT = OUT.parent / os.environ["LOOP_OUT"]
GROUPS = {                                                             # first match wins, so the order matters
    "KEPT repeats": ["same word twice", "a word comes back later", "share of a line's words also", "doubled words"],
    "KEPT word order": ["word order (M2)", "word pairs that come back", "far word pairs", "halves alike", "pairs of common words"],
    "WATCH once-only twins": ["once-only word with", "the same on another page", "the commoner twin"],
    "WATCH pages and sheets": ["page spelling score", "the two leaves", "late plant pages"],
    "labels and rings": ["labels ", "label words", "ring text"],
    "signs in a word": ["letters easy to guess"],
    "length and lone signs": ["mean word length", "spread of word", "words of 1 to 3", "standing alone", "words that start with qo"],
    "stock of words": ["different words", "words seen once", "share of words used once"],
    "neighbour tie": ["neighbour link", "endings of neighbours"],
    "spaces": ["space rule", "split words"],
    "paragraphs": ["paragraph starts", "pol opens", "p and f signs"],
    "lines": ["line starts", "line ends", "m words", "sh leans", "t leans", "line avoids"],
    "near copies": ["near copies", "look-alike earlier", "near-twin", "the same against a page", "neighbours one sign apart"],
}
# dial: (start, first move, lowest, highest). The first ones belong to the letter table, the rest are habits of the hand.
DIALS = {"look": (.3, .15, 0, 1), "again": (.4, .2, 0, 1), "split": (.42, .15, 0, .95), "join": (.02, .02, 0, .2), "shy": (.4, .4, -3, 3), "echo end": (.47, .25, -1, 2),
         "tie": (1.8, .4, 0, 5), "use heart": (.34, .08, .02, .9), "use slip": (.68, .1, .05, .98), "new on slip": (.2, .08, 0, .9), "from sheet": (.73, .1, 0, 1), "change": (.51, .1, .02, .95),
         "look back": (.295, .1, 0, .9), "bare": (1.45, .2, .5, 3), "steep": (1.5, .15, .8, 2.5), "lone": (.014, .005, 0, .06), "page taste": (.615, .15, 0, 2), "avoid": (.22, .12, 0, 1), "start mark": (.44, .08, 0, 1),
         "slide": (1.5, .5, 0, 5), "label o": (.38, .08, 0, 1), "pol": (.071, .02, 0, .3), "first line p": (.6, .1, 0, 1), "odd": (.65, .12, 0, 1), "remember": (.23, .08, 0, 1)}
SPLIT = {"change": (.10, -.10), "look back": (.075, -.075), "page taste": (-.225, .225)}      # what style A and style B have more or less than the dial
BASE = {**sc.BASE, "match": True}
KINDS = {"half": {"speak": .5}, "quarter": {"speak": .25}, "half shuffled": {"speak": .5, "order": "shuffled"}, "none": {"speak": 0.0},
         "half recipes": {"speak": .5, "text": "recipes"}, "half shorthand": {"speak": .5, "text": "shorthand medicine"}, "three quarters": {"speak": .75}}


def group(name):
    return next(g for g, keys in GROUPS.items() if any(name.startswith(k) or k in name for k in keys))


NAMES = [n for n, t in h3.TARGETS.items() if t[3] != "page shape"]
FIT = [n for n in NAMES if not group(n).startswith(("KEPT", "WATCH"))]
WATCH = [n for n in NAMES if group(n).startswith("WATCH")]
KEPT = [n for n in NAMES if group(n).startswith("KEPT")]


def settings(kind, at):
    d = dict(at)
    how = {**BASE, **KINDS[kind], "look": d.pop("look"), "again": d.pop("again"), "split": d.pop("split"), "join": d.pop("join")}
    how["dials"] = {k: ({"A": max(0, v + SPLIT[k][0]), "B": max(0, v + SPLIT[k][1])} if k in SPLIT else v) for k, v in d.items()}
    return how


def one(job):
    kind, seed, at, names = job
    how = settings(kind, at)
    if how["speak"]:
        book, table, sent, quiet, _tell = sc.one_book(seed, how)
        if sc.read(book, table, how["carrier"], set(quiet)) != sent:
            return None
    else:
        book, sent = sc.write(seed, {"split": how["split"], **how["dials"]}, join=how["join"], look=how["look"], again=how.get("again", 0.0)), []
    got = h3.habits(book)
    return {"seed": seed, "letters": len(sent), "off": [None if got.get(n) is None else (got[n] - h3.TARGETS[n][0]) / h3.TARGETS[n][2] for n in names]}


def table_of(rows):
    """Books by habits; a habit not measured in a book is nan, not zero."""
    return np.array([[np.nan if x is None else x for x in r["off"]] for r in rows if r], float)


def miss(Y, names):
    """Mean over groups of the mean clipped square of the middle book. A book with no number for a habit does not count for that habit."""
    mid = np.nanmedian(Y, 0)
    by = {}
    for n, x in zip(names, mid):
        by.setdefault(group(n), []).append(9.0 if np.isnan(x) else min(9.0, x * x))
    return statistics.fmean(statistics.fmean(v) for v in by.values()), {g: round(statistics.fmean(v), 2) for g, v in by.items()}


def book_spread(Y, names):
    """The miss of each whole book, so a good median cannot hide bad books. -> lowest, middle, highest."""
    out = []
    for row in Y:
        by = {}
        for n, x in zip(names, row):
            by.setdefault(group(n), []).append(9.0 if np.isnan(x) else min(9.0, x * x))
        out.append(statistics.fmean(statistics.fmean(v) for v in by.values()))
    out.sort()
    return [round(out[0], 2), round(out[len(out) // 2], 2), round(out[-1], 2)]


def run(kind, loops):
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"{kind.replace(' ', '_')}.json"
    S = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"kind": kind, "left out of the loop": KEPT, "at": {k: v[0] for k, v in DIALS.items()}, "size": 1.0, "history": []}
    names, keys = FIT + WATCH, list(DIALS)
    size_of = {}
    for n in FIT:
        size_of[group(n)] = size_of.get(group(n), 0) + 1
    w = np.array([1 / np.sqrt(size_of[group(n)]) for n in FIT])
    idle = {"half": 0, "none": 4}.get(kind, 0)                          # with no message the four table dials do little; split still works
    with ProcessPoolExecutor(5) as pool:
        base = 700000 + 10000 * list(KINDS).index(kind)
        if not S["history"]:
            Y = table_of(pool.map(one, [(kind, base + 9000 + i, S["at"], names) for i in range(15)]))
            m, by = miss(Y[:, :len(FIT)], FIT)
            S["history"].append({"loop": 0, "miss": round(m, 3), "groups": by, "watched": miss(Y[:, len(FIT):], WATCH)[1], "whole books: low, middle, high": book_spread(Y[:, :len(FIT)], FIT), "kept": True})
            print(kind, S["history"][-1], flush=True)
        while len(S["history"]) <= loops and S["size"] > .12:
            loop = len(S["history"])
            rng, jobs, X = random.Random(f"{kind} {loop}"), [], []
            for i in range(24):
                z = {k: rng.choice((-1, 1)) for k in keys}
                for side in (1, -1):
                    at, x = {}, []
                    for k in keys:
                        _s, step, lo, hi = DIALS[k]
                        at[k] = min(hi, max(lo, S["at"][k] + side * z[k] * step * S["size"]))
                        x.append((at[k] - S["at"][k]) / step)
                    jobs.append((kind, base + loop * 100 + len(jobs), at, names))
                    X.append(x)
            rows = list(pool.map(one, jobs))
            keep = [i for i, r in enumerate(rows) if r]
            X, Y = np.array(X)[keep], table_of(rows)[:, :len(FIT)]
            col = np.nanmean(np.where(np.isnan(Y), np.nan, Y), 0)
            Y = np.where(np.isnan(Y), col[None, :], Y)
            A = np.hstack([np.ones((len(X), 1)), X])
            B = np.linalg.solve(A.T @ A + np.diag([1e-6] + [2 * S["size"] ** 2] * len(keys)), A.T @ np.clip(Y, -8, 8))
            J, r0 = B[1:].T * w[:, None], B[0] * w
            r0 = np.clip(r0, -3 * w, 3 * w)                             # a habit that is far off does not pull more than one three gaps off
            step = np.linalg.solve(J.T @ J + .6 * np.eye(len(keys)), -J.T @ r0)
            step = np.clip(step, -1.5 * S["size"], 1.5 * S["size"])
            new = {k: float(min(DIALS[k][3], max(DIALS[k][2], S["at"][k] + step[i] * DIALS[k][1]))) for i, k in enumerate(keys)}
            # both places are written with the same fresh start numbers
            fresh = [base + 9000 + loop * 20 + i for i in range(15)]
            Yn, Yo = (table_of(pool.map(one, [(kind, s, at, names) for s in fresh])) for at in (new, S["at"]))
            (mn, by), (mo, _b) = miss(Yn[:, :len(FIT)], FIT), miss(Yo[:, :len(FIT)], FIT)
            better = mn < mo
            spread = book_spread((Yn if better else Yo)[:, :len(FIT)], FIT)
            S["history"].append({"loop": loop, "miss": round(mn, 3), "miss of the old place on the same books": round(mo, 3), "groups": by, "watched": miss((Yn if better else Yo)[:, len(FIT):], WATCH)[1], "whole books: low, middle, high": spread, "kept": better})
            if better:
                S["at"] = new
            else:
                S["size"] /= 2
            path.write_text(json.dumps(S, indent=1), encoding="utf-8")
            print(kind, S["history"][-1], flush=True)
    path.write_text(json.dumps(S, indent=1), encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1] == "run":
        run(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 12)
    else:
        for kind in sys.argv[2:]:
            S = json.loads((OUT / f"{kind.replace(' ', '_')}.json").read_text(encoding="utf-8"))
            with ProcessPoolExecutor(5) as pool:
                Y = table_of(pool.map(one, [(kind, 990000 + i, S["at"], KEPT) for i in range(20)]))
            print(kind, miss(Y, KEPT))
