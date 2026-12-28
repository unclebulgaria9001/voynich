"""Round 34, the proof books: made-up books, typed twice. The manuscript's words are not read, and no rate comes from its copies.

A book is {(page, line): [words]} in the page shape of Round 29 (data/outside/fakebooks/layout.json). Labels and rings, which no
outside maker writes, are filled with words of the same book.

    bare(seed)          a skribe book (Quim Quadrada, https://github.com/quimqu/voynich-scribe) with all its words shuffled inside
                        each writing style, and last lines that stop anywhere: it has none of our habits
    whole(seed)         the skribe book as it is, with its own habits
    plant(book, seed)   the same book with all eleven habits put in
    drift(book, seed)   the same book typed by someone whose spelling drifts from page to page
    typed(book, rates, seed)  -> pages, as a typist with these error rates would give them
"""
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fakebooks_read as fr  # noqa: E402
import heldback2_core as h2  # noqa: E402
import heldback_run as h1  # noqa: E402
from loader import ROOT, glyphs  # noqa: E402

BOOKS = ROOT / "data/outside/fakebooks30/skribe_whole"
LOOK_ALIKE = [("k", "t"), ("p", "f"), ("ch", "sh"), ("o", "a"), ("r", "s"), ("n", "m"), ("ckh", "cth"), ("cph", "cfh")]
SWAP = {x: y for a, b in LOOK_ALIKE for x, y in ((a, b), (b, a))}
# How strongly each habit is planted. Set on seeds 101 to 106 so that the sizes come near those published for the first copy.
STRENGTH = {"line above": 0.55, "page": 0.13, "sheet": 0.18, "link": 0.95, "opener": 0.10, "late": 0.55, "label o": 0.22,
            "label q": 1.0, "label rare": 0.30, "ring o": 0.13, "end": 0.85}


def lines_of(kinds="PLCR"):
    return [(p, l) for p in fr.layout() for l in p["lines"] if l["kind"][0] in kinds and l["count"]]


def paragraphs():
    """[(page, [lines])], cut at the start marks."""
    out = []
    for p in fr.layout():
        fresh = True
        for l in fr.paragraph_lines(p):
            if l["starts"] or fresh:
                out.append((p, []))
            fresh = False
            out[-1][1].append(l)
    return out


def fill_labels(book, rng):
    by_leaf, by_group = defaultdict(list), defaultdict(list)
    for p, l in lines_of("P"):
        ws = [w for w in book[p["name"], l["number"]] if len(glyphs(w)) > 1 and h2.ok(w)]
        by_leaf[p["leaf"]] += ws
        by_group[h2.group(p["section"])] += ws
    everything = [w for ws in by_leaf.values() for w in ws]
    for p, l in lines_of("LCR"):
        pool = next(x for x in (by_leaf[p["leaf"]], by_group[h2.group(p["section"])], everything) if len(x) >= 30)
        book[p["name"], l["number"]] = [rng.choice(pool) for _ in range(l["count"])]
    return book


def whole(seed):
    book = {}
    for row in (BOOKS / f"seed_{(seed - 1) % 20 + 1}.tsv").read_text(encoding="utf-8").splitlines():
        page, number, text = row.split("\t")
        book[page, number] = text.split(" ")
    for p, l in lines_of("P"):
        book.setdefault((p["name"], l["number"]), ["daiin"])
    return fill_labels(book, random.Random(f"labels {seed}"))


def bare(seed):
    rng, source, book = random.Random(f"bare {seed}"), whole(seed), {}
    stock = defaultdict(list)
    for p, l in lines_of("P"):
        stock[p["language"]] += source[p["name"], l["number"]]
    for ws in stock.values():
        rng.shuffle(ws)
    for p, ls in paragraphs():
        for i, l in enumerate(ls):
            n = len(source[p["name"], l["number"]])
            if len(ls) > 1 and i == len(ls) - 1:
                n = rng.randint(1, max(1, len(source[p["name"], ls[i - 1]["number"]])))
            pool = stock[p["language"]]
            book[p["name"], l["number"]] = [pool.pop() if pool else rng.choice(source[p["name"], ls[0]["number"]]) for _ in range(n)]
    return fill_labels(book, rng)


# ------------------------------------------------------------------------------------------------ putting habits in
def respell(word, rates, rng):
    """The four spelling choices of the page test, each dealt by the page's own rate."""
    g = glyphs(word)
    if h1.sw_tail(tuple(g)):
        cut = 3 if h1.sw_tail(tuple(g))[1] == 0 else 4
        g = g[:-cut] + (["a", "i", "i", "n"] if rng.random() < rates[0] else ["a", "i", "n"])
    e = h1.sw_e(tuple(g))
    if e:
        body, end = e[0].split("|")
        g = glyphs(body) + ["e"] * (2 if rng.random() < rates[1] else 1) + glyphs(end)
    for k, (a, b) in ((2, ("k", "t")), (3, ("ch", "sh"))):
        for i, x in enumerate(g):
            if x in (a, b):
                g[i] = b if rng.random() < rates[k] else a
                break
    return "".join(g)


def drift(book, seed, strength=None):
    rng, strength, out = random.Random(f"drift {seed}"), strength or STRENGTH["page"], dict(book)
    for p in fr.layout():
        rates = [min(0.97, max(0.03, rng.gauss(m, strength))) for m in (0.6, 0.45, 0.35, 0.35)]
        for l in p["lines"]:
            if l["count"] and l["kind"][0] == "P":
                out[p["name"], l["number"]] = [respell(w, rates, rng) for w in out[p["name"], l["number"]]]
    return out


