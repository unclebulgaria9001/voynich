"""Can a hidden book be read by laying its cloud of words over the cloud of a book we can read? Books in known languages only.

    python -I src/word_match.py       # -> results/word_match/proof.jsonl

The words of the hidden book are replaced by numbers, so nothing of their spelling is used. Two things are compared:
    the weights   how each word behaves (word_weights.weigh, the sides that need no spelling, line or label)
    the company   which words stand next to which, inside a line
The matching is a quadratic assignment (the FAQ method of Vogelstein and others, 2015, https://doi.org/10.1371/journal.pone.0121002,
written out here with NumPy). It starts from the weights, then improves the company. Right means: the hidden word was given itself.
A shuffled book, with the same words in a random order inside each page, shows what the weights alone and luck give.
"""
import json
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import small_language as sl  # noqa: E402
import word_roles as wr  # noqa: E402
import word_weights as ww  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "results/word_match"


def cloud(pages, size):
    """(words, weights, company): the `size` commonest words of a book."""
    n = Counter(w for *_, ls in pages for _, _, ws in ls for w in ws)
    words = [w for w, _ in n.most_common(size)]
    at, W = {w: i for i, w in enumerate(words)}, ww.weigh(pages)
    X = np.array([[W[w][s] for s in wr.SIDES] for w in words])
    C = np.zeros((size, size))
    for *_, ls in pages:
        for label, _, ws in ls:
            if not label:
                for a, b in zip(ws, ws[1:]):
                    if a in at and b in at:
                        C[at[a], at[b]] += 1
    chance = C.sum(1, keepdims=True) @ C.sum(0, keepdims=True) / C.sum()
    G = np.sign(C - chance) * np.sqrt(np.abs(C - chance) ** 2 / (chance + 1))            # how far each pair is from chance
    return words, X, np.clip(G, -4, 4)


def assign(cost):
    """The cheapest one-to-one assignment, row by row (the Hungarian method, shortest paths)."""
    n = len(cost)
    u, v, owner, way = np.zeros(n + 1), np.zeros(n + 1), np.zeros(n + 1, int), np.zeros(n + 1, int)
    for i in range(1, n + 1):
        owner[0], j0 = i, 0
        least, used = np.full(n + 1, np.inf), np.zeros(n + 1, bool)
        while True:
            used[j0] = True
            i0 = owner[j0]
            cur = cost[i0 - 1] - u[i0] - v[1:]
            better = ~used[1:] & (cur < least[1:])
            least[1:][better], way[1:][better] = cur[better], j0
            free = np.where(used, np.inf, least)
            free[0] = np.inf
            j1 = int(free.argmin())
            d = free[j1]
            u[owner[used]] += d
            v[used] -= d
            least[~used] -= d
            j0 = j1
            if owner[j0] == 0:
                break
        while j0:
            owner[j0], j0 = owner[way[j0]], way[j0]
    out = np.zeros(n, int)
    out[owner[1:] - 1] = np.arange(n)
    return out


def faq(A, B, P, steps=40):
    """Climb from the soft matching P towards the one whose company fits best."""
    n = len(P)
    for _ in range(steps):
        G = A @ P @ B.T + A.T @ P @ B
        Q = np.zeros((n, n))
        Q[np.arange(n), assign(-G)] = 1
        R = Q - P
        a = float((A.T @ R @ B * R).sum())
        c = float((G * R).sum())
        t = 1.0 if a >= 0 else min(1.0, -c / (2 * a))                                    # best step along the line
        P = P + t * R
        if abs(t * c + t * t * a) < 1e-4 * abs(float((A @ P * (P @ B)).sum())):
            break
    got = assign(-P)
    return got, float((A * B[np.ix_(got, got)]).sum())


def match(a, b):
    """The place in b given to each word of a, and how well the company fits (1 is a perfect copy)."""
    (_, X, A), (_, Y, B) = a, b
    s = np.vstack([X, Y]).std(0) + 1e-9
    D = (((X[:, None] - Y[None]) / s) ** 2).sum(-1)
    P = np.exp(-D)
    for _ in range(200):
        P /= P.sum(1, keepdims=True)
        P /= P.sum(0, keepdims=True)
    first = assign(D)
    got, fit = max((faq(A, B, start) for start in (P, .5 * P + .5 / len(P))), key=lambda x: x[1])
    return first, got, float(fit / np.sqrt((A ** 2).sum() * (B ** 2).sum()))


def shuffled(pages, seed):
    rng, out = random.Random(seed), []
    for a, b, c, ls in pages:
        flat = [w for *_, ws in ls for w in ws]
        rng.shuffle(flat)
        it = iter(flat)
        out.append((a, b, c, [(l, o, [next(it) for _ in ws]) for l, o, ws in ls]))
    return out


def right(a, b, got, top=None):
    """Of the hidden words that the other book has too: how many were given themselves."""
    has = {w: i for i, w in enumerate(b[0])}
    both = [(i, has[w]) for i, w in enumerate(a[0][:top]) if w in has]
    return sum(int(got[i]) == j for i, j in both), len(both)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    need = sum(n for *_, ls in wr.shapes() for *_, n in ls)
    part = {}

    def book(name, k):
        if (name, k) not in part:
            part[name, k] = wr.poured(sl.words_of(name)[k * need:(k + 1) * need])
        return part[name, k]
    it, de, fr, en, pl, ce = "italian_1568_plants_mattioli", "german_1611_plants_mattioli", "french_1557_plants_dodoens", "english_1633_plants_gerard", "latin_0077_plants_pliny", "latin_0030_medicine_celsus"
    pairs = [((n, 0), (n, 1), "same book, another part") for n in (it, de, fr, en, pl)] + [((ce, 0), (pl, 1), "same language, another book")]
    with (OUT / "proof.jsonl").open("w", encoding="utf-8", newline="") as f:
        for size in (100, 300):
            for x, y, how in pairs:
                a, b = cloud(book(*x), size), cloud(book(*y), size)
                w, g, fit = match(a, b)
                z = cloud(shuffled(book(*x), 1), size)
                _, g0, fit0 = match(z, b)
                row = {"hidden": x[0], "open": y[0], "how": how, "words": size, "in both": right(a, b, g)[1], "right by weights alone": right(a, b, w)[0], "right by weights and company": right(a, b, g)[0],
                       "right when shuffled": right(z, b, g0)[0], "fit": round(fit, 3), "fit when shuffled": round(fit0, 3)}
                f.write(json.dumps(row) + chr(10))
                f.flush()
                print(row, flush=True)


if __name__ == "__main__":
    main()
