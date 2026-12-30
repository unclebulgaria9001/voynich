"""Round 63, the scribe who chooses: a book that hides real Latin, written with every habit of the no-message writer (src/round46_make3.py).
Made-up books only; reads no page and no word list of the manuscript.

    python -X utf8 -I src/round63_make.py proof              # write, read back, compare letter by letter

The rule by hand:
  1. The key is a table. A word's middle and ending (all from its first tall sign, ch, sh or e on) stand for one Latin letter. Common letters
     have more middles and endings than rare ones. A word that is not in the table says nothing.
  2. He thinks of a word by his habits. If it says nothing, he writes it. If it speaks, he goes on thinking of words by the same habits until
     one says the letter he needs.
  3. The first word of a paragraph, labels and rings say nothing.
The reader needs only the page and the table. "speak" is the share of words in the table: more Latin, or more freedom.
"""
import json
import math
import random
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import round46_make as one  # noqa: E402
from collections import Counter  # noqa: E402

from round46_make import LAYOUT, Card, first_sign, odds, sheets, signs, stray  # noqa: E402

rows, save = one.rows, one.save
GOES_WELL = one.GOES_WELL
PARTS = {"A": one.PARTS["A"], "B": (["", "o", "qo", "d", "l", "y", "s"], *one.PARTS["B"][1:])}      # style B: "o" before "qo", which came too often
MEAN = {"A": (.40, .27, .36, .84), "B": (.332, .32, .36, .628)}              # published page averages: t, sh, two e, aiin (PAGETAIL.md, CURRIER-A.md)
SETTINGS = {
    "steep": 1.5,                         # how strongly the first parts on the card are liked
    "bare": 1.45,                         # how much more an empty part is liked: above 1 gives short words
    "heart size": 320,                    # the words known by heart; the second is used half as often as the first, the third a third as often ...
    "use heart": 0.34,                    # share of words that come from them
    "use slip": 0.68,                     # share of the others that come from the page's slip; the rest come from anywhere he wrote before in the style
    "slip": 42,                           # patterns on the slip
    "from sheet": 0.73,                   # share of the slip taken from the slip of the sheet's other leaf
    "new on slip": 0.2,                   # share of it made new
    "look back": {"A": 0.37, "B": 0.22},  # he writes one of the last words again instead
    "change": {"A": 0.61, "B": 0.41},     # chance that a word from the slip, the past or the last few gets one part changed
    "odd": 0.65,                          # chance that a changed word also gets a stray sign
    "remember": 0.23,                     # chance that a changed word is thought of again
    "tie": 1.8,                           # last sign before first sign
    "shy": 0.4,                           # against writing the same word twice running
    "echo end": 0.47,                     # he likes a word that ends like the one before
    "phrase": 0.014,                      # two words running copied from anywhere before
    "split": 0.42,                        # a word written with a gap in it, where both pieces are words he already uses
    "one-sign piece": 0.06,               # how often a piece may be one of the lone fronts below; at other times both are longer words
    "lone": 0.014,                        # a word that is only a front: s most, then y, o, qo and d
    "page taste": {"A": 0.39, "B": 0.84}, # how far pages differ in the four spellings
    "slide": 1.5,                         # sh to the left, t to the right
    "start mark": 0.44,                   # d, s or y put before the first word of a line
    "avoid": 0.22,                        # the first sign of the line above is avoided
    "m": {"A": 0.09, "B": 0.22},          # last word closed with m
    "tall": 0.9,                          # tall sign before a paragraph's first word
    "pol": 0.071,                         # that sign is pol
    "first line p": 0.6,                  # p and f for k and t on first lines
    "label o": 0.38,                      # labels and rings open with o
    "echo front": 0.0, "rhythm": 0.0}     # not part of the method, for trials only: a word that starts like the one before; short after long, long after short
LONE = ("s", "y", "o", "qo", "d")           # used 1, 1/4, 1/9, 1/16 and 1/25 as often
USED = 3                                    # a word he already uses
NEAR = 12                                   # how many of the last words he may look back at
LOOKS = 5                                   # words looked at before one is taken


def flat(S):
    """How many numbers the settings hold."""
    return sum(len(v) if isinstance(v, dict) else 1 for v in S.values())


