"""Round 60, the trial: is there order between words TWO apart in a line, and do they fall into two sides that take turns, like vowels and consonants?
Made-up books only; reads no page of the manuscript. src/loader.py and src/book.py are blocked below, so no other module can bring them in.

    python -X utf8 -I src/round60_two_apart.py make tune|fresh K OF     # share K of OF -> results/round60/work_*.jsonl
    python -X utf8 -I src/round60_two_apart.py marks                    # from the no-message books of "tune" -> marks.json (never written over)
    python -X utf8 -I src/round60_two_apart.py table                    # -> table.json

    figures(pages) -> {stream: {measure: figure or None}}      pages: [(style, [words of a line, ...])], "?" is a gap

Streams: the whole word, its first sign, last sign, first two, last two, and how many signs it has. The first and last word of a line are left out.
A pair of words that are the same or one sign apart is never counted. "Chance" is the mean of SHUFFLES shuffles of the words inside each page.
The pages are dealt in turn to two halves, inside each writing style. For each stream its commonest values are used (STREAMS says how many):
    order   order two apart, beyond what order one apart hands on by itself. In each half, for each two values: (times seen two apart - times
            expected) / root(expected + 1), cut at 4 either way. Expected = chance, plus what a chain with no memory would add, worked out from
            that half's own neighbours. The two halves' tables are multiplied place by place, added up, and divided by the number of values.
            About 0 when the halves have nothing in common, about 1 for luck
    turn    two sides. On one half each value gets a side, so that neighbours differ and words two apart agree. On the other half: how much
            more than chance neighbours differ, and how much more than chance words two apart agree, both as (share that agree) - (share
            that differ), so from -2 to 2. The mean of both ways round, and then the SMALLER of the two
    one     order one apart, worked out as "order" but against chance alone. Written down only; it has no mark

The marks, from the "tune" books with no message only (EMPTY, 80 of each writer): each measure of each stream has mark = mean + c x spread, one c
for all twelve. c is the smallest at which at most 1 in 40 of all those books, and at most 1 in 20 of any one writer's, is over any mark.
STRESS holds two more writers with no message, with a habit made to look like taking turns. They are not used for the marks, only reported.
"seen": a book over any mark. A kind "would show" if at least 9 in 10 of its fresh books are seen.
"""
import ast
import json
import random
import sys
import time
from collections import Counter
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
sys.modules["loader"] = sys.modules["book"] = None                       # an import of either now fails

import heapq  # noqa: E402
import math  # noqa: E402

import numpy as np  # noqa: E402

import round36_books as r36  # noqa: E402
import round36_dress as D  # noqa: E402
import round36_finder_text as T  # noqa: E402
import round46_make3 as make  # noqa: E402
import round46_make4 as make4  # noqa: E402

SRC = Path(__file__).resolve().parent
OUT = SRC.parent / "results/round60"
SHORT = SRC.parent.parent / "cipher-bank/books/texts"


def borrow(module, names, **known):
    """The named functions and settings, word for word from another program of ours, without running that program's imports."""
    space = dict(known)
    for node in ast.parse((SRC / f"{module}.py").read_text(encoding="utf-8")).body:
        name = getattr(node, "name", None) or (node.targets[0].id if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) else None)
        if name in names:
            exec(compile(ast.Module([node], []), module, "exec"), space)
    return [space[n] for n in names]


changed, COPYING = borrow("round48_books", ["changed", "COPYING"], random=random, Counter=Counter, T=T, D=D)
hide = dict(random=random, Counter=Counter, T=T, heapq=heapq)
_, _, code_words, gapped = borrow("round55_hide", ["SIGNS", "altered", "code_words", "gapped"], USED=5, **hide)      # USED = 5 as there
LOOK_ALIKE, SWAP = borrow("round34_books", ["LOOK_ALIKE", "SWAP"])
favourites, = borrow("round56_pairs", ["rows_of"], make=make, random=random, Counter=Counter, math=math)

PAGES = json.loads(make.LAYOUT.read_text(encoding="utf-8"))["pages"]
STYLE = {p["name"]: p["language"] for p in PAGES}
RUNNING = {(p["name"], l["number"]) for p in PAGES for l in p["lines"] if l["kind"][0] == "P"}


