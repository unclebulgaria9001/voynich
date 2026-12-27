"""Round 17: a recount of the one real wheel run (results/wheel_real.json), written from scratch.

It does not import src/wheel_core.py. It shares the page loader, the name lists, the frozen structure file and the
rule that finds the label lines, so a mistake in those would not show. Own decoy draws, another seed, 1,000 decoy sets
a family and 1,000 order shuffles. A check on the run, not a new test. No label word or sign table is saved or printed.

    python -I src/wheel_recount.py
"""
import json
import re
import sys
import unicodedata
from itertools import combinations
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from loader import glyphs, held_back_leaves, load
from wheel_structure import RESERVED, TARGET_PAGES, TARGETS, target_lines

B, SEED = 1000, 4417
SIGNS = [re.compile("c[tkpf]h|[cs]h|.", re.S), re.compile("c[tkpf]h|[cs]h|i{1,3}[nr]|.", re.S)]


def plain(w):
    s = "".join(c for c in unicodedata.normalize("NFKD", w.lower().replace("ß", "ss")) if c.isalpha() and c.isascii())
    return s.replace("j", "i").replace("v", "u")


def ranks(x):
    x = np.asarray(x, float)
    return np.array([(x < v).sum() + ((x == v).sum() - 1) / 2 for v in x])


def unit(v):
    v = np.asarray(v, float) - np.mean(v)
    s = np.sqrt((v ** 2).sum())
    return v / s if s > 1e-12 else np.zeros_like(v)


def shape(w):
    return tuple(w.index(x) for x in w)


class Wheel:
    """All the name rows for one ring size: every list, start, direction (and first day for weekday lists)."""

    def __init__(self, lists, n):
        self.n, self.rows = n, []
        for name, e in lists.items():
            w = [tuple(plain(x)) if e["normalise"] else tuple(x) for x in e["words"]]
            if e["kind"] == "run":
                if len(w) < n:
                    continue
                w = w[:n]
            elif e["kind"] == "cycle" and len(w) != n:
                continue
            for step in (1, -1):
                for s in range(n):
                    for day in (range(7) if e["kind"] == "week" else (0,)):
                        self.rows.append([w[(day + (step * (p - s)) % n) % len(w)] for p in range(n)])
        self.i, self.j = np.triu_indices(n, 1)
        same = lambda k: np.array([unit([r[a][k] == r[b][k] for a, b in zip(self.i, self.j)]) for r in self.rows])
        self.first, self.last = same(0), same(-1)
        self.size = np.array([unit(ranks([len(x) for x in r])) for r in self.rows])
        ids = {}
        self.pat = np.array([[ids.setdefault(shape(x), len(ids)) for x in r] for r in self.rows])
        self.ids = ids

    def pattern_score(self, u):
        f = unit([u[a][0] == u[b][0] for a, b in zip(self.i, self.j)])
        g = unit([u[a][-1] == u[b][-1] for a, b in zip(self.i, self.j)])
        return float(((self.first @ f + self.last @ g + self.size @ unit(ranks([len(x) for x in u]))) / 3).max())

    def code_score(self, u):
        mine = np.array([self.ids.get(shape(x), -1) for x in u])
        hit = self.pat == mine
        many = hit.sum(1)
        best = 0.0
        if many.max() >= 1:
            best = 1 + max(len(set(u[p])) for p in range(self.n) if hit[:, p].any()) / 1000
        seen = set()
        for r in np.argsort(-many, kind="stable"):
            if many[r] < 2 or many[r] < int(best):
                break
            nodes = [(u[p], self.rows[r][p]) for p in np.nonzero(hit[r])[0]]
            key = tuple(nodes)
            if key in seen:
                continue
            seen.add(key)
            best = max(best, largest(nodes, int(best)))
        return best


def fits(a, b):
    f, g = dict(zip(*a)), dict(zip(a[1], a[0]))
    return all(f.get(s, l) == l and g.get(l, s) == s for s, l in zip(*b))