def respell(w, taste, place, slide, rng):
    f, g, e, x, t = w
    if g in ("cth", "ckh"):
        g = "cth" if rng.random() < odds(taste[0], slide * (place - .5)) else "ckh"
    elif "k" in g or "t" in g:
        g = g.replace("t", "k").replace("k", "t" if rng.random() < odds(taste[0], slide * (place - .5)) else "k")
    elif g in ("ch", "sh"):
        g = "sh" if rng.random() < odds(taste[1], -slide * (place - .5)) else "ch"
    if e in ("e", "ee"):
        e = "ee" if rng.random() < taste[2] else "e"
    if t in ("ain", "aiin"):
        t = "aiin" if rng.random() < taste[3] else "ain"
    return (f, g, e, x, t)


HEART = re.compile(r"cth|ckh|cph|cfh|ch|sh|[ktpfe]")


def core(text):
    """The middle and ending of a word; p counts as k and f as t."""
    m = HEART.search(text)
    return text[m.start():].replace("p", "k").replace("f", "t") if m else "-" + text


def make_key(twin, latin, speak, style, silent=0):
    """The table {style: {core: letter}}, made from the scribe's own habits (a book of his with no message) and the counts of Latin letters."""
    out, want = {}, Counter(latin)
    for s in "AB":
        c = Counter(core(w) for (p, _l), ws in twin.items() if style[p] == s for w in ws)
        cores = [(k, n) for k, n in c.most_common() if n >= 8]
        cores = cores[silent:]                                    # trial: the commonest middles and endings say nothing
        random.Random(f"round 63 table {s}").shuffle(cores)       # not the commonest first: with few speaking words every letter still needs one
        room, total, got = speak * c.total(), 0, []
        for k, n in cores:
            if total + n <= room:
                got.append((k, n))
                total += n
        need = {x: total * n / want.total() for x, n in want.items()}
        out[s] = {}
        for k, n in sorted(got, key=lambda x: -x[1]):             # the letter that is furthest behind gets the next commonest core
            x = max(need, key=need.get)
            out[s][k] = x
            need[x] -= n
        for x in want:                                            # a letter still without one takes the rarest core of the letter that has most
            if x not in out[s].values():
                has = Counter(out[s].values()).most_common(1)[0][0]
                out[s][[k for k, _n in sorted(got, key=lambda y: y[1]) if out[s][k] == has][0]] = x
    return out


def read(book, key):
    """What the reader gets: the letters, from the written words and the table alone."""
    out, shape = [], {p["name"]: p for p in json.loads(LAYOUT.read_text(encoding="utf-8"))["pages"]}
    for name, p in shape.items():
        table, fresh = key[p["language"] or "A"], True
        for l in p["lines"]:
            if l["count"] and l["kind"][0] == "P":
                ws = book[name, l["number"]]
                out += [table[core(w)] for w in ws[1 if l["starts"] or fresh else 0:] if core(w) in table]
                fresh = False
    return "".join(out)


TRIES = 1500


