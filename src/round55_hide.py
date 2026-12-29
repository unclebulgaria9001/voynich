"""Round 55: which kinds of message could still hide in a book that scores like the manuscript? Made-up books only; reads no page of it.

    python -X utf8 -I src/round55_hide.py make 1|2 K OF     # share K of OF of a batch of books -> results/round55/work_*.jsonl
    python -X utf8 -I src/round55_hide.py table             # -> results/round55/table.json and books.json

A book by the third no-message writer of Round 46 is made first, so its words, counts and page habits are close to the manuscript's.
Then a real old text is put into it: every piece of the text (a word, a syllable, a letter) becomes one of that book's OWN words, the
commonest for the commonest. After that every book gets the same two habits again: copying of nearby words, and words written now and
then with a gap in them where both pieces are words of the book. Books with no message go through the same steps.

How often a gap is written, .10 to .20, was set on 12 practice books with no message, so that they give the manuscript's published figures of
Round 53 (all pairs .066 and .062, joined pairs 1.10 and 1.12 times as often as chance). Practice books are in neither batch.

The rule, fixed before the books were made, with the edges of Round 53 (src/round53_joined.py):
    a book SHOWS its message if the score without joined pairs is .045 or more, or the score with all pairs is over .11
    a kind "would show" if at least SHOW of its books show, in both batches; "could hide" if fewer do, in both; else "cannot tell"
    a book with fewer than 1,500 pairs in a half is not counted, and a kind needs 30 counted books in each batch
    the check stands only if at most 1 in 20 of the books with no message show, in each batch
Batch 1 uses the 13 old texts of Round 36's training set, batch 2 the 14 of its other set, so that no text is in both.
"""
import heapq
import json
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import round36_books as r36  # noqa: E402
import round36_finder_text as T  # noqa: E402
import round46_make3 as make  # noqa: E402
import round48_books as b  # noqa: E402
import round51_proof as r51  # noqa: E402
import round53_joined as joined  # noqa: E402
import small_language as sl  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "results/round55"
BOOKS, SHOW, USED, WITHOUT, ALL = 40, .9, 5, joined.HIGH, joined.BAND[1]
SETS = {1: "training", 2: "sealed"}

# name: (what one written word stands for, settings)
KINDS = {
    "no message": None,
    "word code, one code word each": ("word", {}),
    "word code, two code words each": ("word", {"names": 2}),
    "word code, four code words each": ("word", {"names": 4}),
    "word code, eight code words each": ("word", {"names": 8}),
    "word code, a new code word 1 time in 4": ("word", {"forgets": .25}),
    "word code, a new code word half of the time": ("word", {"forgets": .5}),
    "word code, a new code word 3 times in 4": ("word", {"forgets": .75}),
    "small language, 1,000 words, 1 in 4 misspelt": ("word", {"stock": 1000, "slips": .25}),
    "small language, 300 words, four names, half misspelt": ("word", {"stock": 300, "names": 4, "slips": .5}),
    "small language, 300 words, twelve names, half misspelt": ("word", {"stock": 300, "names": 12, "slips": .5}),
    "list over several lines": ("list", {}),
    "two-letter pieces, one code word each": ("piece", {}),
    "two-letter pieces, as many code words as the book has": ("piece", {"names": "all"}),
    "two-letter pieces, word ends ignored, as many as the book has": ("run-on", {"names": "all"}),
    "a word for each letter, as many as the book has": ("letter", {"names": "all"}),
    "word code, read down the columns": ("word", {"order": "columns"}),
    "word code in every other word": ("word", {"where": "every other"}),
    "word code in the first word of each line": ("word", {"where": "first"}),
    "word code in runs, half of the book": ("word", {"where": "runs", "share": .5}),
    "word code in runs, a quarter of the book": ("word", {"where": "runs", "share": .25}),
    "word code in runs, a tenth of the book": ("word", {"where": "runs", "share": .1}),
    "spelling choice, k or t": ("spelling", {}),
}


def text(batch, seed, need):
    names = r36.TEXTS[SETS[batch]]
    name = names[seed % len(names)]
    words = r36.book_words(name)
    at = random.Random(f"r55 text {batch} {seed}").randrange(max(1, len(words) - need + 1))
    return name, (words[at:] + words[:at])[:need]


