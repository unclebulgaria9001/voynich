"""Round 43: is a row a recipe? Is the jar's word built from its plant words, or does the passage name them all? The measures.
Nothing here reads a page.

A row is one stretch of label lines on a recipe page (the rule of RECIPE-PLAN.md). Only rows with a jar word and a plant word count,
on pages with two such rows or more. Chance: the jar words are dealt again among the rows of their own page.

    SHARE   the jar word and the plant words of its row hold the same pieces: runs of two or three signs, first sign, last sign.
            Rare pieces count more.
    BUILD   the jar word can be put together from its row's plant words, in one of four ways: first signs in order, last signs
            in order, first two signs in order, or the front of one plant word and the back of another.
    COUNT   the more plant words in the row, the longer the jar word.
    RECIPE  the passage beside a row holds nearly all of the row's words, plants and jar, in one of the nine forms of Round 37. A few
            full rows count for more than many rows with one word each. Chance: the rows are dealt again to the passages of their page.
            As in Round 37, lines that start within 25 words of the labels are left out.
    JOIN    one small word, or one word beginning or ending, comes more often in the passages of rows with more plants, as "and" would
            between things on a list. The best of about 60 candidates counts, and chance gets the same choice. No name is needed.
    AMOUNT  as in "1 root 3 leaves": places where one of the 12 most used words of the passages stands just before a word used once or
            twice in them come more often where the row has more plants. No name and no number is needed.
"""
import math
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402
from recipe_core import page_from_lines  # noqa: E402
import round37_core as r37  # noqa: E402
from round37_core import SEALED, holm, p_of, signs, whole  # noqa: E402

SEED, SHUFFLES, ALPHA = 20261243, 20000, .05
TESTS = {"SHARE": "the jar word and its row's plant words share pieces", "BUILD": "the jar word can be built from its row's plant words",
         "COUNT": "more plant words in the row, a longer jar word",
         "RECIPE": "the passage holds nearly all words of its row",
         "JOIN": "a joining word grows with the number of plants",
         "AMOUNT": "a common word before a rare word, once for each plant"}
WAYS = ("first signs in order", "last signs in order", "first two signs in order", "front of one, back of another")


def rows(pages):
    """[(page name, [jar words], [plant words in order])] for pages with at least two full rows."""
    out = []
    for p in pages:
        if p.section != "pharmaceutical" or p.leaf in SEALED:
            continue
        lines = [(l.kind, [w for w in map(signs, l.words) if whole(w)] if l.kind[0] == "L" else l.words, l.starts_paragraph, l.ends_paragraph)
                 for l in p.lines]
        here = [(p.name, [w for w, k in g.labels if k == "Lc"], [w for w, k in g.labels if k == "Lf"]) for g in page_from_lines(p.name, lines).groups]
        here = [r for r in here if r[1] and r[2]]
        if len(here) > 1:
            out += here
    return out


def pieces(w):
    return {w[a:a + n] for n in (2, 3) for a in range(len(w) - n + 1)} | {"^" + w[0], w[-1] + "$"}


def in_order(word, line):
    """How much of the word can be picked from the line without going back (longest common order), as a share of the word."""
    best = [0] * (len(line) + 1)
    for a in word:
        last = 0
        for k, b in enumerate(line, 1):
            last, best[k] = best[k], last + 1 if a == b else max(best[k], best[k - 1])
    return best[-1] / len(word)


def front_back(word, plants):
    """The largest share of the word made of the front of one plant word and the back of another, two signs or more each."""
    front = [max((n for n in range(2, len(word) + 1) if p[:n] == word[:n]), default=0) for p in plants]
    back = [max((n for n in range(2, len(word) + 1) if p[-n:] == word[-n:]), default=0) for p in plants]
    if len(plants) == 1:
        return max(front[0], back[0]) / len(word)
    return min(1., max(f + b for i, f in enumerate(front) for j, b in enumerate(back) if i != j) / len(word))


