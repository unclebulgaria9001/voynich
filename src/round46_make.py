"""Round 46: one way of writing a whole book with no message, for both writing styles. Reads no page and no word list of the manuscript.

    python -X utf8 -I src/round46_make.py 1 out.tsv        # one book, start number 1: page, line, words

What it takes from the manuscript: the empty page shape (data/outside/fakebooks/layout.json: words in each line, paragraph marks, style,
sheet) and the PUBLISHED sizes of habits, which its settings were tuned to. The order of the parts in PARTS was set by hand from general
knowledge of the script (which signs open and close words). No word and no sign count was read from the manuscript for it.

THE METHOD, as a scribe could do it by hand

1. A card of word parts for each style: fronts, tall or bench signs, e's, middles, endings, each in order of liking.
2. Before a page is started, a slip is filled with pattern words: from the slip of the other leaf of the same sheet, from the pages
   just written, from anywhere in the same style, and a few new words made with the card.
3. Each word is a pattern from the slip, or any word written before in this style. Often one part of it is changed.
   A few words are looked at, and the one whose first sign goes well after the last sign just written is taken.
4. Each page has its own taste in four spellings (k or t, ch or sh, one e or two, ain or aiin). sh leans to the left of a line, t to the right.
5. Lines: d, s or y is often put before the first word; a start like the line above is avoided; the last word often closes with m.
6. Paragraphs: a tall sign in front, and p and f for k and t along the first line.
7. Labels and rings: short new words made from the page's slip, mostly opening with o, never with q.
Nothing in it asks what a word means, and nothing carries a message.
"""
import json
import math
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
LAYOUT = ROOT / "data/outside/fakebooks/layout.json"
SLOTS = 5                                                    # front, tall or bench, e's, middle, ending

PARTS = {
    "A": (["", "o", "d", "qo", "y", "s"], ["ch", "k", "t", "sh", "", "cth", "kch", "tch", "ckh"], ["", "e", "ee"],
          ["", "o", "od", "d"], ["y", "ol", "aiin", "or", "dy", "o", "ar", "al", "am", "ain", "s", "d", "r", "l"]),
    "B": (["", "qo", "o", "d", "l", "y", "s"], ["k", "ch", "", "t", "sh", "lk", "ckh", "lch", "kch", "tch", "cth"], ["", "e", "ee", "eee"],
          ["", "o", "d", "od"], ["dy", "y", "aiin", "ain", "ar", "al", "ol", "or", "s", "l", "r", "o", "d", "am"])}
GOES_WELL = {"y": ("q",), "o": ("l", "k"), "r": ("a", "o"), "s": ("a", "o"), "l": ("k", "ch", "d"), "n": ("ch", "sh", "o"), "m": ("ch", "o")}
MEAN = {"A": (.40, .27, .36, .84), "B": (.332, .32, .36, .628)}            # t, sh, two e, aiin: PAGETAIL.md, CURRIER-A.md
SPREAD = {"A": (.45, .40, .25, .15), "B": (.55, .65, .45, .95)}            # page taste, on the log-odds scale

SETTINGS = {
    "steep": 1.35,          # how strongly the first parts on the card are liked
    "favourites": 300,      # words known by heart before the first page of a style
    "slip": {"A": 40, "B": 45},   # patterns on a page's slip
    "from sheet": 0.45, "from recent": 0.25, "new on slip": {"A": 0.2, "B": 0.1}, "recent pages": 8,
    "slip lean": {"A": 0.3883, "B": 0.5},       # how unevenly the patterns are used
    "memory": {"A": 1200, "B": 3500},  # how many of his last words the scribe still thinks of
    "use slip": {"A": 0.5581, "B": 0.6},
    "change": {"A": 0.2, "B": 0.12},
    "tie": {"A": 1.35, "B": 1.55},
    "looked at": 5,
    "change old": {"A": 0.7, "B": 0.7},  # the same for words not taken from the slip
    "remember": {"A": 0.25, "B": 0.2},    # chance that a changed or new word is ever thought of again
    "odd": {"A": 0.45, "B": 0.4},       # those words may also get a stray sign, that no card would give
    "gap": {"A": 0.02, "B": 0.02},       # a word written with a gap after its front, so that it stands as two
    "fresh": {"A": 0.03, "B": 0.0218},     # a word made new from the card in the running text
    "phrase": 0.02,                     # two words running copied from any earlier place in the style
    "label o": 0.349, "ring o": 0.3035, "label changes": 3,
    "look back": {"A": 0.05, "B": 0.1},   # a word taken from the last three lines and not from the slip
    "taste": 0.8251,           # how often a word is respelt to the page's taste
    "page taste": {"A": 1.0, "B": 1.8},   # how far the pages differ in it
    "sheet taste": 0.7,      # share of the taste that belongs to the sheet
    "slide sh": -1.9, "slide t": 1.5,
    "shy": 0.6, "double": 0.0036, "start mark": 0.42, "avoid": {"A": 0.4, "B": 0.2}, "m": {"A": 0.1048, "B": 0.2176},
    "tall": 0.93, "pol": 0.0772, "first line p": {"A": 0.9, "B": 0.594}}