def largest(nodes, floor):
    """Biggest set of labels one code can explain (same rule as the plan), first of the biggest sets in label order."""
    ok = {(x, y) for x, y in combinations(range(len(nodes)), 2) if fits(nodes[x], nodes[y])}
    for k in range(len(nodes), max(floor, 2) - 1, -1):
        level = [()]
        for x in range(len(nodes)):
            level += [c + (x,) for c in level if len(c) < k and all((y, x) in ok for y in c)]
        full = [c for c in level if len(c) == k]
        if full:
            return k + max(len({s for x in c for s in nodes[x][0]}) for c in full) / 1000
    return 0.0


def score(labels, wheels):
    t1 = t2 = -9.0
    for s, lines in labels.items():
        w = wheels[len(lines)]
        for joined in ([True, False] if max(map(len, lines)) > 1 else [True]):
            for rx in SIGNS:
                u = [tuple(x for q in (l if joined else l[:1]) for x in rx.findall(q)) for l in lines]
                t1, t2 = max(t1, w.code_score(u)), max(t2, w.pattern_score(u))
    return t1, t2


def judge(real, null):
    null = np.array(null)
    n = len(null)
    each = [(1 + (null[:, k] >= real[k] - 1e-9).sum()) / (n + 1) for k in (0, 1)]
    theirs = np.array([min((null[:, k] >= r[k] - 1e-9).sum() / n for k in (0, 1)) for r in null])
    return each, (1 + (theirs <= min(each) + 1e-9).sum()) / (n + 1)


def main():
    pages = load()
    assert not {p.leaf for p in pages} & set(held_back_leaves())
    by = {p.name: p for p in pages}
    lists = json.loads((ROOT / "data/wheels/lists.json").read_text(encoding="utf-8"))
    size = lambda l: sum(len(glyphs(w)) for w in l)
    pool = [list(l.words) for p in pages if p.name not in set(TARGET_PAGES) | set(RESERVED)
            for l in p.lines if l.kind[:1] == "L" and l.words]
    out = {"what": "recount of the round 17 wheel run, separate code", "decoy sets": B, "order shuffles": B, "seed": SEED,
           "decoy pool lines": len(pool)}
    for fam in "AC":
        rng = np.random.default_rng([SEED, ord(fam)])
        labels = {k: [list(l.words) for l in target_lines(by[t["page"]], t)] for k, t in TARGETS.items() if k[0] == fam}
        wheels = {len(v): None for v in labels.values()}
        wheels = {n: Wheel(lists["family_" + fam], n) for n in wheels}
        real = score(labels, wheels)

        def choices(l):
            for near in (0, 1):
                c = [q for q in pool if len(q) == len(l) and abs(size(q) - size(l)) <= near]
                if len(c) >= 3:
                    return c
            for near in (0, 1):
                c = [q for q in pool if abs(size(q) - size(l)) <= near]
                if len(c) >= 3:
                    return c
            return sorted(pool, key=lambda q: abs(size(q) - size(l)))[:10]
        opts = {k: [choices(l) for l in v] for k, v in labels.items()}
        null = [score({k: [c[rng.integers(len(c))] for c in v] for k, v in opts.items()}, wheels) for _ in range(B)]
        mix = [score({k: [v[i] for i in rng.permutation(len(v))] for k, v in labels.items()}, wheels) for _ in range(B)]
        each, p = judge(real, null)
        out[fam] = {"code score": real[0], "pattern score": real[1], "p code": float(each[0]), "p pattern": float(each[1]),
                    "family p": float(p), "order check p": float(judge(real, mix)[1]),
                    "name rows": {n: len(w.rows) for n, w in wheels.items()}}
        print(fam, json.dumps(out[fam]), flush=True)
    (ROOT / "results/wheel_recount.json").write_text(json.dumps(out, indent=1), encoding="utf-8")


main()