def grids(rs):
    """{test: jar words of row a (down) against the plant words of row b (across)}."""
    n = len(rs)
    held = [set().union(*map(pieces, plants)) for _, _, plants in rs]
    seen = Counter(x for _, jars, plants in rs for w in jars + plants for x in pieces(w))
    total = sum(len(j) + len(p) for _, j, p in rs)
    weigh = {x: math.log((total + 1) / c) for x, c in seen.items()}
    share, build, count = np.zeros((n, n)), np.zeros((4, n, n)), np.zeros((n, n))
    for a, (_, jars, _) in enumerate(rs):
        for b, (_, _, plants) in enumerate(rs):
            firsts, lasts, twos = "".join(p[0] for p in plants), "".join(p[-1] for p in plants), "".join(p[:2] for p in plants)
            for w in jars:
                own = pieces(w)
                share[a, b] += sum(weigh[x] for x in own & held[b]) / sum(weigh[x] for x in own) / len(jars)
                build[:, a, b] += np.array([in_order(w, firsts), in_order(w, lasts), in_order(w, twos), front_back(w, plants)]) / len(jars)
    page = np.array([r[0] for r in rs])
    for k in range(4):                                    # what a row's plant words catch of the jar words of other pages is taken off
        build[k] -= np.array([build[k][page != page[b], b].mean() if (page != page[b]).any() else 0. for b in range(n)])
        build[k] /= max(build[k].std(), 1e-9)
    size = np.array([np.mean([len(w) for w in jars]) for _, jars, _ in rs])
    many = np.log([len(plants) for _, _, plants in rs])
    size, many = ((v - v.mean()) / max(v.std(), 1e-9) for v in (size, many))
    return {"SHARE": share, "BUILD": build.max(0), "COUNT": np.outer(size, many)}, build


def deal(page, n, rng):
    """n ways to deal the rows again inside their own page."""
    dealt = np.empty((n, len(page)), int)
    for p in dict.fromkeys(page.tolist()):
        g = np.flatnonzero(page == p)
        dealt[:, g] = g[rng.random((n, len(g))).argsort(1)]
    return dealt


def recipe(pages, n, rng):
    """RECIPE, with the rows, passages and forms of Round 37."""
    rs = r37.rows(r37.Book(pages))
    many = Counter(r[0] for r in rs)
    if sum(c > 1 for c in many.values()) < 3:
        return dict(cases=0, size=0., p=1.)
    texts, page = [r37.Text(r[2]) for r in rs], np.array([r[0] for r in rs])
    grid = np.zeros((len(rs), len(rs)))
    labels = [(a, x[0]) for a, r in enumerate(rs) for x in r[1]]
    s, own = r37.score([[t.forms(w) for t in texts] for _, w in labels]), np.array([a for a, _ in labels])
    s = s - np.array([s[page[own] != page[t], t].mean() for t in range(len(rs))])         # long passages gain nothing
    for a in range(len(rs)):
        grid[a] = np.maximum(s[own == a].mean(0), 0) ** 2 * (own == a).sum() ** .5        # full rows count most, longer rows more
    use = np.flatnonzero([many[p] > 1 for p in page])
    seen, null = grid[use, use].mean(), grid[deal(page, n, rng)[:, use], use[None, :]].mean(1)
    return dict(cases=len(use), size=round(float(seen - null.mean()), 4), p=p_of(seen, null))


def passages(pages):
    """[(page name, number of plant words, [words of the whole passage])] for pages with two such rows or more."""
    out = []
    for p in pages:
        if p.section != "pharmaceutical" or p.leaf in SEALED:
            continue
        lines = [(l.kind, list(map(signs, l.words)), l.starts_paragraph, l.ends_paragraph) for l in p.lines]
        here = [(p.name, sum(k == "Lf" for _, k in g.labels), [w for para in g.paras for w in para]) for g in page_from_lines(p.name, lines).groups]
        here = [r for r in here if r[1] and r[2]]
        if len(here) > 1:
            out += here
    return out