def plant(book, seed):
    rng, s = random.Random(f"plant {seed}"), STRENGTH
    out = {k: list(v) for k, v in book.items()}
    words = [w for p, l in lines_of("P") for w in out[p["name"], l["number"]]]
    table = h2.read_table(ROOT / "data/structure/bifolios.tsv")
    late = {x for pair in h2.LATE_SHEETS for x in pair}
    recipe = [w for w in dict.fromkeys(words) if len(glyphs(w)) > 3]
    ends_ = Counter(tuple(glyphs(w)[-2:]) for w in words)
    odd = [e for e, _ in ends_.most_common(30)[12:22]]                    # endings the recipe pages like
    recipe = [w for w in recipe if tuple(glyphs(w)[-2:]) in odd]
    pets = defaultdict(lambda: rng.sample(words, 10))                      # each folded sheet's favourite words
    for p, l in lines_of("P"):                                             # late plant pages, then folded sheets
        key, r = (p["name"], l["number"]), table.get(p["leaf"])
        if p["section"] == "pharmaceutical" or p["leaf"] in late:
            out[key] = [rng.choice(recipe) if rng.random() < s["late"] else w for w in out[key]]
        if r:
            out[key] = [rng.choice(pets[r["bifolio"]]) if rng.random() < s["sheet"] else w for w in out[key]]
    out = drift(out, f"book {seed}")                                       # pages
    like = defaultdict(lambda: rng.gauss(0, 1))                            # neighbours: which first sign suits which last sign
    for p, l in lines_of("P"):
        ws, made = list(out[p["name"], l["number"]]), []
        while ws:
            if made and len(ws) > 1 and rng.random() < s["link"]:
                last = glyphs(made[-1])[-1]
                made.append(ws.pop(max(range(min(8, len(ws))), key=lambda i: like[last, glyphs(ws[i])[0]])))
            else:
                made.append(ws.pop(0))
        out[p["name"], l["number"]] = made
    for p, ls in paragraphs():
        if p["language"] == "B" and rng.random() < s["opener"]:            # one paragraph opener
            out[p["name"], ls[0]["number"]][0] = "pol" + rng.choice(["", "chedy", "aiin", "dy", "shy"])
        for up, l in zip(ls[1:], ls[2:]):                                  # the line above
            a, b = out[p["name"], up["number"]], out[p["name"], l["number"]]
            if glyphs(a[0])[0] == glyphs(b[0])[0] and rng.random() < s["line above"]:
                others = [i for i, w in enumerate(b) if glyphs(w)[0] != glyphs(a[0])[0]]
                if others:
                    i = rng.choice(others)
                    b[0], b[i] = b[i], b[0]
        b = out[p["name"], ls[-1]["number"]]                               # the end of a paragraph
        if len(ls) > 2 and len(b) == 1 and rng.random() < s["end"]:
            b.append(rng.choice(words))
    by_length = defaultdict(lambda: ([], []))                              # labels and rings: words that start with o, and not with q
    for w in words:
        if w[0] == "o":
            by_length[h2.lclass(len(glyphs(w)))][0].append(w)
        if w[0] != "q":
            by_length[h2.lclass(len(glyphs(w)))][1].append(w)
    for p, l in lines_of("LCR"):
        ws, label = out[p["name"], l["number"]], l["kind"][0] == "L"
        for i, w in enumerate(ws):
            n = h2.lclass(len(glyphs(w)))
            if by_length[n][0] and rng.random() < s["label o" if label else "ring o"]:
                w = rng.choice(by_length[n][0])
            if label and w[0] == "q" and by_length[n][1] and rng.random() < s["label q"]:
                w = rng.choice(by_length[n][1])
            if label and len(glyphs(w)) > 2 and rng.random() < s["label rare"]:
                g = glyphs(w)
                g[rng.randrange(1, len(g))] = rng.choice(["cth", "ckh", "p", "f", "s", "d", "l", "t"])
                w = "".join(g)
            ws[i] = w
    return out


# ------------------------------------------------------------------------------------------------ typing
def typed(book, rates, seed):
    """rates: (signs, spaces, paragraph marks), each the chance of a mistake.

    signs   a sign becomes its look-alike; a run of e or i gets one more or one less
    spaces  a space is left out, or (half as often for each word of 4 signs or more) one is put in
    marks   a paragraph break is lost, or set one line too low (half and half); as many false breaks are added as were lost
    """
    signs, spaces, marks = rates
    rng, out = random.Random(f"typist {seed}"), {}
    for key, ws in book.items():
        new = []
        for w in ws:
            g = []
            for x in glyphs(w):
                if rng.random() < signs:
                    if x in SWAP:
                        x = SWAP[x]
                    elif x in "ei":
                        x = rng.choice(["", x + x])
                g.append(x)
            g = glyphs("".join(g)) or glyphs(w)
            if len(g) > 3 and rng.random() < spaces / 2:
                cut = rng.randrange(1, len(g))
                parts = ["".join(g[:cut]), "".join(g[cut:])]
            else:
                parts = ["".join(g)]
            if new and rng.random() < spaces:
                new[-1] += parts.pop(0)
            new += parts
        out[key] = new
    pages = fr.as_pages(out)
    for p in pages:
        ls = [l for l in p.lines if l.kind[0] == "P"]
        for i in range(1, len(ls)):
            if ls[i].starts_paragraph and rng.random() < marks:
                ls[i].starts_paragraph = ls[i - 1].ends_paragraph = False
                if i + 1 < len(ls) and rng.random() < 0.5:
                    ls[i + 1].starts_paragraph = ls[i].ends_paragraph = True
            elif not ls[i].starts_paragraph and rng.random() < marks * 0.1:
                ls[i].starts_paragraph = ls[i - 1].ends_paragraph = True
    return pages