def write(seed, settings=None, cut=None, latin="", code=None, tell=None):
    """-> {(page, line number): [words]} for every line of the page shape, labels and rings too.
    cut: a list that is given every word written with a gap, as (style, first piece, second piece)."""
    S = {**SETTINGS, **(settings or {})}
    of = lambda k, s: S[k][s] if isinstance(S[k], dict) else S[k]  # noqa: E731
    rng = random.Random(f"round 46 third method, book {seed}")
    pages = json.loads(LAYOUT.read_text(encoding="utf-8"))["pages"]
    cards = {s: Card(PARTS[s], S["steep"], rng) for s in "AB"}
    for c in cards.values():
        c.weight = [[w * (S["bare"] if x == "" else 1) for x, w in zip(ps, ws)] for ps, ws in zip(c.parts, c.weight)]
    heart = {}
    for s in "AB":
        heart[s] = []
        while len(heart[s]) < S["heart size"]:
            w = cards[s].new()
            if w not in heart[s]:
                heart[s].append(w)
    lean, total = [], 0.0
    for r in range(S["heart size"]):
        total += 1 / (r + 1)
        lean.append(total)
    past = {s: [] for s in "AB"}
    used = {s: Counter() for s in "AB"}
    slips, tastes, out = {}, {}, {}
    at, short = 0, 0                                              # letters of the Latin written; words where he gave up looking
    for p, sheet in zip(pages, sheets(pages)):
        s = p["language"] or "A"
        card, old, key = cards[s], past[s], (sheet, s)
        slip = []
        for _ in range(S["slip"]):
            u = rng.random()
            slip.append(rng.choice(slips[key]) if key in slips and u < S["from sheet"] else card.new() if not old or u > 1 - of("new on slip", s) else rng.choice(old))
        slips.setdefault(key, slip)
        if key not in tastes:
            sd = of("page taste", s)
            tastes[key] = [rng.gauss(0, sd) for _ in range(4)]
        taste = [odds(m, z) for m, z in zip(MEAN[s], tastes[key])]
        written = []

        def pick(before, last, place, row, avoid):
            got, w8 = [], []
            for _ in range(LOOKS):
                u, keep = rng.random(), True
                if u < of("use heart", s):
                    w = rng.choices(heart[s], cum_weights=lean)[0]
                else:
                    near = written and rng.random() < of("look back", s)     # he looks back at one of the last words
                    w = rng.choice(written[-NEAR:]) if near else rng.choice(slip) if not old or rng.random() < S["use slip"] else rng.choice(old)
                    if rng.random() < of("change", s):
                        w, keep = card.change(w), False
                        if rng.random() < of("odd", s):
                            w = stray(w, rng)
                w = respell(w, taste, place, S["slide"], rng)
                text = "".join(w)
                a, like = first_sign(text), 0.0
                if before:
                    like = of("tie", s) * ((a in GOES_WELL.get(before, ())) - (a == "q" and before != "y") * .8)
                    if last and text != row[-1]:
                        like += S["echo end"] * (w[4] == last[4]) + S["echo front"] * (w[0] == last[0])
                        like += S["rhythm"] * ((len(signs(text)) <= 3) != (len(signs(row[-1])) <= 3))
                if row and text == row[-1]:
                    like -= S["shy"]
                if a == avoid and rng.random() < S["avoid"]:
                    like -= 6
                got.append((w, keep))
                w8.append(math.exp(like))
            return rng.choices(got, w8)[0]
        above, fresh = None, True
        for l in p["lines"]:
            n = l["count"]
            if not n:
                continue
            if l["kind"][0] != "P":
                out[p["name"], l["number"]] = [other_word(card, slip, l["kind"][0] == "L", S, rng) for _ in range(n)]
                continue
            opens = bool(l["starts"]) or fresh
            fresh, row, before, rest, phrase, last = False, [], None, None, [], None
            for j in range(n):
                if rest:                                             # the second half of a word written with a gap
                    row.append(rest)
                    used[s][rest] += 1
                    before, rest = signs(rest)[-1], None
                    continue
                if not phrase and len(old) > 2000 and rng.random() < S["phrase"]:
                    i = rng.randrange(len(old) - 2)
                    phrase = [(x, True) for x in old[i:i + 2]]
                table = code[s] if code else {}
                first = gap = None
                for turn in range(TRIES):
                    rest = None
                    w, known = phrase.pop(0) if phrase and first is None else pick(before, last, j / max(1, n - 1), row, above if j == 0 and not opens else None)
                    text = "".join(w)
                    if j == 0 and opens:
                        if rng.random() < S["tall"] and first_sign(text)[0] not in "ktpf":
                            text = ("pol" if s == "B" and rng.random() < S["pol"] else rng.choices("ptkf", (50, 22, 22, 6))[0]) + text.removeprefix("q")
                    elif j == 0 and first_sign(text) not in ("d", "s", "y") and rng.random() < S["start mark"]:
                        text = rng.choice([m for m in "dsy" if m != above]) + text.removeprefix("q")
                    if j == n - 1 and n > 1 and rng.random() < of("m", s):
                        for e in ("aiin", "ain", "ar", "al", "or", "ol", "dy", "y"):
                            if text.endswith(e):
                                text = text[:len(text) - len(e)] + ("om" if e[0] == "o" else "am" if e[0] == "a" else e[:-1] + "am")
                                break
                    if opens and w[2] == "":
                        text = "".join({"k": "p", "t": "f"}.get(c, c) if c in "kt" and rng.random() < S["first line p"] and text[i:i + 2] not in ("ke", "te") else c
                                       for i, c in enumerate(text))
                    if 0 < j < n - 1 and rng.random() < S["lone"]:
                        w = ("", "", "", "", rng.choices(LONE, [1 / (k + 1) ** 2 for k in range(len(LONE))])[0])
                        text, known = w[4], False
                    elif 0 < j < n - 2 and rng.random() < S["split"]:
                        g = signs(text)
                        least = 1 if rng.random() < S["one-sign piece"] else 2
                        piece = lambda t: used[s]["".join(t)] >= USED and (least == 1 if "".join(t) in LONE else len(t) > 1)  # noqa: B023, E731
                        cuts = [k for k in range(1, len(g)) if piece(g[:k]) and piece(g[k:])]
                        if cuts:
                            k = rng.choice(cuts)
                            text, rest = "".join(g[:k]), "".join(g[k:])
                    says = [table[core(t)] for t in ([] if j == 0 and opens else [text]) + ([rest] if rest else []) if core(t) in table]
                    if first is None:
                        first, gap = len(says), bool(rest)
                    # first the same kind of word he thought of; then, for a word with a gap, any that keeps the gap; then any that fits
                    if ((len(says) == first and bool(rest) == gap) or (turn > (200 if gap else TRIES // 2) and bool(rest) == gap) or turn > TRIES // 2) and "".join(says) == latin[at:at + len(says)]:
                        break
                else:                                              # never leaves a wrong letter: a word that says nothing
                    text = next(t for t, _n in used[s].most_common() if core(t) not in table)
                    rest, w, known, says = None, ("", "", "", "", text), False, []
                    short += 1
                at += len(says)
                if rest and cut is not None:
                    cut.append((s, text, rest))
                row.append(text)
                used[s][text] += 1
                if any(w[:4]):
                    written.append(w)
                if any(w[:4]) and (w[4] != "am" or s == "A") and (known or rng.random() < of("remember", s)):   # in style B an m belongs to the line end
                    old.append(w)
                before, last = signs(text)[-1], w
            above = first_sign(row[0])
            out[p["name"], l["number"]] = row
    if tell is not None:
        tell.update(letters=at, gave_up=short)
    return out


def other_word(card, slip, label, S, rng):
    """A label or ring word: a pattern from the slip, changed. Labels are changed most; o in front is liked; no label opens with q."""
    w = rng.choice(slip)
    for _ in range(2 if label else 1):
        w = card.change(w)
    if label:
        if rng.random() < S["odd"]:
            w = stray(w, rng)
        if w[0] == "qo":
            w = (rng.choice(("", "o")),) + w[1:]
    if w[0] == "" and w[1] and rng.random() < S["label o"]:
        w = ("o",) + w[1:]
    return "".join(w) or "o"


def message_book(seed, speak, name, settings=None, silent=0):
    """-> (book, key, Latin written, notes). The twin is the same scribe's book with no message."""
    import naibbe_check as nc
    style = {p["name"]: p["language"] or "A" for p in json.loads(LAYOUT.read_text(encoding="utf-8"))["pages"]}
    text = nc.latin(name).replace("y", "i").replace("z", "s")
    i = random.Random(f"round 63 start {seed}").randrange(len(text))
    text = (text[i:] + text[:i])
    text = text * (1 + 50000 // len(text))
    key, tell = make_key(write(seed, settings), text, speak, style, silent), {}
    book = write(seed, settings, latin=text, code=key, tell=tell)
    return book, key, text[:tell["letters"]], tell


if __name__ == "__main__":
    import time
    import naibbe_check as nc
    from round46_make3 import write as old
    if sys.argv[1] == "proof":
        assert write(7) == old(7), "with no message it must be the old writer, word for word"
        print("no message: the same book as the old writer")
        for speak in (.25, .5, .75):
            t = time.time()
            book, key, sent, tell = message_book(7, speak, nc.NAMES[0])
            got = read(book, key)
            print("speak", speak, "| letters", len(sent), "| read back right", got == sent, "| gave up", tell["gave_up"], "| table", {k: len(v) for k, v in key.items()}, "|", round(time.time() - t), "s |", got[:60], flush=True)
    else:                                                        # habits K OF OUT speak ...
        import round46_habits3 as h3
        k, of, path = int(sys.argv[2]), int(sys.argv[3]), Path(sys.argv[4])
        jobs = [(float(x), seed) for seed in range(63001, 63007) for x in sys.argv[5:]]
        with path.open("w", encoding="utf-8", newline="") as f:
            for n, (speak, seed) in enumerate(jobs):
                if n % of == k:
                    if speak:
                        book, key, sent, tell = message_book(seed, speak, nc.NAMES[seed % 3])
                        ok = read(book, key) == sent
                    else:
                        book, sent, ok, tell = write(seed), "", True, {"gave_up": 0}
                    f.write(json.dumps({"how": f"speak {speak}", "seed": seed, "letters": len(sent), "right": ok, "gave_up": tell["gave_up"], "habits": h3.habits(book)}) + chr(10))
                    f.flush()
