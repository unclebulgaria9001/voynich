"""Round 36, the message finder: how a book looks. NOT used to decide about a message.

surface()  the simple counts of src/round36_check.py, written again here: the baseline the finder has to beat.
habits()   fourteen habits, only used to say "this book is outside what the finder was trained on".
"""
from collections import Counter

import numpy as np

import round36_dress as D
import round36_finder_text as T

SIGN_LIST = ("a", "o", "e", "y", "d", "l", "r", "s", "i", "n", "m", "q", "k", "t", "p", "ch", "sh", "ckh", "cth")


def surface(book):
    words = [w for p in book for x in p for w in x]
    n, count = len(words), Counter(words)
    sp = {w: T.spell(w) for w in count}
    lens = np.array([len(sp[w]) for w in words])
    out = {f"length {k}": float((lens == k).mean()) for k in range(1, 9)} | {"length mean": lens.mean(), "length sd": lens.std()}
    s = Counter()
    for w, c in count.items():
        for x in sp[w]:
            s[x] += c
    out |= {f"sign {x}": s[x] / sum(s.values()) for x in SIGN_LIST}
    top, K = [c for _w, c in count.most_common(300)], len(count)
    out |= {"different words": K / n, "seen once": sum(c == 1 for c in count.values()) / K, "seen twice": sum(c == 2 for c in count.values()) / K,
            "seen 3 to 10": sum(3 <= c <= 10 for c in count.values()) / K, "top word": top[0] / n, "top 10": sum(top[:10]) / n,
            "top 50": sum(top[:50]) / n, "top 300": sum(top) / n}
    out |= {f"different in first {k}": len(set(words[:k])) / k for k in (1000, 5000, 15000)}
    seen, again = {}, Counter()
    for i, w in enumerate(words):
        if w in seen:
            for k in (1, 10, 60, 300):
                again[k] += i - seen[w] <= k
        seen[w] = i
    return {k: float(v) for k, v in (out | {f"again within {k}": again[k] / n for k in (1, 10, 60, 300)}).items()}


def habits(pages, book):
    flat = [w for p in book for x in p for w in x]
    n, count = len(flat), Counter(flat)
    sp = {w: T.spell(w) for w in count}
    lens = np.array([len(sp[w]) for w in flat])
    firsts = [(sp[x[0]][0], s[2]) for p, q in zip(pages, book) for s, x in zip(p["lines"], q)]
    out = {"different words": len(count) / n, "words seen once": sum(c == 1 for c in count.values()) / len(count),
           "word length": lens.mean(), "spread of word length": lens.std(),
           "same word twice running": np.mean([a == b for a, b in zip(flat, flat[1:])]),
           "line starts with d, s or y": np.mean([f in ("d", "s", "y") for f, s in firsts if not s]),
           "paragraph starts with a tall sign": np.mean([f in D.TALL for f, s in firsts if s] or [0]),
           "line ends in m": np.mean([sp[x[-1]][-1] == "m" for p in book for x in p])}
    V = D.WordList(set(sp.values()))
    near = {g: V.one_away(g) for g in V.words}
    G = [sp[w] for w in flat]
    out["near copies of the last ten words"] = np.mean([any(b in near[a] for b in G[max(0, i - 10):i]) for i, a in enumerate(G)])
    hit = tot = 0
    for p in book:
        before = set()
        for x in p:
            for w in x:
                g = sp[w]
                hit += bool(before & near[g]) or g in before
                tot += 1
                before.add(g)
    out["look-alike earlier on the page"] = hit / tot
    line, above = [], []
    for p in book:
        f = [sp[x[0]][0] for x in p]
        line += f[1:]
        above += f[:-1]
    a, b = Counter(line), Counter(above)
    out["line avoids the sign above"] = sum(x == y for x, y in zip(line, above)) / max(1e-9, sum(a[k] * b[k] for k in a) / max(1, len(line)))
    for name, yes, no in (("page spelling, k or t", "t", "k"), ("page spelling, ch or sh", "sh", "ch")):
        y = np.array([sum(sp[w].count(yes) for x in p for w in x) for p in book])
        m = y + np.array([sum(sp[w].count(no) for x in p for w in x) for p in book])
        r = y.sum() / max(1, m.sum())
        out[name] = ((y - m * r) ** 2).sum() / max(1e-9, (m * r * (1 - r)).sum())
    pair, last, first, N = Counter(), Counter(), Counter(), 0
    for p in book:
        for x in p:
            for u, w in zip(x[1:-1], x[2:-1]):
                k = sp[u][-1], sp[w][0]
                pair[k] += 1
                last[k[0]] += 1
                first[k[1]] += 1
                N += 1
    out["link between neighbours"] = sum(c / N * np.log2(c * N / (last[a] * first[b])) for (a, b), c in pair.items())
    return {k: float(v) for k, v in out.items()}
