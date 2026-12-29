"""Round 58: Round 50 found a high "bursts" figure. Is that order in clumps, or order spread thinly everywhere, and can a plain habit make it?

    parts(pages) -> {"bursts", "level", "clumps", "page clumps"}      pages: as in src/round50_paths.py

A pair of neighbours gets a score: how much more often the OTHER half of the book has it than chance gives. Joined and look-alike pairs get 0.
    bursts       Round 50's figure: the top twentieth of all stretches of 30 pairs, less the same with each page's words in another order
    level        the middle of all scores, less the same with the words in another order: order anywhere
    clumps       the top twentieth, less the same with the pair scores themselves dealt out again over the half: order in clumps only
    page clumps  the same, with the scores dealt out again inside each page: clumps smaller than a page

The writers have no message:
    even pairs     40 favourite pairs of common words, everywhere                              (strength)
    phrases        runs of 2 to 5 words taken again from anywhere before, everywhere           (share of words)
    some pages     the same, but the share is drawn anew for each page: most have few, some many
    pairs again    as "phrases", but always just 2 words
    short phrases  as "phrases", 2 or 3 words
    set phrases    a fixed stock of 30 phrases, used on some pages much more than on others
    uneven copying one word in ten written after a word near it, but on some pages far more
"""
import json
import math
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round36_finder_text as T  # noqa: E402
import round46_make3 as make  # noqa: E402
import round48_books as b  # noqa: E402
import round50_paths as paths  # noqa: E402
import round50_trial as trial  # noqa: E402
import recipes_tests as recipes  # noqa: E402
import round51_proof as r51  # noqa: E402
import round52_strips as S  # noqa: E402
import round53_joined as joined  # noqa: E402
import round56_pairs as pairs  # noqa: E402

OUT, WINDOW, DRAWS = Path(__file__).resolve().parent.parent / "results/round58", paths.WINDOW, 8


def pair_scores(pages):
    """-> for each half, [[score of each pair] of each page]."""
    spell = {w: tuple(T.spell(w)) for _, ls in pages for ws in ls for w in ws}
    words, turn, halves = Counter(w for _, ls in pages for ws in ls for w in ws), Counter(), ([], [])
    for s, ls in pages:
        halves[turn[s] % 2].append(ls)
        turn[s] += 1
    out = []
    for a in (0, 1):
        seen = Counter(p for ls in halves[1 - a] for ws in ls for p in zip(ws, ws[1:]))
        left, right, n = Counter(), Counter(), seen.total()
        for (x, y), c in seen.items():
            left[x] += c
            right[y] += c
        out.append([np.array([0.0 if "?" in (x, y) or x + y in words or S.one_apart(spell[x], spell[y]) else math.log((seen[x, y] + .3) / (left[x] * right[y] / n + .3))
                              for ws in ls for x, y in zip(ws, ws[1:])]) for ls in halves[a]])
    return out


