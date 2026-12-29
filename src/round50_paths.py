"""Round 50: a finder for the messages Round 55 left open. It reads a book along each hidden path and asks if there is order there.

    measures(pages) -> {name: figure or None}      pages: [(style, [words of a line, ...])], "?" is a gap

All but the last two are Round 53's score without joined pairs (word order that both halves of the book share), read another way:
    every other     the words of a line taken two by two apart: 1st, 3rd, 5th ... and 2nd, 4th, 6th ...
    down            the first words of the lines one under the other, then the second words, and so on, page by page
    line starts     only the first word of each line, one under the other. Few pairs, so the pages are dealt into halves eight times
    few letters     the 300 commonest words, boiled down to three patterns before the halves are laid on each other. When many words stand
                    for one letter or one word they share their company, and this brings it out
    bursts          do pairs that the other half also has come in clumps of 30 pairs? The top twentieth, less the same with each page's
                    words in another order
    k or t          bits saved for each choice of k or t when the three choices before it are known, learned on the other half, less the
                    same with the choices of a page dealt out again among like places in the line
"""
import math
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round36_finder_text as T  # noqa: E402
import round52_strips as S  # noqa: E402
import round53_joined as joined  # noqa: E402

SEED, LEVEL, LEAST, WINDOW = 20261250, 1500, 800, 30


def every_other(pages):
    return [(s, [x for ws in ls for x in (ws[0::2], ws[1::2]) if x]) for s, ls in pages]


def down(pages):
    return [(s, [[ws[k] for ws in ls if len(ws) > k] for k in range(max(map(len, ls), default=0))]) for s, ls in pages]


def line_starts(pages):
    return [(s, [[ws[0] for ws in ls if ws]]) for s, ls in pages]


def patterns(pages, size, deals, rng):
    """For each deal of the pages into halves: what is left of the pairs in each half, joined and look-alike pairs out. No thinning."""
    out, old = [], S.SIZE
    S.SIZE = size
    try:
        for _ in range(deals):
            order = []
            for style in sorted({s for s, _ in pages}):
                mine = [p for p in pages if p[0] == style]
                order += [mine[i] for i in rng.permutation(len(mine))]              # ready() deals them in turn to the two halves
            d = joined.ready(order)
            keep = d["far"] & ~d["joined"]
            out.append([joined.left(*joined.tables(h, d), d, keep) for h in d["halves"]])
    finally:
        S.SIZE = old
    return out


def boiled(A, k):
    u, s, v = np.linalg.svd(A, full_matrices=False)
    return (u[:, :k] * s[:k]) @ v[:k]


def order_left(pages, rng, draws=10):
    d = joined.ready(pages)
    most = min(map(len, d["halves"]))
    if most < LEAST:
        return None
    keep, got = d["far"] & ~d["joined"], []
    for _ in range(draws):
        got.append(joined.alike(*(joined.left(*joined.tables(h[rng.choice(len(h), min(LEVEL, most), replace=False)], d), d, keep) for h in d["halves"])))
    return float(np.mean(got))


def bursts(pages, draws=8):
    spell = {w: tuple(T.spell(w)) for _, ls in pages for ws in ls for w in ws}

    def top(pages):
        words, turn, halves = Counter(w for _, ls in pages for ws in ls for w in ws), Counter(), ([], [])
        for s, ls in pages:
            halves[turn[s] % 2].append(ls)
            turn[s] += 1
        out = []
        for a in (0, 1):
            seen = Counter(p for ls in halves[1 - a] for ws in ls for p in zip(ws, ws[1:]))
            left, right, n, means = Counter(), Counter(), seen.total(), []
            for (x, y), c in seen.items():
                left[x] += c
                right[y] += c
            for ls in halves[a]:
                q = [0.0 if "?" in (x, y) or x + y in words or S.one_apart(spell[x], spell[y]) else math.log((seen[x, y] + .3) / (left[x] * right[y] / n + .3))
                     for ws in ls for x, y in zip(ws, ws[1:])]
                if len(q) >= WINDOW:
                    means += list(np.convolve(q, np.ones(WINDOW) / WINDOW, "valid"))
            means = np.sort(means)
            out.append(means[-(len(means) // 20):].mean())
        return float(np.mean(out))
    rng, other = random.Random(SEED), []
    for _ in range(draws):
        new = []
        for s, ls in pages:
            flat = [w for ws in ls for w in ws]
            rng.shuffle(flat)
            it = iter(flat)
            new.append((s, [[next(it) for _ in ws] for ws in ls]))
        other.append(top(new))
    return top(pages) - float(np.mean(other))


def saved(streams, most=3):
    halves, bits, n = (streams[0::2], streams[1::2]), 0.0, 0
    for u in (0, 1):
        seen = defaultdict(lambda: [0, 0])
        for b in halves[1 - u]:
            for i in range(len(b)):
                for k in range(min(i, most) + 1):
                    seen[b[i - k:i]][b[i]] += 1
        for b in halves[u]:
            ones = sum(b)
            for i in range(most, len(b)):
                base = p = (ones - b[i] + 1) / (len(b) + 1)                         # the page's own taste
                for k in range(1, most + 1):
                    c, short = seen.get(b[i - k:i]), seen.get(b[i - k + 1:i])
                    if c:
                        r = (short[1] + 1) / (sum(short) + 2)
                        q = (c[1] + 2 * r) / (sum(c) + 2)
                        o = math.log(p / (1 - p)) + math.log(q / (1 - q)) - math.log(r / (1 - r))
                        p = 1 / (1 + math.exp(-o))
                bits += math.log2((p if b[i] else 1 - p) / (base if b[i] else 1 - base))
                n += 1
    return bits / max(1, n)


def k_or_t(pages, draws=30):
    streams = []
    for _, ls in pages:
        streams.append([(int(next(c for c in w if c in "kt") == "t"), 0 if i == 0 else 1 + min(3, 4 * i // len(ws)))
                        for ws in ls for i, w in enumerate(ws) if "k" in w or "t" in w])
    rng, other = random.Random(SEED), []
    for _ in range(draws):
        new = []
        for q in streams:
            pool = defaultdict(list)
            for b, place in q:
                pool[place].append(b)
            for v in pool.values():
                rng.shuffle(v)
            new.append(tuple(pool[place].pop() for _, place in q))
        other.append(saved(new))
    return saved([tuple(b for b, _ in q) for q in streams]) - float(np.mean(other))


def measures(pages):
    rng = np.random.default_rng(SEED)
    pages = [(s, [ws for ws in ls if ws]) for s, ls in pages]
    pages = [(s, ls) for s, ls in pages if ls]
    out = {"every other": order_left(every_other(pages), rng), "down": order_left(down(pages), rng),
           "line starts": float(np.mean([joined.alike(A, B) for A, B in patterns(line_starts(pages), 100, 8, rng)])),
           "few letters": float(np.mean([joined.alike(boiled(A, 3), boiled(B, 3)) for A, B in patterns(pages, 300, 3, rng)])),
           "bursts": bursts(pages), "k or t": k_or_t(pages)}
    return {k: None if v is None or not math.isfinite(v) else round(v, 5) for k, v in out.items()}      # a path with no pairs on it has no figure