def typed(rows, seed, slip=.03, unread=.01):
    """The typist of Rounds 34 and 38, words only: 3 in 100 signs mistaken, spaces lost or put in, 1 word in 100 unreadable."""
    rng, pages = random.Random(f"typist {seed}"), {}
    for page, line, ws in rows:
        new = []
        for w in ws:
            g = []
            for x in make.signs(w):
                if rng.random() < slip:
                    x = SWAP[x] if x in SWAP else rng.choice(["", x + x]) if x in "ei" else x
                g.append(x)
            g = make.signs("".join(g)) or make.signs(w)
            cut = rng.randrange(1, len(g)) if len(g) > 3 and rng.random() < slip / 2 else 0
            parts = ["".join(g[:cut]), "".join(g[cut:])] if cut else ["".join(g)]
            if new and rng.random() < slip:
                new[-1] += parts.pop(0)
            new += parts
        if (page, line) in RUNNING:
            pages.setdefault(page, []).append(["?" if rng.random() < unread else w for w in new])
    return [(STYLE[p], ls) for p, ls in pages.items()]


# ------------------------------------------------------------------------------------------------ the made-up books
LATIN = {"tune": ["latin_1310_trial", "latin_1484_travel_vol2", "latin_0400_confessions"], "fresh": ["latin_0077_plants_pliny", "latin_0030_medicine_celsus", "latin_1484_travel_vol3"]}
CLERK = ["latin_1250_medicine_shorthand", "latin_1300_school_shorthand"]           # first half of each for "tune", second half for "fresh"
OTHER = {"tune": [t for t in r36.TEXTS["training"] if "latin" not in t], "fresh": [t for t in r36.TEXTS["sealed"] if "latin" not in t]}
GROUPS = ("Latin in full", "Latin shortened", "other languages")

EMPTY = {"the plain writer": (make, {"split": 0.0}),
         "pairs again, from the last 1,500 words": (make4, {"phrase": .09, "phrase longest": 2, "phrase from": 1500}),
         "2 or 3 words again, from the last 1,500": (make4, {"phrase": .05, "phrase longest": 3, "phrase from": 1500}),
         "the fourth writer, 2 or 3 words, from the last 3,000": (make4, {}),
         "set phrases of 2 to 5 words, from anywhere": (make4, {"phrase": .05, "phrase longest": 5, "phrase from": 10 ** 6}),
         "forty favourite pairs": ("pairs", 1.0)}
STRESS = {"short and long words by turns": (make, {"split": 0.0, "rhythm": .8}), "a word opens like the one before": (make, {"split": 0.0, "echo front": .8})}
KINDS = {"a word for each letter, 1 code word": ("word", 1), "a word for each letter, 3 code words": ("word", 3), "a word for each letter, as many as the book has": ("word", "all"),
         "first sign, a sign for each letter": ("first", "own"), "first sign, letters share 12 signs": ("first", "shared"),
         "last sign, a sign for each letter": ("last", "own"), "last sign, letters share 12 signs": ("last", "shared")}
SHARES = (1, .5, .25)
BOOKS, FIRST = {"tune": 40, "fresh": 40}, {"tune": 600000, "fresh": 610000}
EMPTIES = {"tune": 80, "fresh": 40}