def top(half):
    m = np.sort(np.concatenate([np.convolve(q, np.ones(WINDOW) / WINDOW, "valid") for q in half if len(q) >= WINDOW]))
    return m[-(len(m) // 20):].mean()


def dealt(half, rng, inside):
    if inside:
        return [rng.permutation(q) for q in half]
    return np.split(rng.permutation(np.concatenate(half)), np.cumsum([len(q) for q in half])[:-1])


def parts(pages):
    pages = [(s, [ws for ws in ls if ws]) for s, ls in pages]
    pages = [(s, ls) for s, ls in pages if ls]
    real, rng, py, other, level = pair_scores(pages), np.random.default_rng(paths.SEED), random.Random(paths.SEED), [], []
    for _ in range(DRAWS):
        new = []
        for s, ls in pages:
            flat = [w for ws in ls for w in ws]
            py.shuffle(flat)
            it = iter(flat)
            new.append((s, [[next(it) for _ in ws] for ws in ls]))
        got = pair_scores(new)
        other.append(np.mean([top(h) for h in got]))
        level.append(np.mean([np.concatenate(h).mean() for h in got]))
    high = np.mean([top(h) for h in real])
    again = {inside: np.mean([top(dealt(h, rng, inside)) for h in real for _ in range(DRAWS)]) for inside in (False, True)}
    out = {"bursts": high - np.mean(other), "level": np.mean([np.concatenate(h).mean() for h in real]) - np.mean(level), "clumps": high - again[False], "page clumps": high - again[True]}
    return {k: round(float(v), 5) for k, v in out.items()}


def phrases(rows, share, rng, uneven=False, stock=0, longest=5):
    """Runs of 2 to 5 words are written over the text. Each comes from the same writer's own earlier lines, or from a fixed stock."""
    out, past, rate, store = [], [], {}, []
    for page, line, ws in rows:
        if page not in rate:
            rate[page] = min(.8, share * rng.gammavariate(.4, 2.5)) if uneven else share
        new, j = [], 0
        while j < len(ws):
            if len(past) > 2000 and rng.random() < rate[page] / (1 + longest / 2):
                if stock and len(store) < stock:
                    store.append(None)
                    k = rng.randrange(len(past) - 5)
                    store[-1] = past[k:k + rng.randint(2, longest)]
                k = rng.randrange(len(past) - 5)
                run = rng.choice(store) if stock else past[k:k + rng.randint(2, longest)]
                run = run[:len(ws) - j]
                new += run
                j += len(run)
            else:
                new.append(ws[j])
                j += 1
        past += new
        out.append((page, line, new))
    return out


def uneven_copying(rows, name, rng):
    pages, out = {}, []
    for r in rows:
        pages.setdefault(r[0], []).append(r)
    for page, rs in pages.items():
        out += b.changed(rs, min(.9, .1 * rng.gammavariate(.4, 2.5)), 0, f"{name} {page}")
    return out


WRITERS = {"plain": (None, (0,)), "even pairs": ("pairs", (1.5, 3, 5)), "phrases": ("phrases", (.05, .1, .2)), "pairs again": ("two", (.1, .15, .2, .3)), "short phrases": ("three", (.1, .15, .2)), "some pages": ("some", (.05, .1, .2)), "set phrases": ("set", (.03, .06, .12)), "uneven copying": ("uneven", (1,))}

MESSAGES = ("word code in runs, half of the book", "word code in runs, a quarter of the book", "word code in runs, a tenth of the book", "a word for each letter, as many as the book has")


def book(kind, much, seed):
    how, rng = WRITERS[kind][0], random.Random(f"r58 {kind} {much} {seed}")
    rows = pairs.rows_of(seed, much) if how == "pairs" else [(a, l, list(w)) for a, l, w in make.rows(make.write(580000 + seed, {**make.SETTINGS, "split": 0.0}))]
    if how in ("phrases", "two", "three", "some", "set"):
        rows = phrases(rows, much, rng, how in ("some", "set"), 30 * (how == "set"), {"two": 2, "three": 3}.get(how, 5))
    rows = uneven_copying(rows, f"r58 {seed}", rng) if how == "uneven" else b.changed(rows, b.COPYING, 0, f"r58 {seed}")
    return r51.pages_of(b.typed(trial.gaps(rows, f"r58 {kind} {much} {seed}"), f"r58 {kind} {much} {seed}", "first"))


def back(pages, k):
    """RECIPES.md's count: runs of k words that come back within the next 1,500 words, less the same when shuffled. The higher of the two styles."""
    return round(max(recipes.runs_back([[ws for ws in ls] for s, ls in pages if s == one], k, 0, 5)[2] for one in "AB"), 5)


def figures(pages):
    g = joined.score(pages)
    return {**parts(pages), "all": g.get("all"), "without": g.get("without"), "runs of 2": back(pages, 2), "runs of 3": back(pages, 3), "k or t": round(paths.k_or_t(pages, 10), 5)}


if __name__ == "__main__":
    k, of, first, many = map(int, sys.argv[1:5])
    only = sys.argv[5].split(",") if len(sys.argv) > 5 else WRITERS
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = [(kind, m, first + i) for i in range(many) for kind, (_, ms) in WRITERS.items() if kind in only for m in ms]
    if "message" in only:
        jobs += [(m, None, first + i) for i in range(many) for m in MESSAGES]
    with (OUT / f"practice_{first}_{k}.jsonl").open("w", encoding="utf-8", newline="") as f:
        for kind, m, seed in jobs[k::of]:
            f.write(json.dumps({"kind": kind, "much": m, "seed": seed, **figures(trial.own(kind, seed) if m is None else book(kind, m, seed))}) + chr(10))
            f.flush()
