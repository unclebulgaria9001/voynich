"""Round 36: made-up books with and without a hidden message, all dressed alike (src/round36_dress.py).

    cd voynich
    python -I src/round36_books.py bare                 # line maker and skribe books, before dressing (work folder)
    python -I src/round36_books.py train                # data/round36/training/, answers open
    python -I src/round36_books.py sealed               # data/round36/sealed/, answers in data/round36_answers/
    python -I src/round36_books.py tells                # the cheap-tell check, training set
    python -I src/round36_books.py closeness            # the dressed books beside the manuscript's published figures
    python -I src/round36_books.py fingerprints             # fingerprints of every sealed book and of the answer file

No word of the manuscript is printed or measured. Our line maker learns its tables from the open pages through
src/book.py, as in Round 29, and the read is logged. The skribe's own program reads the copy its maker packed with it.
Word shapes for all other books are learned from made-up books already on disk (Rounds 29 and 30).

Sources: skribe, Quim Quadrada, https://github.com/quimqu/voynich-scribe (MIT). The front-and-back way of writing two
letters in a word follows the Naibbe cipher, Michael A. Greshko, https://github.com/greshko/naibbe-cipher (MIT); the tables
are ours. The table writer follows Gordon Rugg's table and grille idea, https://doi.org/10.1080/0161-110491892755. Copy and
change follows Torsten Timm and Andreas Schinner, https://doi.org/10.1080/01611194.2019.1596999. Plain texts: SOURCES.md.
"""
import difflib
import json
import math
import os
import random
import re
import secrets
import sys
from collections import Counter, defaultdict
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round36_dress as D  # noqa: E402
from round36_dress import WordList, canon, double_words, layout_pages, signs, single_words  # noqa: E402

ROOT = D.ROOT
OUT, ANSWERS, WORK = ROOT / "data/round36", ROOT / "data/round36_answers", ROOT / "work/round36"
OLD = ROOT / "data/outside"

# No book, and no other part or translation of a book, is in both rows.
TEXTS = {
    "training": ["latin_1484_travel_vol2", "latin_1484_travel_vol3", "latin_0077_plants_pliny", "latin_1310_trial",
                 "german_1350_plants_megenberg-bavarian", "german_1611_plants_mattioli", "italian_1568_plants_mattioli",
                 "french_1557_plants_dodoens", "catalan_1328_chronicle_muntaner", "greek_0065_plants_dioscorides",
                 "hebrew_1204_philosophy.train", "spanish_1545_medicine_sevillana-medicina", "czech_1920s_novel"],
    "sealed": ["latin_0030_medicine_celsus", "latin_0400_confessions", "german_1550_plants_roesslin",
               "german_1464_building.train", "french_1393_recipes_menagier", "french_1370s_chronicle",
               "catalan_1490_prose_tirant-lo-blanch-ch1-78", "spanish_1335_prose_conde-lucanor",
               "italian_1350s_chronicle", "arabic_classical_quran", "occitan_1356_prose_leys-d-amors-grammar",
               "czech_1877_recipes_trivaldova", "greek_1904_iliad-translation", "finnish_1849_verse"]}

# The settings of the two sets differ on purpose.
RANGES = {
    "training": {"list": (1300, 2100), "tables many": (3, 3), "tables few": (1, 2), "clerk": (.45, .7), "carrier": (1, 2, 3),
                 "run": (.005, .01, .02, .04), "choices": (3, 6), "topics": (8, 14), "topic share": (.35, .6),
                 "places": ("first", "last", "every 5"), "orders": ("right to left", "bottom up", "every other line"),
                 "filler": (1.0, .5, .25, .10), "entry": (12, 18), "types": (7600, 8900), "reuse": (.02, .30)},
    "sealed": {"list": (1100, 2500), "tables many": (2, 4), "tables few": (1, 3), "clerk": (.35, .8), "carrier": (1, 2, 4),
               "run": (.007, .015, .03, .05), "choices": (2, 8), "topics": (6, 20), "topic share": (.25, .7),
               "places": ("first", "second", "every 4", "every 7"), "orders": ("columns", "bottom up", "back and forth"),
               "filler": (1.0, .5, .25, .10), "entry": (10, 22), "types": (7300, 9200), "reuse": (.05, .35)}}

MESSAGE = ("word code", "message in filler", "many signs, copying clerk", "spelling choice", "set places or odd order",
           "sign groups, spaces real", "sign groups, spaces ignored", "shortened or syllables", "list over lines")
EMPTY = ("line maker", "skribe", "copy and change", "far-run copier", "fitting writer", "topic writer", "shuffled real book",
         "table writer")


