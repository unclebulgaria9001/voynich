"""FLAIR-PLAN.md family 2: what 17 ring signs and columns of 34, 9 and 6 single signs can show. MADE-UP signs only.

The only facts taken from the real pages are structure: the ring has 17 places (one shape comes twice), the columns
have 34, 9 and 6 signs, and folio 66 recto has lines of about the lengths the loader gives. No real column is read.

    python -I src/flair_power2.py
"""
import json
import sys
from math import comb
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, load
from sheet_plant import FieldMaker, word_lists

OUT = ROOT / "results" / "flair_power2.json"
SEED = 27122026
RING = list(range(16))
RING.insert(11, 3)            # 17 places, 16 shapes: the shape in place 4 comes again in place 12 (as typed)
PLACES = {}
for pos, shape in enumerate(RING):
    PLACES.setdefault(shape, []).append(pos)


def ring_gap(a, b):
    """Smallest distance round the ring between two shapes; None if either is not a ring shape."""
    if a not in PLACES or b not in PLACES:
        return None
    return min(min((x - y) % 17, (y - x) % 17) for x in PLACES[a] for y in PLACES[b])


def steps(col):
    return sum(ring_gap(a, b) == 1 for a, b in zip(col, col[1:]))


def fake_column(n, q, cover, rng):
    """n signs. With chance q the next sign is a ring neighbour of the last; else a fresh draw (ring with chance cover)."""
    col = []
    for i in range(n):
        if col and col[-1] in PLACES and rng.random() < q:
            pos = rng.choice(PLACES[col[-1]])
            col.append(RING[(pos + rng.choice([-1, 1])) % 17])
        elif rng.random() < cover:
            col.append(int(rng.integers(0, 16)))
        else:
            col.append(100 + int(rng.integers(0, 6)))          # a shape that is not on the ring
    return col


def order_power(n, q, cover, lost, rng, reps=400, shuffles=499):
    hits05 = hits01 = 0
    for _ in range(reps):
        col = fake_column(n, q, cover, rng)
        col = [c if rng.random() >= lost else -1 - i for i, c in enumerate(col)]   # lookers disagree: sign unusable
        obs = steps(col)
        arr = np.array(col)
        ge = sum(steps(list(rng.permutation(arr))) >= obs for _ in range(shuffles))
        p = (1 + ge) / (1 + shuffles)
        hits05 += p <= 0.05
        hits01 += p <= 0.01
    return hits05 / reps, hits01 / reps


def binom_tail(n, k, r):
    return sum(comb(n, j) * r ** j * (1 - r) ** (n - j) for j in range(k, n + 1))


def map_power(n, f, rng, reps=400, shuffles=499):
    """Column sign -> the line's first sign by a fixed table, obeyed by a share f of lines."""
    pc = np.array([1 / (i + 2) for i in range(14)])
    pc /= pc.sum()
    pf = np.array([1 / (i + 1.5) for i in range(10)])
    pf /= pf.sum()

    def purity(c, s):
        return sum(np.bincount(s[c == v]).max() for v in np.unique(c))
    h05 = h01 = 0
    for _ in range(reps):
        table = rng.choice(10, size=14, p=pf)
        c = rng.choice(14, size=n, p=pc)
        s = rng.choice(10, size=n, p=pf)
        obey = rng.random(n) < f
        s[obey] = table[c[obey]]
        obs = purity(c, s)
        ge = sum(purity(rng.permutation(c), s) >= obs for _ in range(shuffles))
        p = (1 + ge) / (1 + shuffles)
        h05 += p <= 0.05
        h01 += p <= 0.01
    return h05 / reps, h01 / reps