def entries(words, need, rng):
    """The list of Round 36: name, group, number, unit, place, name, number, shape, then a few words of the text."""
    count = Counter(words)
    rare = [w for w, c in count.items() if len(w) > 4 and c <= 8]
    mid = [w for w, c in count.most_common(400) if len(w) > 3]
    groups, units, seats, shapes = (rng.sample(mid, k) for k in (8, 6, 14, 10))
    numbers, src, out = "i ii iii iiii v vi vii viii ix x xi xii xv xx xxx xl".split(), iter(words), []
    while len(out) < need:
        out += [rng.choice(x) for x in (rare, groups, numbers, units, seats, rare, numbers, shapes)] + [next(src) for _ in range(rng.randint(2, 10))]
    return out[:need]


def pieces(unit, words, need, rng):
    if unit == "list":
        return entries(words, need, rng)
    if unit == "word":
        return words[:need]
    if unit == "letter":
        return list("".join(words))[:need]
    if unit == "run-on":
        s = "".join(words)
        return [s[i:i + 2] for i in range(0, 2 * need, 2)]
    return [w[i:i + 2] for w in words for i in range(0, len(w), 2)][:need]


def code_words(units, bank, names, rng):
    """{unit: ([its code words], [how much each is used])}. bank: the book's words with their counts, the commonest first."""
    count = Counter(units)
    if names == "all":                                       # every word of the book is a code word, so its counts stay as they are
        total, have = sum(count.values()), sum(c for _, c in bank)
        heap = [(-c * have / total, i, u) for i, (u, c) in enumerate(count.most_common())]
        heapq.heapify(heap)
        out = {u: ([], []) for u in count}
        for w, c in bank:
            need, i, u = heapq.heappop(heap)
            out[u][0].append(w)
            out[u][1].append(c)
            heapq.heappush(heap, (need + c, i, u))
        for u in out:
            if not out[u][0]:
                out[u] = ([rng.choice(bank)[0]], [1])
        return out
    forms, use = iter([w for w, _ in bank]), [1 / (i + 1) for i in range(names)]
    return {u: ([next(forms, None) or altered(rng.choice(bank)[0], rng) for _ in range(names)], use) for u, _ in count.most_common()}


SIGNS = "a o e y d l r s i n k t ch sh".split()


def altered(w, rng, most=2):
    g = list(T.spell(w))
    for _ in range(rng.randint(1, most)):
        k = rng.randrange(len(g))
        g[k:k + 1] = rng.choice(([rng.choice(SIGNS)], [g[k], rng.choice(SIGNS)], [] if len(g) > 2 else [g[k]]))
    return "".join(g)


def places(rows, how, rng):
    """The places the message goes to, in the order it is read: (row, word)."""
    every = [(i, j) for i, r in enumerate(rows) for j in range(len(r[2]))]
    where = how.get("where")
    if where == "every other":
        return every[::2]
    if where == "first":
        return [x for x in every if x[1] == 0]
    if where == "runs":
        out, blocks, at = [], [], 0
        while at < len(every):
            n = rng.randint(20, 60)
            blocks.append(every[at:at + n])
            at += n
        for k in sorted(rng.sample(range(len(blocks)), round(how["share"] * len(blocks)))):
            out += blocks[k]
        return out
    if how.get("order") == "columns":
        page = {}
        for i, j in every:
            page.setdefault(rows[i][0], []).append((j, i))
        return [(i, j) for p in page.values() for j, i in sorted(p)]
    return every


def hidden(rows, kind, batch, seed, rng):
    unit, how = KINDS[kind]
    count = Counter(w for r in rows for w in r[2])
    bank, rows = count.most_common(), [(a, l, list(ws)) for a, l, ws in rows]
    name, words = text(batch, seed, 40000)
    if unit == "spelling":                                   # the text is only in k or t, five choices for a letter
        code = r36.bits_of(Counter("".join(words)))
        bits = iter("".join(code[c] for c in "".join(words)))
        for _, _, ws in rows:
            for j, w in enumerate(ws):
                k = next((i for i, c in enumerate(w) if c in "kt"), None)
                if k is not None:
                    ws[j] = w[:k] + "kt"[int(next(bits))] + w[k + 1:]
        return name, rows
    at = places(rows, how, rng)
    if "stock" in how:
        words = sl.cut_down(words, how["stock"])
    units = pieces(unit, words, len(at), rng)
    assert len(units) == len(at), (kind, len(units), len(at))
    key = code_words(units, bank, how.get("names", 1), rng)
    for (i, j), u in zip(at, units):
        w = rng.choices(*key[u])[0]
        if rng.random() < how.get("forgets", 0):
            w = altered(w, rng, 3)
        if rng.random() < how.get("slips", 0):
            w = altered(w, rng)
        rows[i][2][j] = w
    return name, rows