# ------------------------------------------------------------------------------------------------ word shapes
class Shapes:
    """Shapes of words, learned from made-up books on disk: a stock of bare words with weights, how signs follow each
    other, and how the end of a word goes with the start of the next."""

    def __init__(self):
        path = WORK / "shapes.json"
        if path.exists():
            d = json.loads(path.read_text(encoding="utf-8"))
        else:
            d = self.learn()
            WORK.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(d), encoding="utf-8", newline="\n")
        self.stock = {signs(w): c for w, c in d["stock"].items()}
        self.next = {tuple(k.split("|")): v for k, v in d["next"].items()}
        self.tie = {tuple(k.split("|")): v for k, v in d["tie"].items()}
        self._look = {}

    @staticmethod
    def learn():
        stock, nxt, pair, last, first = Counter(), defaultdict(Counter), Counter(), Counter(), Counter()
        files = [OLD / f"fakebooks/linemaker2/seed_{s}.tsv" for s in range(1, 6)] + \
                [OLD / f"fakebooks30/skribe_whole/seed_{s}.tsv" for s in range(1, 6)]
        for f in files:
            for row in f.read_text(encoding="utf-8").splitlines():
                ws = [signs(w) for w in row.split("\t")[2].split(" ")]
                for g in ws[1:-1]:
                    if g:
                        stock[canon(g)] += 1
                        s = ("^", "^") + g + ("$",)
                        for i in range(2, len(s)):
                            nxt[s[i - 2], s[i - 1]][s[i]] += 1
                for a, b in zip(ws, ws[1:]):
                    if a and b:
                        pair[a[-1], b[0]] += 1
                        last[a[-1]] += 1
                        first[b[0]] += 1
        n = sum(pair.values())
        fine = {"".join(w): c for w, c in stock.items() if canon(w) == w and w[-1] not in ("m", "i", "e", "q")
                and w[0] not in ("e", "i", "n") and "q" not in w and len(w) < 9}
        return {"stock": fine,
                "next": {"|".join(k): {b: math.log(v / sum(c.values())) for b, v in c.items()} for k, c in nxt.items()},
                "tie": {f"{a}|{b}": (pair[a, b] + 2) / (last[a] * first[b] / n + 2) for a in last for b in first}}

    def look(self, g):
        if g not in self._look:
            s, t = ("^", "^") + g + ("$",), 2.0 * len(g)
            for i in range(2, len(s)):
                t += self.next.get((s[i - 2], s[i - 1]), {}).get(s[i], -9.0)
            self._look[g] = t
        return self._look[g]

    def fit(self, a, b):
        return self.tie.get((a, b), 1.0)


_shapes = None


def shapes():
    global _shapes
    if _shapes is None:
        _shapes = Shapes()
    return _shapes


def pick_forms(n, rng, avoid=()):
    """n different bare words from the stock, the common ones first, with a good deal of noise."""
    avoid = set(avoid)
    mess = rng.uniform(.15, .9)
    keyed = sorted((-math.log(c) * .9 + .15 * len(w) + rng.gauss(0, mess), w) for w, c in shapes().stock.items() if w not in avoid)
    if len(keyed) < n:
        raise ValueError("the stock is too small")
    return [w for _k, w in keyed[:n]]


# ------------------------------------------------------------------------------------------------ plain texts
def book_words(name):
    raw = (ROOT / "data/compare" / f"{name}.txt").read_text(encoding="utf-8").lower()
    return re.findall(r"[^\W\d_]+", raw)


def stretch(which, need, rng):
    """`need` words in a row from one of the set's books, picked by chance. Returns (book name, words)."""
    names = list(TEXTS[which])
    rng.shuffle(names)
    for n in names:
        w = book_words(n)
        if len(w) >= need:
            at = rng.randrange(0, len(w) - need + 1)
            return n, w[at:at + need]
    raise ValueError("no book is long enough")


# ------------------------------------------------------------------------------------------------ keys
class WordCode:
    """A clerk's word list. The common words have a code word of their own (the commonest have several, so none stands
    out). A word that is not on the list is written in parts: each part has a code word too, and the list says it is a part."""

    def __init__(self, words, size, rng, parts=260, cap=.022, avoid=(), total=None):
        count, n = Counter(words), total or len(words)
        self.listed = {w for w, _c in count.most_common(size)}
        chunks = Counter()
        for w, c in count.items():
            if w not in self.listed:
                for k in (2, 3, 4):
                    for i in range(len(w) - k + 1):
                        chunks[w[i:i + k]] += c
        letters = sorted({c for w in count for c in w})
        self.chunks = set(letters) | {x for x, _c in chunks.most_common(max(0, parts - len(letters)))}
        uses = Counter(u for w in words for u in self.units(w))
        need = {u: min(6, 1 + int(c / n / cap)) for u, c in uses.items()}
        forms = pick_forms(sum(need.values()), rng, avoid)
        slots = sorted((-uses[u] / need[u] * math.exp(rng.gauss(0, .15)), u, k) for u in need for k in range(need[u]))
        self.codes, self.back = defaultdict(list), {}
        for (_c, u, _k), f in zip(slots, forms, strict=True):
            self.codes[u].append(f)
            self.back[f] = u

    def units(self, w):
        if w in self.listed:
            return [("word", w)]
        out, i = [], 0
        while i < len(w):
            n = next(n for n in (4, 3, 2, 1) if n == 1 or w[i:i + n] in self.chunks)
            out.append(("part", w[i:i + n]))
            i += n
        return out

    def write(self, words, rng):
        return [rng.choice(self.codes[u]) for w in words for u in self.units(w)]

    def read(self, bare):
        """Plain letters. A word that cannot be read gives a gap."""
        return "".join(self.back[b][1] if b in self.back else "?" for b in bare)

    def key(self):
        return {"words": {"".join(f): u[1] for f, u in self.back.items() if u[0] == "word"},
                "parts of words": {"".join(f): u[1] for f, u in self.back.items() if u[0] == "part"}}


CORE = ("k", "ckh", "ch")


def cut_form(g):
    """A bare word as front + back: the front ends with the last tall or bench sign. None if it has none."""
    at = [i for i, s in enumerate(g) if s in CORE]
    return (g[:at[-1] + 1], g[at[-1] + 1:]) if at else None


def halves():
    """Fronts, backs and coreless words, each with weights, from the stock of word shapes."""
    f, b, c = Counter(), Counter(), Counter()
    for g, n in shapes().stock.items():
        x = cut_form(g)
        if x is None:
            c[g] += n
        elif x[1] and x[1] != ("d", "y"):                          # ch + dy would be read as ch + y
            f[x[0]] += n
            b[x[1]] += n
    return f, b, c