def candidates(w):
    return ("word", w), ("first", w[:1]), ("first two", w[:2] if len(w) > 2 else ""), ("last", w[-1:])


def join(pages, n, rng):
    """JOIN and AMOUNT."""
    rs = passages(pages)
    if len(rs) < 8:
        return (dict(cases=len(rs), size=0., p=1.),) * 2
    page, plants = np.array([r[0] for r in rs]), np.array([r[1] for r in rs], float)
    counts, total = [Counter(c for w in words for c in candidates(w) if c[1]) for _, _, words in rs], Counter()
    for c in counts:
        total.update(c)
    word = Counter(w for r in rs for w in r[2])
    usual = {w for w, _ in sorted(word.items(), key=lambda k: (-k[1], k[0]))[:12]}
    for c, (_, _, words) in zip(counts, rs):
        c["amount"] = sum(a in usual and word[b] < 3 for a, b in zip(words, words[1:]))
    pick = [k for kind, m in (("word", 30), ("first", 10), ("first two", 15), ("last", 8))
            for k, v in sorted(((k, v) for k, v in total.items() if k[0] == kind), key=lambda x: (-x[1], x[0]))[:m] if v >= 10]
    long = np.array([len(r[2]) for r in rs], float)
    x = np.array([[c[k] for k in pick + ["amount"]] for c in counts], float)
    x -= np.outer(long, x.sum(0) / long.sum())            # more than the length of the passage gives
    for p in set(page.tolist()):                          # only differences inside one page count
        x[page == p] -= x[page == p].mean(0)
        plants[page == p] -= plants[page == p].mean()
    x /= np.maximum(np.sqrt((x ** 2).sum(0)), 1e-9)
    y = plants / max(np.sqrt((plants ** 2).sum()), 1e-9)
    fit, luck = y @ x, y[deal(page, n, rng)] @ x
    one = dict(cases=len(rs), size=round(float(fit[-1] - luck[:, -1].mean()), 4), p=p_of(fit[-1], luck[:, -1]))
    fit, luck = fit[:-1], luck[:, :-1].max(1)
    return dict(cases=len(rs), size=round(float(fit.max() - luck.mean()), 4), p=p_of(fit.max(), luck), kind=pick[int(fit.argmax())][0], tried=len(pick)), one


def measure(pages, shuffles=SHUFFLES, seed=SEED):
    rs = rows(pages)
    if len(rs) < 4:
        return {t: dict(cases=len(rs), size=0., p=1.) for t in TESTS}
    page, rng = np.array([r[0] for r in rs]), np.random.default_rng(seed)
    dealt = deal(page, shuffles, rng)
    at, (table, ways), out = np.arange(len(rs)), grids(rs), {}
    for t, m in table.items():
        seen, null = m[at, at].mean(), m[dealt, at[None, :]].mean(1)
        out[t] = dict(cases=len(rs), size=round(float(seen - null.mean()), 4), p=p_of(seen, null))
    out["BUILD"]["ways"] = {w: round(float(m[at, at].mean() - m[dealt, at[None, :]].mean()), 3) for w, m in zip(WAYS, ways)}
    out["RECIPE"] = recipe(pages, shuffles, rng)
    out["JOIN"], out["AMOUNT"] = join(pages, shuffles, rng)
    return out


def judge(got, marks):
    after, out = holm({t: got[t]["p"] for t in TESTS}), {}
    for t in TESTS:
        g, m = got[t], marks[t]
        if g["cases"] < m["cases"]:
            word = "cannot tell"
        elif after[t] <= ALPHA and g["size"] >= m["size"]:
            word = "lead"
        elif g["p"] > ALPHA and m["nothing"]:
            word = "nothing"
        else:
            word = "cannot tell"
        out[t] = dict(verdict=word, p_after_correction=round(after[t], 5), p=round(g["p"], 5), size=g["size"], cases=g["cases"])
    return out