def signs(w):
    out, i = [], 0
    while i < len(w):
        n = 3 if w[i:i + 3] in ("ckh", "cth", "cph", "cfh") else 2 if w[i:i + 2] in ("ch", "sh") else 1
        out.append(w[i:i + n])
        i += n
    return out


def first_sign(w):
    n = 3 if w[:3] in ("ckh", "cth", "cph", "cfh") else 2 if w[:2] in ("ch", "sh") else 1
    return w[:n]


def one_sign_apart(a, b):
    a, b = signs(a), signs(b)
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) == 1
    if len(a) > len(b):
        a, b = b, a
    return len(b) - len(a) == 1 and any(b[:i] + b[i + 1:] == a for i in range(len(b)))


def sheets(pages):
    seen = {}
    return [f"{seen.setdefault(p['quire'], len(seen))}.{p['bifolio']}" for p in pages]


class Card:
    """The parts of one style. A word is a tuple of five parts."""

    def __init__(self, parts, steep, rng):
        self.parts, self.rng = parts, rng
        self.weight = [[1 / (r + 1) ** steep for r in range(len(p))] for p in parts]

    def legal(self, w):
        f, g, e, x, t = w
        if e and not g or (e and t[:1] == "a" and x == "") or (x in ("d", "od") and t in ("dy", "d")):
            return False
        if not g and (f in ("qo", "l", "y") or (f == "o" and t[:1] in ("a", "o", "y"))):
            return False
        if t == "dy" and not (e or g[-2:] in ("ch", "sh") or x == "o" or not g):
            return False
        return any(w) and not (x in ("o", "od") and t[:1] == "o") and not (f == "" and not g and x == "" and t in ("dy", "s", "l", "r", "d"))

    def draw(self, slot):
        return self.rng.choices(self.parts[slot], self.weight[slot])[0]

    def new(self):
        while True:
            w = tuple(self.draw(k) for k in range(SLOTS))
            if self.legal(w):
                return w

    def change(self, w):
        """One part changed so that one sign differs; the word given back unchanged if no such change is hit on."""
        old = "".join(w)
        for _ in range(12):
            k = self.rng.randrange(SLOTS)
            x = w[:k] + (self.draw(k),) + w[k + 1:]
            if x != w and any(x) and self.legal(x) and one_sign_apart(old, "".join(x)):
                return x
        return w


STRAY = ("o", "e", "d", "l", "r", "s", "a", "y", "i", "ch")


def stray(w, rng):
    """One sign added, dropped or changed at any place in the word."""
    k = rng.choice([i for i in range(SLOTS) if w[i]])
    g, new = signs(w[k]), rng.choice(STRAY)
    i, u = rng.randrange(len(g) + 1), rng.random()
    g = g[:i] + [new] + g[i:] if u < .5 or i == len(g) else g[:i] + ([new] if u < .75 else []) + g[i + 1:]
    x = w[:k] + ("".join(g),) + w[k + 1:]
    return x if "".join(x) else w


def odds(p, shift):
    x = math.log(p / (1 - p)) + shift
    return 1 / (1 + math.exp(-x))