class Tables:
    """Letter tables. A written word holds two pieces (a front for the first, a back for the second) or one piece alone (a
    word with no tall or bench sign). Common pieces have up to n sign groups each, rare ones fewer."""

    def __init__(self, pieces, n, rng):
        uses = Counter(p[0] for p in pieces if len(p) == 2), Counter(p[1] for p in pieces if len(p) == 2), \
            Counter(p[0] for p in pieces if len(p) == 1)
        self.f, self.b, self.c = (self.spread(u, p, n, rng) for u, p in zip(uses, halves()))
        self.back = {(k, g): x for k, t in zip("fbc", (self.f, self.b, self.c)) for x, gs in t.items() for g in gs}

    @staticmethod
    def spread(uses, pool, n, rng):
        if not uses:
            return {}
        tot = sum(uses.values())
        many = {x: max(1, min(n, round(1.6 * n * c / tot * len(uses) ** .75))) for x, c in uses.items()}
        while sum(many.values()) > .9 * len(pool):                 # no more groups than there are shapes to give
            x = max(many, key=lambda y: (many[y], y))
            if many[x] == 1:
                raise ValueError("too few shapes")
            many[x] -= 1
        keyed = sorted((-math.log(c) + .35 * len(g) + rng.gauss(0, .35), g) for g, c in pool.items())
        slots = sorted((-uses[x] / many[x] * math.exp(rng.gauss(0, .3)), x, k) for x in many for k in range(many[x]))
        out = defaultdict(list)
        for (_u, x, _k), (_key, g) in zip(slots, keyed):
            out[x].append(g)
        return dict(out)

    def write(self, pieces, clerk, rng, memory=120):
        """clerk: how often the clerk takes, among the ways to write a piece, one he wrote a short while ago."""
        out = []
        for p in pieces:
            ways = ()
            if clerk and rng.random() < clerk:
                back = out[-memory:][::-1]
                can = set(self.c[p[0]]) if len(p) == 1 else {f + b for f in self.f[p[0]] for b in self.b[p[1]]}
                ways = [w for w in back if w in can]
            if ways:
                out.append(ways[0] if rng.random() < .5 else rng.choice(ways))
            elif len(p) == 1:
                out.append(rng.choice(self.c[p[0]]))
            else:
                out.append(rng.choice(self.f[p[0]]) + rng.choice(self.b[p[1]]))
        return out

    def read(self, bare):
        out = []
        for g in bare:
            x = cut_form(g) if g else None
            out += ["?"] if not g else [self.back.get(("c", g), "?")] if x is None else \
                [self.back.get(("f", x[0]), "?"), self.back.get(("b", x[1]), "?")]
        return out

    def key(self):
        def name(x):
            return x if isinstance(x, str) else x[0] + ("|" if x[1] else "")            # | marks the end of a plain word
        return {k: {"".join(g): name(x) for (kind, g), x in self.back.items() if kind == k[0]} for k in ("fronts", "backs")} | \
            {"alone": {"".join(g): name(x) for (kind, g), x in self.back.items() if kind == "c"}}


def letter_pieces(words, spaces, rng, single, need):
    """Plain words -> pieces of one or two letters, as (letter, is it the end of a word). spaces: no piece runs over the
    end of a word, and the last letter of a word has sign groups of its own, so the reader sees where words end."""
    out = []
    if spaces:
        for w in words:
            x, i = [(c, i == len(w) - 1) for i, c in enumerate(w)], 0
            while i < len(x):
                n = 1 if i == len(x) - 1 or rng.random() < single else 2
                out.append(tuple(x[i:i + n]))
                i += n
            if len(out) >= need:
                break
    else:
        text, i = "".join(words), 0
        while len(out) < need and i < len(text) - 1:
            n = 1 if rng.random() < single else 2
            out.append(tuple((c, False) for c in text[i:i + n]))
            i += n
    if len(out) < need:
        raise ValueError("plain text too short")
    return out[:need]


# ------------------------------------------------------------------------------------------------ writers with no message
class Draw:
    """Deals words from a shuffled deck that holds each word as often as the list says; a used-up deck is filled again."""

    def __init__(self, forms, uses, rng):
        self.full, self.rng, self.deck = [f for f, c in zip(forms, uses) for _ in range(max(1, round(c)))], rng, []

    def __call__(self):
        if not self.deck:
            self.deck = self.full[:]
            self.rng.shuffle(self.deck)
        return self.deck.pop()

    def put_back(self, words):
        for w in words:
            i = self.rng.randrange(len(self.deck) + 1)
            self.deck.append(w)
            self.deck[i], self.deck[-1] = self.deck[-1], self.deck[i]


WORDY = (("word code", None),) * 11 + (("list over lines", None),) * 3
MACHINES = WORDY + (("many signs, copying clerk", None), ("sign groups, spaces real", None), ("sign groups, spaces ignored", None)) * 2 +     (("shortened or syllables", "shortened"), ("shortened or syllables", "syllables"))


def machine(which, rng, turn=None):
    """A whole book of another text, written by one of the message kinds. The no-message writers and the fillers take their
    words from it, so that their stock of words looks like that of a book with a message. Returns (kind, words)."""
    kind, level = MACHINES[turn % len(MACHINES)] if turn is not None else rng.choice(MACHINES)
    lines, _forced, info, _reader = make_bare(kind, which, rng.randrange(2 ** 53), level)
    return level or kind, flat(lines)


def lexicon(which, rng, avoid=(), room=None, turn=None):
    """(kind of machine, bare words, how often each is used), the commonest first. room: at most this many words, so that a
    mixed book has no longer a list than others."""
    kind, words = machine(which, rng, turn)
    got = [(w, c) for w, c in Counter(words).most_common() if w not in avoid][:room]
    return kind, [w for w, _c in got], [c for _w, c in got]


def drawn_words(n, forms, prof, rng, reuse):
    """Words drawn by how common they are; now and then one of the last 150 words again."""
    d, out = Draw(forms, prof, rng), []
    for _ in range(n):
        out.append(rng.choice(out[-150:]) if out and rng.random() < reuse else d())
    return out