@lru_cache(None)
def letters(part, group, name):
    if group == "Latin shortened":                                       # every shortening sign is a sign of its own
        s = "".join(c for c in (SHORT / f"{name}.txt").read_text(encoding="utf-8").lower() if c.isalpha())
        return s[:len(s) // 2] if part == "tune" else s[len(s) // 2:]
    words = r36.book_words(name)
    return "".join(words[len(words) // 50:])                             # the first words are often a modern foreword


def text(part, group, seed, need, rng):
    names = CLERK if group == "Latin shortened" else (LATIN if group == "Latin in full" else OTHER)[part]
    name = names[seed % len(names)]
    s = letters(part, group, name)
    at = rng.randrange(len(s))
    return name, ((s[at:] + s[:at]) * (need // len(s) + 1))[:need]


def edge_key(units, at, how, bank):
    """{letter: sign}, the commonest letter to the commonest sign this book has at that end; a letter past the last sign shares one."""
    use = Counter()
    for w, c in bank:
        use[T.spell(w)[at]] += c
    if how == "own":
        signs = [s for s, _ in use.most_common() if s in D.SIGNS]
        signs += [s for s in D.SIGNS if s not in signs]
        return {u: signs[i % len(signs)] for i, (u, _) in enumerate(Counter(units).most_common())}
    room = dict(use.most_common(12))
    scale, out = len(units) / sum(room.values()), {}
    for u, c in Counter(units).most_common():                            # each sign stays about as common as it was
        s = max(room, key=room.get)
        out[u], room[s] = s, room[s] - c / scale
    return out


def with_message(rows, kind, group, share, part, seed):
    rng = random.Random(f"round 60 {part} {kind} {group} {share} {seed}")
    where, how = KINDS[kind]
    bank, rows = Counter(w for r in rows for w in r[2]).most_common(), [(a, l, list(ws)) for a, l, ws in rows]
    size = Counter()
    for a, _, ws in rows:
        size[a] += len(ws)
    names, got, take = list(size), 0, set()
    rng.shuffle(names)
    for n in names:
        if got < share * size.total():
            take.add(n)
            got += size[n]
    name, units = text(part, group, seed, got, rng)
    key = code_words(units, bank, how, rng) if where == "word" else edge_key(units, 0 if where == "first" else -1, how, bank)
    it = iter(units)
    for a, _, ws in rows:
        if a in take:
            for j, w in enumerate(ws):
                k = key[next(it)]
                ws[j] = rng.choices(*k)[0] if where == "word" else k + "".join(T.spell(w)[1:]) if where == "first" else "".join(T.spell(w)[:-1]) + k
    return name, rows


@lru_cache(4)
def plain(seed):
    return make.rows(make.write(seed, {**make.SETTINGS, "split": 0.0}))


def finished(rows, label):
    rng = random.Random(label)
    return typed(gapped(changed([(a, l, list(ws)) for a, l, ws in rows], COPYING, 0, label), round(rng.uniform(.10, .20), 2), rng), label)


def empty(kind, seed):
    how, S = {**EMPTY, **STRESS}[kind]
    rows = favourites(seed, S) if how == "pairs" else how.rows(how.write(seed, {**how.SETTINGS, **S}))
    return finished(rows, f"round 60 {kind} {seed}")


def jobs(part):
    for s in range(EMPTIES[part]):
        for kind in (*EMPTY, *STRESS):
            yield kind, "no message", 0, s
    for s in range(BOOKS[part]):
        for share in SHARES:
            for kind in KINDS:
                for g in GROUPS:
                    yield kind, g, share, s


# ------------------------------------------------------------------------------------------------ the measures
SHUFFLES, LEAST, SEED = 12, 400, 60
STREAMS = {"whole word": (lambda g: g, 200), "first sign": (lambda g: g[0], 24), "last sign": (lambda g: g[-1], 24),
           "first two signs": (lambda g: g[:2], 80), "last two signs": (lambda g: g[-2:], 80), "length": (lambda g: min(len(g), 9), 9)}
MEASURES = ("order", "turn")


def left(C, E):
    return np.clip((C - E) / np.sqrt(E + 1), -4, 4)


def sides(one, two, chance_one, chance_two):
    """+1 or -1 for each value: the strongest split in which neighbours differ and words two apart agree."""
    scale = lambda C, E: (C - E) / np.sqrt(np.outer(E.sum(1) + 1, E.sum(0) + 1))  # noqa: E731
    M = scale(two, chance_two) - scale(one, chance_one)
    return np.where(np.linalg.eigh(M + M.T)[1][:, -1] >= 0, 1.0, -1.0)


def figures(pages, place=False):
    """place: words are mixed only inside their place (page, upper or lower half, and four parts of the line), and the figure "once" is added:
    "order" with each run of three words counted once, however often it comes back, so that set phrases weigh little."""
    rng, turn = np.random.default_rng(SEED), Counter()
    words, page, line, half, spot = [], [], [], [], []
    for p, (style, ls) in enumerate(pages):
        for i, ws in enumerate(ls):
            ws = ws[1:-1]
            words += ws
            page += [p] * len(ws)
            n = len(ws)
            spot += [(p * 8 + 4 * (i >= len(ls) / 2) + (0 if q < 2 else 3 if q >= n - 2 else 1 if q < n / 2 else 2)) if place else p for q in range(n)]
            line += [(line[-1] if line else 0) + 1] * len(ws)
            half += [turn[style] % 2] * len(ws)
        turn[style] += 1
    kinds = sorted(set(words) - {"?"})
    at, spell = {w: i for i, w in enumerate(kinds)}, [tuple(T.spell(w)) for w in kinds]
    spot, line, half, n = np.array(spot), np.array(line), np.array(half), len(kinds)
    ids, back, V = np.array([at.get(w, n) for w in words]), {}, D.WordList(spell)
    for i, g in enumerate(spell):
        back.setdefault(g, []).append(i)
    close = np.array(sorted({i * (n + 1) + j for i, g in enumerate(spell) for x in (g, *V.one_away(g)) for j in back[x]}))
    apart = [np.nonzero(line[k:] == line[:-k])[0] for k in (1, 2)]

    where = np.argsort(spot, kind="stable")

    def mixed():
        new = ids.copy()
        new[where] = ids[np.lexsort((rng.random(len(ids)), spot))]
        return new

    def pairs(ids, once=False):
        """For one and two apart: the pairs that count, as (half, first word, second word)."""
        out = []
        for k, i in enumerate(apart, 1):
            x, y = ids[i], ids[i + k]
            code = x * (n + 1) + y
            ok = (x < n) & (y < n) & (close[np.minimum(np.searchsorted(close, code), len(close) - 1)] != code)
            if once and k == 2:                                          # each run of three words once in each half
                run = np.unique(np.stack([half[i], x, ids[i + 1], y])[:, ok], axis=1)
                out.append((run[0], run[1], run[3]))
                continue
            out.append((half[i][ok], x[ok], y[ok]))
        return out
    seen, mixes, out = pairs(ids), [mixed() for _ in range(SHUFFLES)] if place else [ids[np.lexsort((rng.random(len(ids)), spot))] for _ in range(SHUFFLES)], {}
    chance = [pairs(m) for m in mixes]
    if place:
        seen.append(pairs(ids, True)[1])
        for c, m in zip(chance, mixes):
            c.append(pairs(m, True)[1])
    for name, (cut, most) in STREAMS.items():
        value = [cut(g) for g in spell]
        top = [v for v, c in Counter(value[i] for i in ids if i < n).most_common(most) if c >= 20]
        K, rank = len(top), {v: i for i, v in enumerate(top)}
        to = np.array([rank.get(v, K) for v in value])                  # K: all the rarer values together

        def table(got):
            h, x, y = got
            return np.bincount(h * (K + 1) ** 2 + to[x] * (K + 1) + to[y], minlength=2 * (K + 1) ** 2).reshape(2, K + 1, K + 1).astype(float)
        C = [table(s) for s in seen]
        E = [np.mean([table(c[k]) for c in chance], 0) for k in range(len(C))]
        E = [e * (c.sum((1, 2)) / np.maximum(1, e.sum((1, 2))))[:, None, None] for c, e in zip(C, E)]
        s = np.s_[:, :K, :K]
        few = min(c[s].sum((1, 2)).min() for c in C)
        if few < LEAST:
            out[name] = {"pairs": int(few), "one": None, **dict.fromkeys(MEASURES)}
            continue
        step = lambda M: M / np.maximum(1e-9, M.sum(1, keepdims=True))  # noqa: E731
        chain = np.array([np.maximum(0, E[1][h] + E[1][h].sum(1, keepdims=True) * (step(C[0][h]) @ step(C[0][h]) - step(E[0][h]) @ step(E[0][h]))) for h in (0, 1)])
        if place:
            # the same chain, laid on the chance of runs counted once
            once = np.maximum(0, E[2] + (chain - E[1]) * (E[2].sum((1, 2)) / np.maximum(1, E[1].sum((1, 2))))[:, None, None])
        both = lambda C, E: float((left(C[0], E[0]) * left(C[1], E[1]))[:K, :K].sum() / K)  # noqa: E731
        ways = []
        for a, b in ((0, 1), (1, 0)):
            t = sides(C[0][s][a], C[1][s][a], E[0][s][a], E[1][s][a])
            r = [float(t @ c[s][b] @ t / c[s][b].sum() - t @ e[s][b] @ t / e[s][b].sum()) for c, e in zip(C[:2], E[:2])]
            ways.append((-r[0], r[1]))
        out[name] = {"pairs": int(few), "one": both(C[0], E[0]), "order": both(C[1], chain), "turn": min(np.mean(ways, 0))}
        if place:
            out[name]["once"] = both(C[2], once)
        out[name] = {k: round(float(v), 4) if k != "pairs" else v for k, v in out[name].items()}
    return out


def one(part, kind, group, share, s):
    seed, name = FIRST[part] + s, None
    if share:
        name, rows = with_message(plain(seed), kind, group, share, part, s)
        pages = finished(rows, f"round 60 {part} {kind} {group} {share} {s}")
    else:
        pages = empty(kind, seed)
    start = time.time()
    got = figures(pages)
    return {"part": part, "kind": kind, "group": group, "share": share, "seed": s, "text": name, "seconds": round(time.time() - start, 2),
            "words": len({w for _, ls in pages for ws in ls for w in ws}), "figures": got}


# ------------------------------------------------------------------------------------------------ marks and table
def read(part):
    return [json.loads(x) for p in sorted(OUT.glob(f"work_{part}_*.jsonl")) for x in p.read_text(encoding="utf-8").splitlines()]


def over(r, marks):
    """The marks a book is over: ["stream, measure"]."""
    return [f"{s}, {m}" for s, g in r["figures"].items() for m in MEASURES if g[m] is not None and g[m] > marks[f"{s}, {m}"]]


def set_marks():
    rows = [r for r in read("tune") if r["kind"] in EMPTY]
    assert len(rows) == len(EMPTY) * EMPTIES["tune"], len(rows)
    got = {f"{s}, {m}": [r["figures"][s][m] for r in rows if r["figures"][s][m] is not None] for s in STREAMS for m in MEASURES}
    for c in np.arange(1.5, 12, .05):
        marks = {k: round(float(np.mean(v) + c * np.std(v)), 4) for k, v in got.items()}
        hit = Counter(r["kind"] for r in rows if over(r, marks))
        if hit.total() <= len(rows) / 40 and all(n <= EMPTIES["tune"] / 20 for n in hit.values()):
            break
    with (OUT / "marks.json").open("x", encoding="utf-8", newline="") as f:
        f.write(json.dumps({"how": __doc__.split("The marks, ")[1].strip(), "c": round(float(c), 2), "books": len(rows), "over any mark": {k: hit[k] for k in EMPTY}, "marks": marks}, indent=1) + chr(10))
    return marks, hit


def table():
    marks, out = json.loads((OUT / "marks.json").read_text(encoding="utf-8"))["marks"], {}
    for part in ("tune", "fresh"):
        cells = {}
        for r in read(part):
            cells.setdefault((r["kind"], r["group"], r["share"]), []).append(r)
        out[part] = []
        for kind, group, share in sorted(cells, key=lambda k: (-1 if k[1] == "no message" else GROUPS.index(k[1]), -k[2], [*EMPTY, *STRESS, *KINDS].index(k[0]))):
            g = cells[kind, group, share]
            hits = [(r, over(r, marks)) for r in g]
            texts = {t: [sum(r["text"] == t for r in g), sum(r["text"] == t and bool(h) for r, h in hits)] for t in sorted({r["text"] for r in g if r["text"]})}
            out[part].append({"kind": kind, "text": group, "share of the pages": share, "books": len(g), "seen": sum(bool(h) for _, h in hits), "seen by order": sum(any("order" in x for x in h) for _, h in hits),
                              "seen by turn": sum(any("turn" in x for x in h) for _, h in hits), "by which": dict(Counter(x for _, h in hits for x in h).most_common()), "too few pairs in a stream": sum(any(f["one"] is None for f in r["figures"].values()) for r in g),
                              "each text: books, seen": texts, "seconds, middle": float(np.median([r["seconds"] for r in g]))})
    (OUT / "table.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + chr(10), encoding="utf-8", newline="")
    return out


if __name__ == "__main__":
    if sys.argv[1] == "marks":
        print(*set_marks())
    elif sys.argv[1] == "table":
        for part, rows in table().items():
            for r in rows:
                print(part, "|", r["text"], "|", r["share of the pages"], "|", r["kind"], "|", f"{r['seen']}/{r['books']}", "order", r["seen by order"], "turn", r["seen by turn"], "|", dict(list(r["by which"].items())[:4]))
    else:
        part, k, of = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
        if part == "fresh" and not (OUT / "marks.json").exists():
            raise SystemExit("the marks are not frozen yet")
        OUT.mkdir(parents=True, exist_ok=True)
        path = OUT / f"work_{part}_{k}.jsonl"
        done = {(r["kind"], r["group"], r["share"], r["seed"]) for r in map(json.loads, path.read_text(encoding="utf-8").splitlines())} if path.exists() else set()
        with path.open("a", encoding="utf-8", newline="") as f:
            for kind, group, share, seed in jobs(part):
                if seed % of == k and (kind, group, share, seed) not in done:
                    f.write(json.dumps(one(part, kind, group, share, seed), ensure_ascii=False) + chr(10))
                    f.flush()
