"""Round 54, a method that failed its trial and was never run on the book (ROUND54-STOPPED.md): do words that also stand joined in the book sit closer together than their signs, words, page and place explain?

    score(lines) -> figures      lines: [(leaf, page, [words], [width of the space after each word but the last, or None])], "?" is a gap

Each space with a measured width is one row. The width is explained first by everything plain: the page, the place in the line, the word
before, the word after, and the last sign with the next first sign. With more=True also how much the writer likes to put the two words together, and how often
the two signs on each side stand together inside words. What is left is set against two marks:
    joined   the two words written together are also a word of the book          `ab cd` and `abcd`
    turned   only the two words in the other order are                           `ab cd` and `cdab`
"turned" is the control: the same sort of words, and no split word can make it.
All figures are in small-letter heights. Below zero is closer together. The error is worked out by leaving leaves out.
"""
import math
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round36_finder_text as T  # noqa: E402

SEED, OFTEN, CAP, RIDGE = 20261254, 8, (0.0, 3.5), .5


def spaces(lines, more=False):
    count = Counter(w for _, _, ws, _ in lines for w in ws if w != "?")
    sign = {w: tuple(T.spell(w)) for w in count}
    group = lambda w, i: w if count[w] >= OFTEN else ("rare", sign[w][i], min(len(sign[w]), 7))  # noqa: E731
    pair, first, second, inside = Counter(), Counter(), Counter(), Counter()
    for _, _, ws, _ in lines:
        for x, y in zip(ws, ws[1:]):
            if "?" not in (x, y):
                pair[x, y] += 1
                first[x] += 1
                second[y] += 1
    for w, c in count.items():
        for i in range(1, len(sign[w])):
            inside[sign[w][max(0, i - 2):i], sign[w][i:i + 2]] += c
    total = sum(pair.values())
    liked = lambda x, y: round(max(-2, min(6, 2 * math.log2((pair[x, y] + 1) / (first[x] * second[y] / total + 1)))))  # noqa: E731
    shape = lambda x, y: min(12, round(math.log2(1 + inside[sign[x][-2:], sign[y][:2]])))  # noqa: E731
    out = []
    for leaf, page, ws, gaps in lines:
        n = len(ws) - 1
        for j, g in enumerate(gaps):
            x, y = ws[j], ws[j + 1]
            if g is None or "?" in (x, y):
                continue
            place = "last" if j == n - 1 else "last but one" if j == n - 2 else "first" if j == 0 else "middle"
            joined = x + y in count
            out.append((leaf, min(max(g, CAP[0]), CAP[1]), joined, y + x in count and not joined and x != y,
                        (page, place, group(x, -1), group(y, 0), (sign[x][-1], sign[y][0])) + ((liked(x, y), shape(x, y)) if more else ())))
    return out


def plain(rows):
    """One column of 0 and 1 for each page, place, word and pair of signs."""
    cols, at = {}, []
    for r in rows:
        at.append([cols.setdefault((i, v), len(cols)) for i, v in enumerate(r[4])])
    X = np.zeros((len(rows), len(cols)), np.float32)
    X[np.arange(len(rows))[:, None], np.array(at)] = 1
    return X


def score(lines, more=False):
    rows = spaces(lines, more)
    if len(rows) < 1000:
        return {"spaces": len(rows)}
    leaf = np.unique([r[0] for r in rows], return_inverse=True)[1]
    Z = np.array([[r[1], r[2], r[3]] for r in rows], float)
    raw = [float(Z[Z[:, k] == 1, 0].mean() - Z[(Z[:, 1] + Z[:, 2]) == 0, 0].mean()) for k in (1, 2)]
    X, M = plain(rows), Z - Z.mean(0)
    XX = (X.T @ X).astype(float)
    left = M - X @ np.linalg.solve(XX + RIDGE * np.eye(len(XX)), X.T.astype(float) @ M)
    y, D = left[:, 0], left[:, 1:]
    B = np.linalg.inv(D.T @ D)
    b = B @ D.T @ y
    e = y - D @ b
    s = np.zeros((leaf.max() + 1, 2))
    np.add.at(s, leaf, D * e[:, None])
    se = np.sqrt(np.diag(B @ (s.T @ s) @ B))
    f = lambda v: round(float(v), 4)  # noqa: E731
    return {"spaces": len(rows), "joined, spaces": int(Z[:, 1].sum()), "turned, spaces": int(Z[:, 2].sum()), "joined, as measured": f(raw[0]), "turned, as measured": f(raw[1]),
            "joined": f(b[0]), "joined, error": f(se[0]), "turned": f(b[1]), "turned, error": f(se[1])}