def copier_words(n, forms, prof, rng, new, change, run=0.0, above=9):
    """Copy and change: a word is copied from about one line up or from the last 60 words; sometimes it turns into a
    look-alike from the word list; now and then a fresh word. run: how often 2 to 4 words in a row are taken from 300 or
    more words back."""
    d, out, weight = Draw(forms, prof, rng), [], dict(zip(forms, prof))
    V, near = WordList(forms), {}

    def other(w):
        if w not in near:
            near[w] = sorted(V.one_away(w))
        return rng.choices(near[w], [weight[x] for x in near[w]])[0] if near[w] else d()
    while len(out) < n:
        if run and len(out) > 320 and rng.random() < run:
            k = rng.choice((2, 2, 3, 4))
            at = rng.randrange(0, len(out) - 300 - k)
            out += [w if rng.random() < .75 else other(w) for w in out[at:at + k]]
        elif len(out) < 12 or rng.random() < new:
            out.append(d())
        else:
            w = out[-above + rng.choice((-1, 0, 1))] if rng.random() < .28 else rng.choice(out[-60:])
            out.append(other(w) if rng.random() < change else w)
    return out[:n]


def fitting_words(n, forms, prof, rng, k, whole):
    """Each word is the one of k draws that goes best with the word before, by a made-up table (word ends, or whole words)."""
    d, like, out, before = Draw(forms, prof, rng), {}, [], ()
    for _ in range(n):
        got = [d() for _ in range(k)]
        before = max(got, key=lambda x: like.setdefault((before, x) if whole else (before[-2:], x[:2]), rng.gauss(0, 1)))
        out.append(before)
        got.remove(before)
        d.put_back(got)
    return out


def topic_words(n, forms, prof, rng, pages, topics, share, reuse):
    """No message, but topics: each section leans to a few topic lists and each page to one or two of them. Small words are
    shared by all."""
    small, lists = int(len(forms) * .06), [[] for _ in range(topics)]
    for i in range(small, len(forms)):
        for t in {rng.randrange(topics) for _ in range(2 if rng.random() < .3 else 1)}:
            lists[t].append(i)
    draws = [Draw([forms[i] for i in x], [prof[i] for i in x], rng) for x in lists]
    every, lean, out = Draw(forms, prof, rng), {}, []
    for p in pages:
        sec = lean.setdefault(p["section"], [rng.gammavariate(.4, 1) + .02 for _ in range(topics)])
        mix = [a * (rng.gammavariate(.5, 1) + .01) for a in sec]
        for _ in range(sum(x[1] for x in p["lines"])):
            if out and rng.random() < reuse:
                out.append(rng.choice(out[-100:]))
            else:
                out.append(draws[rng.choices(range(topics), mix)[0]]() if rng.random() < share else every())
    return out[:n]


def swapped_words(words, forms, prof, rng):
    """The same writer with other words. His commonest word takes the commonest words of the list, as many as it takes to share
    out its uses, and so on down, so that words are used about as often as in the list."""
    spare = [w for w in sorted(shapes().stock, key=lambda w: -shapes().stock[w]) if w not in set(forms)]
    slots, scale, new = iter(list(zip(forms, prof)) + [(w, 1) for w in spare]), len(words) / sum(prof), {}
    for w, c in Counter(words).most_common():
        got, room = [], 0
        while room < .8 * c:
            f, k = next(slots)
            got.append((f, k))
            room += k * scale
        new[w] = [f for f, _k in got], [k for _f, k in got]
    return [rng.choices(*new[w])[0] for w in words]


def no_doubles(words, rng):
    """A writer's own doubled words are changed into other words of his; doubling is left to the shared rule."""
    out = []
    for w in words:
        while out and w == out[-1]:
            w = rng.choice(out)
            if len(set(out[-50:])) == 1:
                break
        out.append(w)
    return out


def new_names(words, code, rng):
    """One joint word list for a message and its filler: all the bare words of the book are named again together, the commonest
    first, so that neither part has odd-looking words. Changes the code's own list too."""
    use = sorted(((-c * math.exp(rng.gauss(0, .15)), w) for w, c in Counter(words).items()))
    extra = [f for f in code.back if f not in set(words)]
    forms = pick_forms(len(use) + len(extra), rng)
    new = dict(zip([w for _c, w in use] + extra, forms))
    code.back = {new[f]: u for f, u in code.back.items()}
    return [new[w] for w in words]


def any_writer(n, forms, prof, rng, R):
    """The filler and cover writers: one of the no-message ways, picked for each book."""
    how = rng.choice(("drawn", "copied", "fitted"))
    if how == "drawn":
        return how, drawn_words(n, forms, prof, rng, rng.uniform(*R["reuse"]))
    if how == "copied":
        return how, copier_words(n, forms, prof, rng, rng.uniform(.5, .85), rng.uniform(.2, .5))
    return how, fitting_words(n, forms, prof, rng, rng.randint(2, 4), rng.random() < .5)


# ------------------------------------------------------------------------------------------------ places on the page
def fold(words, pages):
    out, it = [], iter(words)
    for p in pages:
        out.append([[next(it) for _ in range(x[1])] for x in p["lines"]])
    assert next(it, None) is None
    return out


def flat(book):
    return [w for p in book for x in p for w in x]


def reading_order(pages, how):
    """Places in the flat book, in the order the message is read."""
    out, at = [], 0
    for p in pages:
        paras = []
        for x in p["lines"]:
            if x[2] or not paras:
                paras.append([])
            paras[-1].append(list(range(at, at + x[1])))
            at += x[1]
        for q in paras:
            if how == "right to left":
                out += [i for x in q for i in x[::-1]]
            elif how == "bottom up":
                out += [i for x in q[::-1] for i in x]
            elif how == "every other line":
                out += [i for x in q[::2] + q[1::2] for i in x]
            elif how == "back and forth":
                out += [i for k, x in enumerate(q) for i in (x[::-1] if k % 2 else x)]
            elif how == "columns":
                out += [x[c] for c in range(max(map(len, q))) for x in q if c < len(x)]
            else:
                raise ValueError(how)
    return out