def respell(w, taste, place, often, S, rng):
    """The four spellings, each set by the page's taste, now and then left as it was."""
    f, g, e, x, t = w
    if g and rng.random() < often:
        for a, b in (("cth", "ckh"),):
            if g in (a, b):
                g = a if rng.random() < odds(taste[0], S["slide t"] * (place - .5)) else b
                break
        else:
            if "k" in g or "t" in g:
                g = g.replace("t", "k").replace("k", "t" if rng.random() < odds(taste[0], S["slide t"] * (place - .5)) else "k")
    if g in ("ch", "sh") and rng.random() < often:
        g = "sh" if rng.random() < odds(taste[1], S["slide sh"] * (place - .5)) else "ch"
    if e in ("e", "ee") and rng.random() < often:
        e = "ee" if rng.random() < taste[2] else "e"
    if t in ("ain", "aiin") and rng.random() < often:
        t = "aiin" if rng.random() < taste[3] else "ain"
    return (f, g, e, x, t)


def write(seed, settings=None):
    """-> {(page, line number): [words]} for every line of the page shape, labels and rings too."""
    S = {**SETTINGS, **(settings or {})}
    rng = random.Random(f"round 46 book {seed}")
    pages = json.loads(LAYOUT.read_text(encoding="utf-8"))["pages"]
    cards = {s: Card(PARTS[s], S["steep"], rng) for s in "AB"}
    past = {s: [] for s in "AB"}                                     # every word written in the style, in order
    page_past = {s: [] for s in "AB"}                                # the same, page by page
    slips, tastes, out = {}, {}, {}
    for s in "AB":                                                    # what the scribe already knows by heart: a few favourites
        known = [cards[s].new() for _ in range(S["favourites"])]
        past[s] = [w for r, w in enumerate(known) for _ in range(max(1, round(S["favourites"] / 2 / (r + 1))))]
    for p, sheet in zip(pages, sheets(pages)):
        s = p["language"] or "A"
        card, old = cards[s], past[s]
        key = (sheet, s)
        # ------------------------------------------------------------------ the slip and the taste of the page
        recent = [w for ws in page_past[s][-S["recent pages"]:] for w in ws] or old
        slip = []
        for _ in range(S["slip"][s]):
            u = rng.random()
            if key in slips and u < S["from sheet"]:
                w = rng.choice(slips[key])
            elif u > 1 - S["new on slip"][s]:
                w = card.new()
            elif u < S["from sheet"] + S["from recent"]:
                w = rng.choice(recent)
            else:
                w = rng.choice(old[-S["memory"][s]:])
            slip.append(w)
        slips.setdefault(key, slip)
        lean = [1 / (r + 1) ** S["slip lean"][s] for r in range(len(slip))]
        if key not in tastes:
            tastes[key] = [rng.gauss(0, 1) for _ in range(4)]
        a = S["sheet taste"]
        taste = [odds(m, S["page taste"][s] * sd * (math.sqrt(a) * z + math.sqrt(1 - a) * rng.gauss(0, 1))) for m, sd, z in zip(MEAN[s], SPREAD[s], tastes[key])]

        def pick(before, place, row, avoid=None):
            """Looks at a few words and takes one that goes well after the last sign."""
            got, w8 = [], []
            for _ in range(S["looked at"]):
                u, how, loose = rng.random(), S["change"][s], False
                w = rng.choice(written[-30:]) if written and u < S["look back"][s] else                     rng.choices(slip, lean)[0] if u < S["look back"][s] + S["use slip"][s] else None
                if w is None:
                    w, how, loose = old[-rng.randint(1, min(len(old), S["memory"][s]))], S["change old"][s], True
                was = w
                if rng.random() < S["fresh"][s]:
                    w = card.new()
                elif rng.random() < how:
                    w = card.change(w)
                if loose and rng.random() < S["odd"][s]:
                    w = stray(w, rng)
                same = w == was
                w = respell(w, taste, place, S["taste"], S, rng)
                text = "".join(w)
                a1 = first_sign(text)
                like = 0.0
                if before:
                    good = GOES_WELL.get(before, ())
                    like = S["tie"][s] * ((a1 in good) - (a1 == "q" and before != "y") * .8)
                if row and text == row[-1]:
                    like -= S["shy"]
                if avoid and a1 == avoid and rng.random() < S["avoid"][s] * 1.5:
                    like -= 6
                got.append((w, same))
                w8.append(math.exp(like))
            return rng.choices(got, w8)[0]
        # ------------------------------------------------------------------ the lines
        written, kept, above, fresh = [], [], None, True
        for l in p["lines"]:
            n = l["count"]
            if not n:
                continue
            if l["kind"][0] != "P":
                out[p["name"], l["number"]] = [other_word(card, slip, l["kind"][0] == "L", S, rng) for _ in range(n)]
                continue
            opens = bool(l["starts"]) or fresh
            fresh, row, before = False, [], None
            rest, phrase = None, []
            for j in range(n):
                if rest:                                               # the second half of a word written with a gap
                    row.append(rest)
                    before, rest = signs(rest)[-1], None
                    continue
                place = j / max(1, n - 1)
                if row and rng.random() < S["double"]:
                    row.append(row[-1])
                    continue
                if not phrase and rng.random() < S["phrase"] and len(old) > 2000:
                    i = rng.randrange(len(old) - 2)
                    phrase = [(x, True) for x in old[i:i + 2]]
                w, known = phrase.pop(0) if phrase else pick(before, place, row, above if j == 0 and not opens else None)
                text = "".join(w)
                if j == 0 and opens:
                    if rng.random() < S["tall"] and first_sign(text)[0] not in "ktpf":
                        text = ("pol" if rng.random() < S["pol"] and s == "B" else rng.choices("ptkf", (50, 22, 22, 6))[0]) + text.removeprefix("q")
                elif j == 0 and first_sign(text) not in ("d", "s", "y") and rng.random() < S["start mark"]:
                    marks = [m for m in "dsy" if m != above]
                    text = rng.choice(marks) + text.removeprefix("q")
                if j == n - 1 and n > 1 and rng.random() < S["m"][s]:
                    for e in ("aiin", "ain", "ar", "al", "or", "ol", "dy", "y"):
                        if text.endswith(e):
                            text = text[:len(text) - len(e)] + ("om" if e[0] == "o" else "am" if e[0] == "a" else e[:-1] + "am")
                            break
                if opens and w[2] == "":
                    text = "".join({"k": "p", "t": "f"}.get(c, c) if c in "kt" and rng.random() < S["first line p"][s] and text[i:i + 2] not in ("ke", "te") else c
                                   for i, c in enumerate(text))
                if 0 < j < n - 2 and w[0] and len(w[0]) < len(text) and text.startswith(w[0]) and rng.random() < S["gap"][s]:
                    text, rest = w[0], text[len(w[0]):]
                row.append(text)
                written.append(w)
                if (w[4] != "am" or s == "A") and (known or rng.random() < S["remember"][s]):   # in style B an m belongs to the line end: such words are not kept
                    old.append(w)
                    kept.append(w)
                before = signs(text)[-1]
            above = first_sign(row[0])
            out[p["name"], l["number"]] = row
        if written:
            page_past[s].append(kept)
    return out


def other_word(card, slip, label, S, rng):
    """A label or ring word: a pattern from the slip, changed. Labels are changed most; o in front is liked; no label opens with q."""
    w = rng.choice(slip)
    for _ in range(S["label changes"] if label else 1):
        w = card.change(w)
    if label:
        w = stray(w, rng)
    f = w[0]
    if f == "qo" and label:
        w = (rng.choice(("", "o")),) + w[1:]
    elif f == "" and w[1] and rng.random() < S["label o" if label else "ring o"]:
        w = ("o",) + w[1:]
    return "".join(w) or "o"


def rows(book):
    pages = json.loads(LAYOUT.read_text(encoding="utf-8"))["pages"]
    return [(p["name"], l["number"], book[p["name"], l["number"]]) for p in pages for l in p["lines"] if l["count"] and l["kind"][0] == "P"]


def save(book, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(f"{a}\t{b}\t{' '.join(c)}\n" for a, b, c in rows(book)), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    save(write(int(sys.argv[1])), sys.argv[2])
    got = [w for _a, _b, c in rows(write(int(sys.argv[1]))) for w in c]
    print(len(got), "words,", len(set(got)), "different")