def gapped(rows, how_often, rng):
    """Words written with a gap in them, only where both pieces are words this book uses, and seldom with a piece of one sign."""
    count, cuts, out = Counter(w for r in rows for w in r[2]), {}, []
    for w in count:
        g = T.spell(w)
        cuts[w] = [(x, y, 1 if min(k, len(g) - k) > 1 else .06) for k in range(1, len(g)) if count[x := "".join(g[:k])] >= USED and count[y := "".join(g[k:])] >= USED]
    for page, line, ws in rows:
        new = []
        for w in ws:
            if cuts[w] and rng.random() < how_often:
                x, y, p = rng.choices(cuts[w], [c[2] for c in cuts[w]])[0]
                if p == 1 or rng.random() < p:
                    new += [x, y]
                    continue
            new.append(w)
        out.append((page, line, new))
    return out


def one(kind, batch, seed):
    rng = random.Random(f"round 55 {kind} {batch} {seed}")
    rows = make.rows(make.write(550000 + 1000 * batch + seed, {**make.SETTINGS, "split": 0.0}))
    rows, name, gaps = [(a, l, list(ws)) for a, l, ws in rows], None, round(rng.uniform(.10, .20), 2)
    if KINDS[kind]:
        name, rows = hidden(rows, kind, batch, seed, rng)
    rows = gapped(b.changed(rows, b.COPYING, 0, f"r55 {kind} {batch} {seed}"), gaps, rng)
    n = Counter(w for r in rows for w in r[2])
    return {"kind": kind, "batch": batch, "seed": seed, "text": name, "gaps": gaps, "different words": len(n), "commonest": round(n.most_common(1)[0][1] / n.total(), 3),
            **joined.score(r51.pages_of(b.typed(rows, f"r55 {kind} {batch} {seed}", "first")))}


def shows(r):
    return r["without"] >= WITHOUT or r["all"] > ALL


def table():
    rows = [json.loads(x) for p in sorted(OUT.glob("work_*.jsonl")) for x in p.read_text(encoding="utf-8").splitlines()]
    order = list(KINDS)
    rows.sort(key=lambda r: (order.index(r["kind"]), r["batch"], r["seed"]))
    out = {}
    for kind in order:
        got, said = {}, []
        for batch in SETS:
            mine = [r for r in rows if r["kind"] == kind and r["batch"] == batch]
            c = [r for r in mine if "all" in r]
            s = sorted(r["without"] for r in c)
            got[f"batch {batch}"] = {"books": len(mine), "counted": len(c), "show": sum(map(shows, c)), "without joined pairs, lowest, middle, highest": [s[0], s[len(s) // 2], s[-1]] if s else None,
                                     "different words, middle": sorted(r["different words"] for r in mine)[len(mine) // 2]}
            said.append("not tested" if len(c) < 30 else "would show" if sum(map(shows, c)) >= SHOW * len(c) else "could hide")
        got["says"] = said[0] if len(set(said)) == 1 else "not tested" if "not tested" in said else "cannot tell"
        if kind == "no message":
            got["says"] = "the check stands" if all(g["show"] <= .05 * g["counted"] for k, g in got.items() if k != "says") else "the check fails"
        out[kind] = got
    (OUT / "table.json").write_text(json.dumps(out, indent=1) + chr(10), encoding="utf-8", newline="")
    (OUT / "books.json").write_text("[" + chr(10) + ("," + chr(10)).join(map(json.dumps, rows)) + chr(10) + "]" + chr(10), encoding="utf-8", newline="")
    return out


if __name__ == "__main__":
    if sys.argv[1] == "table":
        for kind, g in table().items():
            print(f"{kind:62} {g['says']:17}", *(f"{x['show']}/{x['counted']} {x['without joined pairs, lowest, middle, highest']} {x['different words, middle']}" for x in (g["batch 1"], g["batch 2"])), sep=" | ")
        raise SystemExit
    batch, k, of = map(int, sys.argv[2:5])
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"work_{batch}_{k}.jsonl"
    done = {(r["kind"], r["seed"]) for r in map(json.loads, path.read_text(encoding="utf-8").splitlines())} if path.exists() else set()
    with path.open("a", encoding="utf-8", newline="") as f:
        for i, (seed, kind) in enumerate((s, x) for s in range(BOOKS) for x in KINDS):
            if i % of == k and (kind, seed) not in done:
                f.write(json.dumps(one(kind, batch, seed)) + chr(10))
                f.flush()