def line_power(kind, strength, rng, lens, lists, order, reps=200, shuffles=299):
    """Folio 66 recto's lines as made-up style B lines; each line has a made-up column sign (14 kinds).
    kind 'disc': the 20 common signs are turned by the sign's number. kind 'habit': lines with one sign share a habit."""
    words, f = lists
    fm = FieldMaker(words)
    idx = {g: i for i, g in enumerate(order)}
    M = np.zeros((len(words), 63))
    for i, w in enumerate(words):
        M[i, idx.get(w[0], 20)] += 1
        M[i, 21 + idx.get(w[-1], 20)] += 1
        for g in w:
            M[i, 42 + idx.get(g, 20)] += 1
    pc = np.array([1 / (i + 2) for i in range(14)])
    pc /= pc.sum()
    logf = np.log(f)
    n = len(lens)
    h05 = h01 = 0
    for _ in range(reps):
        c = rng.choice(14, size=n, p=pc)
        page = rng.standard_normal(fm.dims())
        fields = rng.standard_normal((14, fm.dims()))
        X = np.zeros((n, 63))
        for i in range(n):
            rho = strength if kind == "habit" else 0.0
            h = np.sqrt(0.4) * page + np.sqrt(0.6 - rho) * rng.standard_normal(fm.dims()) + np.sqrt(rho) * fields[c[i]]
            lp = logf + 0.9 * fm.to_words(h)
            p = np.exp(lp - lp.max())
            x = rng.multinomial(lens[i], p / p.sum()) @ M
            if kind == "disc" and rng.random() < strength:        # strength = share of lines that are turned
                k = (c[i] + 1) % 20
                for off in (0, 21, 42):
                    x[off:off + 20] = np.roll(x[off:off + 20], k)
            X[i] = x
        S = np.concatenate([X[:, o:o + 21] / np.maximum(X[:, o:o + 21].sum(1, keepdims=True), 1) for o in (0, 21, 42)], 1)
        D = S - S.mean(0)
        G = D @ D.T

        def stat(lab):
            same = lab[:, None] == lab[None, :]
            np.fill_diagonal(same, False)
            off = ~np.eye(n, dtype=bool)
            if same.sum() == 0:
                return 0.0
            return G[same].mean() - G[off & ~same].mean()
        obs = stat(c)
        ge = sum(stat(rng.permutation(c)) >= obs for _ in range(shuffles))
        p = (1 + ge) / (1 + shuffles)
        h05 += p <= 0.05
        h01 += p <= 0.01
    return h05 / reps, h01 / reps


def main():
    rng = np.random.default_rng(SEED)
    out = {"what": "made-up signs and lines only; see FLAIR-PLAN.md"}
    out["order test (share of next-door steps q, share of ring shapes, share of signs lost): p<=0.05, p<=0.01"] = {}
    for n in (34, 15, 9, 6):
        for q in (0.0, 0.15, 0.3, 0.5, 1.0):
            for cover, lost in ((0.8, 0.0), (0.8, 0.2)):
                key = f"n={n} q={q} ring share={cover} lost={lost}"
                out[next(k for k in out if k.startswith("order"))][key] = order_power(n, q, cover, lost, rng)
                print(key, out[next(k for k in out if k.startswith("order"))][key], flush=True)
    out["rare ring shapes: chance of k or more among n signs at a rate"] = {
        f"n={n} k={k} rate={r}": round(binom_tail(n, k, r), 4)
        for n, k in ((34, 3), (34, 4), (15, 2), (15, 3)) for r in (0.01, 0.02, 0.05, 0.10, 0.20, 0.41)}
    print(out["rare ring shapes: chance of k or more among n signs at a rate"])
    out["table test (share of lines that obey): p<=0.05, p<=0.01"] = {}
    for n in (34, 15):
        for f in (0.0, 0.3, 0.5, 0.8):
            out["table test (share of lines that obey): p<=0.05, p<=0.01"][f"n={n} f={f}"] = map_power(n, f, rng)
            print("table", n, f, out["table test (share of lines that obey): p<=0.05, p<=0.01"][f"n={n} f={f}"], flush=True)
    page = next(p for p in load() if p.name == "f66r")
    lens = [max(1, len(l.words) - 1) for l in page.lines if l.kind[:1] == "P" and l.words]   # first word left out
    out["f66r paragraph lines"] = len(lens)
    out["f66r words per line, first word left out, median"] = float(np.median(lens))
    lists = word_lists()["B"]
    order = json.loads((ROOT / "data/salt/salt_structure.json").read_text(encoding="utf-8"))["orders"]["B"]["freq"]
    out["line test: p<=0.05, p<=0.01"] = {}
    for kind, strength in (("habit", 0.0), ("disc", 1.0), ("disc", 0.5), ("disc", 0.25), ("habit", 0.4), ("habit", 0.2)):
        out["line test: p<=0.05, p<=0.01"][f"{kind} {strength}"] = line_power(kind, strength, rng, lens, lists, order)
        print("line", kind, strength, out["line test: p<=0.05, p<=0.01"][f"{kind} {strength}"], flush=True)
    for m in (9, 6):
        sub = lens[:m]
        out["line test: p<=0.05, p<=0.01"][f"disc 1.0, only {m} lines"] = line_power("disc", 1.0, rng, sub, lists, order)
        print("line", m, out["line test: p<=0.05, p<=0.01"][f"disc 1.0, only {m} lines"], flush=True)
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