def set_places(pages, how):
    out, at = [], 0
    for p in pages:
        for x in p["lines"]:
            if how == "first":
                out.append(at)
            elif how == "last":
                out.append(at + x[1] - 1)
            elif how == "second" and x[1] > 1:
                out.append(at + 1)
            at += x[1]
    return list(range(0, at, int(how.split()[1]))) if how.startswith("every") else out


def bits_of(counts):
    """A five-bit alphabet (six for long alphabets). Common letters get the codes with the fewest ones, so the second
    spelling stays the rarer one."""
    n = 6 if len(counts) > 32 else 5
    codes = sorted((f"{i:0{n}b}" for i in range(2 ** n)), key=lambda b: (b.count("1"), b))
    return {c: codes[i] for i, (c, _n) in enumerate(counts.most_common())}


def share_right(want, got):
    """Share of the plain letters (or letter groups) that came back: matching runs, block by block."""
    if list(want) == list(got):
        return 1.0
    right, k = 0, 400
    shift = len(got) / max(len(want), 1)
    for i in range(0, len(want), k):
        a, b = want[i:i + k], got[int(i * shift):int((i + k) * shift)]
        right += sum(m.size for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks())
    return right / max(len(want), 1)


# ------------------------------------------------------------------------------------------------ the books
def make_bare(kind, which, seed, level=None):
    """(bare pages, forced choices, facts for the answer file, reader). The reader is given the bare words read, the k/t form
    each word shows and each page's favourite form; it returns the share of the plain letters that came back."""
    rng, R, pages = random.Random(seed), RANGES[which], layout_pages()
    N = sum(x[1] for p in pages for x in p["lines"])
    size, reuse = rng.randrange(*R["list"]), rng.uniform(*R["reuse"])
    info, forced = {"kind": kind, "message": kind in MESSAGE, "level": level}, {}

    twice = rng.uniform(.0075, .0105)                               # doubled words, the same for every kind

    def doubled(words, n=N, own=False):
        return double_words(no_doubles(words, rng) if own else words, n, rng, twice)

    def done(words, reader=None, **more):
        if not info["message"]:
            words = doubled(words, own=True)
        info.update(more)
        return fold(words, pages), forced, info, reader

    def coded(n, double=True):
        """n written words in a word code: (code, written words, plain letters, facts)."""
        name, words = stretch(which, n, rng)
        code = WordCode(words, min(size, max(300, n // 10)), rng, total=N)
        w = code.write(words, rng)[:n]
        w = doubled(w, n) if double else w
        want = code.read(single_words(w) if double else w)
        return code, w, want, {"text": name, "plain": want, "key": code.key()}

    # ---- with a message
    if kind == "word code" or (kind == "message in filler" and level == 1):
        code, w, want, facts = coded(N)
        return done(w, lambda got, _s, _f: share_right(want, code.read(single_words(got))), **facts, settings={"list": size})

    if kind == "message in filler":
        m = round(N * level)
        code, w, want, facts = coded(m, double=False)
        words_of, forms, prof = lexicon(which, rng, avoid=code.back, turn=rng.randrange(len(WORDY)), room=max(700, size + 400 - len(code.back)))
        how, fill = any_writer(N - m, forms, prof, rng, R)
        fill = no_doubles(fill, rng)
        blocks = rng.random() < .5
        if blocks:                                                  # runs of 20 to 60 words, spread over the book
            runs = []
            while sum(runs) < m:
                runs.append(min(rng.randint(20, 60), m - sum(runs)))
            cuts = sorted(rng.sample(range(N - m + 1), len(runs)))
            at, before = [], 0
            for c, r in zip(cuts, runs):
                at += range(c + before, c + before + r)
                before += r
        else:
            at = sorted(rng.sample(range(N), m))
        a, b, S = iter(w), iter(fill), set(at)
        out = new_names([next(a) if i in S else next(b) for i in range(N)], code, rng)
        out = doubled(out)

        def plain(words):                                           # filler words are on the list, marked "do not read"
            return code.read([g for g in single_words(words) if g is None or g in code.back])
        want = plain(out)
        facts.update({"key": code.key(), "plain": want})
        return done(out, lambda got, _s, _f: share_right(want, plain(got)), **facts,
                    at=[i for i, w in enumerate(out) if w in code.back], settings={"share": level, "filler": how, "filler words like": words_of, "in blocks": blocks, "list": size})

    if kind in ("many signs, copying clerk", "sign groups, spaces real", "sign groups, spaces ignored"):
        many, real = kind.startswith("many"), kind.endswith("real")
        clerk = rng.uniform(*R["clerk"]) if many else rng.choice((0, .15))
        n = rng.randint(*R["tables many" if many else "tables few"])
        name, words = stretch(which, N if real else 28000, rng)
        single = rng.uniform(.2, .4) if not real else rng.uniform(0, .12)
        pieces = letter_pieces(words, real, rng, single, N)
        T = Tables(pieces, n, rng)
        w = doubled(T.write(pieces, clerk, rng))
        pieces = pieces[:len(single_words(w))]
        want = [c for p in pieces for c, _e in p]
        return done(w, lambda got, _s, _f: share_right(want, [x[0] for x in T.read(single_words(got))]), text=name,
                    plain="".join(c + (" " if e else "") for p in pieces for c, e in p), key=T.key(),
                    settings={"tables": n, "clerk copies": round(clerk, 2), "one letter alone": round(single, 2)})

    if kind == "shortened or syllables":
        name, words = stretch(which, N, rng)
        if level == "syllables":
            code = WordCode(words, 0, rng, parts=rng.randint(420, 700), cap=.006)
            w = doubled(code.write(words, rng)[:N])
            want = code.read(single_words(w))
            return done(w, lambda got, _s, _f: share_right(want, code.read(single_words(got))), text=name, plain=want, key=code.key(),
                        settings={"signs for": "syllables and other parts of words"})
        k = 1
        cut = [(w[:k], w[k:][-1:]) if len(w) > k else (w,) for w in words]
        T = Tables(cut, rng.randint(*R["tables few"]) + 1, rng)
        w = doubled(T.write(cut, rng.choice((0, .15)), rng))
        cut = cut[:len(single_words(w))]
        want = [x for p in cut for x in p]
        return done(w, lambda got, _s, _f: share_right(want, T.read(single_words(got))), text=name,
                    plain=" ".join("".join(p) for p in cut), key=T.key(),
                    settings={"signs for": "the first and last letter of each word",
                              "letters kept": round(len("".join(want)) / sum(map(len, words[:len(cut)])), 3)})

    if kind == "spelling choice":
        words_of, forms, prof = lexicon(which, rng)
        how, cover = any_writer(N, forms, prof, rng, R)
        cover, step = doubled(cover, own=True), rng.choice(R["carrier"])

        def carriers(words):
            return [i for i, g in enumerate(words) if g and ("k" in g or "ckh" in g)][::step]
        tall = carriers(cover)
        name, words = stretch(which, len(tall) // 3, rng)
        alpha = bits_of(Counter("".join(words)))
        width = len(next(iter(alpha.values())))
        text = "".join(words)[:len(tall) // width]
        where = [(pi, li, j) for pi, p in enumerate(pages) for li, x in enumerate(p["lines"]) for j in range(x[1])]
        forced.update({where[i]: int(b) for i, b in zip(tall, "".join(alpha[c] for c in text))})
        back = {b: c for c, b in alpha.items()}

        def reader(got, shown, favourites):
            b = "".join(str((shown[i] or 0) ^ favourites[where[i][0]]) for i in carriers(got))
            return share_right(text, "".join(back.get(b[i:i + width], "?") for i in range(0, len(text) * width, width)))
        return done(cover, reader, text=name, plain=text, key={"letters": alpha, "every": step},
                    settings={"cover": how, "cover words like": words_of, "every": step, "letters": len(text)})

    if kind == "set places or odd order" and level == "order":
        how = rng.choice(R["orders"])
        code, msg, want, facts = coded(N)
        order, w = reading_order(pages, how), [None] * N
        for i, x in zip(order, msg, strict=True):
            w[i] = x
        return done(w, lambda got, _s, _f: share_right(want, code.read(single_words([got[i] for i in order]))), **facts, settings={"order": how})

    if kind == "set places or odd order":
        how = rng.choice(R["places"])
        at = set_places(pages, how)
        if rng.random() < .6:
            code, msg, want, facts = coded(len(at), double=False)
            words_of, forms, prof = lexicon(which, rng, avoid=code.back, turn=rng.randrange(len(WORDY)), room=max(700, size + 400 - len(code.back)))
            filler, fill = any_writer(N - len(at), forms, prof, rng, R)
            fill = doubled(fill, N - len(at), own=True)
            a, b, S = iter(msg), iter(fill), set(at)
            w = new_names([next(a) if i in S else next(b) for i in range(N)], code, rng)
            facts["key"] = code.key()
            return done(w,
                        lambda got, _s, _f: share_right(want, code.read([got[i] for i in at])), **facts,
                        settings={"place": how, "a word stands for": "a word", "filler": filler, "filler words like": words_of})
        name, words = stretch(which, len(at), rng)                  # the word in the place stands for one letter
        text = "".join(words)[:len(at)]
        words_of, forms, prof = lexicon(which, rng)
        letters = Counter(text)
        owner = dict(zip(forms, rng.choices(list(letters), list(letters.values()), k=len(forms))))
        for c, f in zip(sorted(set(letters) - set(owner.values())), rng.sample(forms[200:], len(letters))):
            owner[f] = c
        by = {c: [(f, p) for f, p in zip(forms, prof) if owner[f] == c] for c in letters}
        filler, w = any_writer(N, forms, prof, rng, R)
        w = doubled(w, own=True)
        for i, c in zip(at, text):
            w[i] = rng.choices([f for f, _p in by[c]], [p for _f, p in by[c]])[0]
        return done(w, lambda got, _s, _f: share_right(text, "".join(owner.get(got[i], "?") for i in at)), text=name, plain=text,
                    key={"letters": {"".join(f): c for f, c in owner.items()}},
                    settings={"place": how, "a word stands for": "a letter", "filler": filler, "filler words like": words_of})

    if kind == "list over lines":
        name, words = stretch(which, N, rng)
        count = Counter(words)
        rare = [x for x, c in count.items() if len(x) > 4 and c <= 8]
        mid = [x for x, c in count.most_common(400) if len(x) > 3]
        groups, units, seats, shapes_ = (rng.sample(mid, k) for k in (8, 6, 14, 10))
        numbers = ["i", "ii", "iii", "iiii", "v", "vi", "vii", "viii", "ix", "x", "xi", "xii", "xv", "xx", "xxx", "xl"]
        lo, hi = R["entry"]
        plain, src = [], iter(words)
        while len(plain) < N + 40:
            plain += [rng.choice(rare), rng.choice(groups), rng.choice(numbers), rng.choice(units), rng.choice(seats),
                      rng.choice(rare), rng.choice(numbers), rng.choice(shapes_)]
            plain += [next(src) for _ in range(rng.randint(lo, hi) - 8)]
        code = WordCode(plain, size, rng)
        w = doubled(code.write(plain, rng)[:N])
        want = code.read(single_words(w))
        return done(w, lambda got, _s, _f: share_right(want, code.read(single_words(got))), text=name, plain=want, key=code.key(),
                    settings={"entry length": [lo, hi], "fields": "name, group, number, unit, place, name, number, shape, then words"})

    # ---- with none
    level, turn = level                                             # turn: which machine the words come from
    if kind == "table writer":                                      # the letter tables, fed with a real book's letters shuffled
        name, words = stretch(which, 28000, rng)
        text = list("".join(words))
        rng.shuffle(text)
        real, many = turn % 3 == 0, turn % 3 == 1
        single = rng.uniform(.2, .4) if not real else rng.uniform(0, .12)
        if real:                                                    # the word lengths of the real book, letters shuffled
            it, words = iter(text), [w for w in words]
            text = ["".join(next(it) for _ in w) for w in words]
        s = {"tables": rng.randint(*R["tables many" if many else "tables few"]),
             "clerk": round(rng.uniform(*R["clerk"]) if many else rng.choice((0, .15)), 2)}
        pieces = letter_pieces(text, real, rng, single, N)
        info["words like"] = ("sign groups, spaces real", "many signs, copying clerk", "sign groups, spaces ignored")[turn % 3]
        return done(Tables(pieces, s["tables"], rng).write(pieces, s["clerk"], rng), settings=s)
    if kind == "shuffled real book":
        info["words like"], w = machine(which, rng, turn)
        rng.shuffle(w)
        return done(w)
    info["words like"], forms, prof = lexicon(which, rng, turn=turn)
    if kind in ("line maker", "skribe"):
        book = json.loads(bare_path(which, kind.replace(" ", ""), level).read_text(encoding="utf-8"))
        words = own_words(book)
        if level % 5 == 0:                                          # one in five keeps its own words
            info["words like"] = "its own"
            return done(words)
        return done(swapped_words(words, forms, prof, rng))
    if kind in ("copy and change", "far-run copier"):
        s = {"new": round(rng.uniform(.6, .9), 2), "change": round(rng.uniform(.2, .5), 2), "run": level or 0}
        return done(copier_words(N, forms, prof, rng, **s), settings=s)
    if kind == "fitting writer":
        s = {"k": rng.randint(*R["choices"]), "whole": rng.random() < .5}
        return done(fitting_words(N, forms, prof, rng, **s), settings=s)
    if kind == "topic writer":
        s = {"topics": rng.randint(*R["topics"]), "share": round(rng.uniform(*R["topic share"]), 2), "reuse": round(reuse / 2, 2)}
        return done(topic_words(N, forms, prof, rng, pages, **s), settings=s)
    raise ValueError(kind)


def own_words(book):
    """A line maker's or skribe's book, with its own habits taken off, so that it gets the same dressing as all others."""
    st, out = shapes().stock, []
    for p in book:
        for x in p:
            for j, s in enumerate(x["w"]):
                g = canon(signs(s))
                if j == 0:
                    tries = [g[3:]] if s[:3] == "pol" and x["s"] else []
                    tries += [g[1:]] if (g[0] == "k" and x["s"]) or g[0] in ("d", "s", "y") else []
                    g = max([g] + [canon(h) for h in tries if h], key=lambda h: st.get(h, 0))
                if g[-1] == "m" and len(g) > 1:
                    g = max((g[:-1] + e for e in (("i", "n"), ("r",), ("l",))), key=lambda h: st.get(h, 0))
                while canon(g) != g:
                    g = canon(g)
                out.append(g)
    return out


def bare_path(which, maker, k):
    """The undressed books of the sealed set lie with the answers."""
    return (ANSWERS if which == "sealed" else WORK) / "bare" / f"{which}_{maker}_{k}.json"


def bare_books(want):
    """Runs our line maker and the skribe's own program; keeps their books in the work folder. want: {set: how many}."""
    import importlib
    import types

    import book
    import fakebooks_read as fr
    import line_make2 as lm
    import runlog
    for w in want:
        bare_path(w, "", 0).parent.mkdir(parents=True, exist_ok=True)
    pages = layout_pages()

    def seed(which, maker, k):
        return random.Random(f"{master() if which == 'sealed' else 'open'} {maker} {k}").randrange(2 ** 31)
    setting = json.loads((ROOT / "results/line2_fit_B.json").read_text(encoding="utf-8"))["best"]["setting"]
    why = "Round 36: tables for our own line maker, version 2, to make books with no message"
    with runlog.start(kind="exploration", seed=360000, reason=why):
        keep = set(json.loads((ROOT / "data/tie_split.json").read_text(encoding="utf-8"))["explore"])
        got = book.read(purpose="exploration", why=why, pages="open", copy="ZL3b", line_kinds="all", loose_text=False,
                        spaces="split", give="words")
        table = lm.learn([p for p in got if p.leaf in keep and any(x.kind[0] == "P" and x.words for x in p.lines)])
    table.update({"para": (0, [], []), "line": (0, [], []), "first line p": 0, "end m": 0})        # its own dressing is off
    fine = [(g, c) for g, c in zip(*table["stock"]) if all(s in D.SIGNS for s in g)]
    table["stock"] = ([g for g, _c in fine], [c for _g, c in fine])
    shape = [[(x[2], x[1]) for x in p["lines"]] for p in pages]
    for which, n in want.items():
        for k in range(n):
            save_bare(which, "linemaker", k, lm.make(setting, table, shape, seed(which, "line maker", k)), pages)
    os.environ.pop("SCRIBE_TRAIN", None)
    os.environ.pop("SCRIBE_CORPUS", None)
    fr.no_network()
    stats = types.ModuleType("scipy.stats")                         # the skribe needs scipy only for its own scoring
    stats.spearmanr = lambda *a, **k: (_ for _ in ()).throw(RuntimeError("scipy is not here"))
    sys.modules["scipy"], sys.modules["scipy.stats"] = types.ModuleType("scipy"), stats
    sys.path.insert(0, str((OLD / "skribe/x/scribe").resolve()))
    their = importlib.import_module("scribe")
    for which, n in want.items():
        for k in range(n):
            made = {(x["page"], x["locus"].split(".")[1].split(",")[0]): m["ws"]
                    for x, m in zip(their.L_ALL, their.Escriba().write(seed=seed(which, "skribe", k), layout=their.L_ALL))}
            save_bare(which, "skribe", k, [[made.get((p["name"], x[0]), []) for x in p["lines"]] for p in pages], pages)


def save_bare(which, maker, k, made, pages):
    """A line that came out too short is filled from the same page, one that is too long is cut."""
    out, filled = [], 0
    for p, body in zip(pages, made, strict=True):
        good, pg = [w for ws in body for w in ws if signs(w)], []
        for i, (x, ws) in enumerate(zip(p["lines"], body, strict=True)):
            ws = [w for w in ws if signs(w)][:x[1]]
            while len(ws) < x[1]:
                ws.append(good[(7 * i + 13 * len(ws)) % len(good)])
                filled += 1
            pg.append({"s": bool(x[2]), "w": ws})
        out.append(pg)
    bare_path(which, maker, k).write_text(json.dumps(out), encoding="utf-8", newline="\n")
    print(which, maker, k, "words filled in:", filled, flush=True)


# ------------------------------------------------------------------------------------------------ making the sets
def master():
    """The secret number behind the sealed set. Made once by the computer's own chance, and kept with the answers."""
    path = ANSWERS / "secret.txt"
    if not path.exists():
        ANSWERS.mkdir(parents=True, exist_ok=True)
        path.write_text(secrets.token_hex(16), encoding="utf-8", newline="\n")
    return path.read_text(encoding="utf-8")


def plan(which):
    """[(kind, level)]: as many books with no message as with one."""
    R, out = RANGES[which], []
    for kind in MESSAGE:
        if kind == "message in filler":
            out += [(kind, s) for s in R["filler"] for _ in range(10 if which == "training" else 20)]
        elif kind == "set places or odd order":
            out += [(kind, x) for x in ("places", "order") for _ in range(10)]
        elif kind == "shortened or syllables":
            out += [(kind, x) for x in ("shortened", "syllables") for _ in range(10)]
        else:
            out += [(kind, None)] * 20
    each = len(out) // len(EMPTY)
    return out + [(kind, (R["run"][k % 4] if kind == "far-run copier" else k if kind in ("line maker", "skribe") else None, k + 5 * e))
                  for e, kind in enumerate(EMPTY) for k in range(each)]


def load_book(path):
    """(page shape, pages -> lines -> words) of a book on disk."""
    rows, pages, out = iter(Path(path).read_text(encoding="utf-8").splitlines()), layout_pages(), []
    for p in pages:
        pg = []
        for x in p["lines"]:
            page, number, words = next(rows).split("\t")
            assert (page, number) == (p["name"], x[0])
            pg.append(words.split(" "))
        out.append(pg)
    return pages, out


def one_book(job):
    which, name, kind, level, seed, path = job
    rng = random.Random(seed)
    lines, forced, info, reader = make_bare(kind, which, seed, level)
    setting = {"types": rng.uniform(*RANGES[which]["types"]), "once": rng.uniform(.66, .73), "mark": rng.uniform(.44, .58),
               "avoid": rng.uniform(.15, .35), "tie": rng.uniform(2, 2.8), "spread": rng.uniform(1.9, 2.5),
               "again 10": rng.uniform(.011, .018), "again 60": rng.uniform(.085, .12)}
    pages = layout_pages()
    written, facts = D.dress(pages, lines, shapes(), setting, seed=rng.randrange(2 ** 31), forced=forced)
    Path(path).write_text("\n".join(f"{p['name']}\t{x[0]}\t{' '.join(ws)}" for p, body in zip(pages, written, strict=True)
                                    for x, ws in zip(p["lines"], body, strict=True)) + "\n", encoding="utf-8", newline="\n")
    word_list = sorted(set(flat(lines)))
    got, shown = D.undress(pages, load_book(path)[1], word_list)            # read back from the file itself
    want, got = flat(lines), flat(got)
    info.update({"book": name, "seed": seed, "dressing": {k: round(v, 3) for k, v in setting.items()}, "facts": facts["facts"],
                 "bare words": len(word_list), "bare words right": round(sum(a == b for a, b in zip(want, got)) / len(want), 5)})
    if reader:
        info["plain letters right"] = round(reader(got, flat(shown), facts["favourites"]), 5)
        info["favourites"] = facts["favourites"]
    info["word list"] = ["".join(w) for w in word_list]
    return info


def make_set(which, workers=14):
    folder = OUT / which
    folder.mkdir(parents=True, exist_ok=True)
    for f in folder.glob("*.tsv"):
        f.unlink()
    todo, secret = plan(which), master() if which == "sealed" else "Round 36 training"
    order = list(range(len(todo)))
    if which == "sealed":
        random.Random(f"{secret} order").shuffle(order)
    jobs = []
    for n, i in enumerate(order, 1):
        name = f"{'book' if which == 'sealed' else 'train'}_{n:03d}"
        jobs.append((which, name, *todo[i], random.Random(f"{secret} book {i}").randrange(2 ** 53), str(folder / f"{name}.tsv")))
    shapes()
    done = []
    with Pool(workers) as pool:
        for info in pool.imap(one_book, jobs):
            done.append(info)
            if len(done) % 40 == 0:
                print(which, len(done), "of", len(jobs), flush=True)
    home = ANSWERS if which == "sealed" else OUT / "training_answers"
    home.mkdir(parents=True, exist_ok=True)
    (home / "answers.jsonl").write_text("".join(json.dumps(d, ensure_ascii=False) + "\n" for d in done), encoding="utf-8",
                                        newline="\n")


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "bare":
        bare_books({w: len(plan(w)) // 2 // len(EMPTY) for w in ("training", "sealed")})
    elif what in ("train", "sealed"):
        make_set("training" if what == "train" else "sealed")
    else:
        import round36_check
        getattr(round36_check, what)(*sys.argv[2:])
