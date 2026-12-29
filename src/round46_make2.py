"""Round 46, the second no-message method. Fewer settings than the first (src/round46_make.py, left as it was). Reads no page and no word list of the manuscript.

    python -X utf8 -I src/round46_make2.py 1 out.tsv        # one book, start number 1: page, line, words

It takes the empty page shape and the published sizes of habits, as the first method did. What is new:

  the words known by heart   one fixed list for each style, made from the card before the book starts. The commonest words come from it.
                             It is a list of single words. There is no table of word pairs anywhere.
  the page's own words       a slip of new patterns for each page, partly taken from the other leaf of the sheet
  how two words go together  by their shape only: the last sign before the first sign, the same word twice, and an ear for the
                             ending of the word just written ("echo end")
"""
import json
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import round46_make as one  # noqa: E402
from round46_make import LAYOUT, Card, first_sign, odds, sheets, signs, stray  # noqa: E402

rows, save = one.rows, one.save
PARTS, GOES_WELL = one.PARTS, one.GOES_WELL
MEAN = {"A": (.40, .27, .36, .84), "B": (.332, .32, .36, .628)}              # published page averages: t, sh, two e, aiin (PAGETAIL.md, CURRIER-A.md)
SETTINGS = {
    "steep": 1.5,                 # how strongly the first parts on the card are liked
    "bare": 1.6,                  # how much more an empty part is liked: above 1 gives short words
    "heart size": 320,            # the words known by heart; the second is used half as often as the first, the third a third as often ...
    "use heart": 0.33,            # share of words that come from them
    "use slip": 0.68,             # share of the others that come from the page's slip; the rest come from anywhere he wrote before in the style
    "slip": 42,                   # patterns on the slip
    "from sheet": 0.73, "new on slip": 0.2,
    "look back": {"A": 0.37, "B": 0.24},      # he writes one of the last words again instead
    "change": {"A": 0.61, "B": 0.39},         # chance that a word from the slip, the past or the last few gets one part changed
    "odd": 0.65,                  # chance that a changed word also gets a stray sign
    "remember": 0.23,             # chance that a changed word is thought of again
    "tie": 1.7,                   # last sign before first sign
    "shy": 0.5,                   # against writing the same word twice running
    "echo end": 0.47,             # he likes a word that ends like the one before
    "phrase": 0.014,              # two words running copied from anywhere before
    "gap": 0.12,                  # a word written with a gap after its front, so that it stands as two
    "page taste": {"A": 0.39, "B": 0.84},     # how far pages differ in the four spellings
    "slide": 1.5,                 # sh to the left, t to the right
    "start mark": 0.44, "avoid": 0.22, "m": {"A": 0.1, "B": 0.22},
    "tall": 0.9, "pol": 0.071, "first line p": 0.65, "label o": 0.38}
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


def write(seed, settings=None):
    """-> {(page, line number): [words]} for every line of the page shape, labels and rings too."""
    S = {**SETTINGS, **(settings or {})}
    of = lambda k, s: S[k][s] if isinstance(S[k], dict) else S[k]  # noqa: E731
    rng = random.Random(f"round 46 second method, book {seed}")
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
    slips, tastes, out = {}, {}, {}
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
                        like += S["echo end"] * (w[4] == last[4])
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
                    before, rest = signs(rest)[-1], None
                    continue
                if not phrase and len(old) > 2000 and rng.random() < S["phrase"]:
                    i = rng.randrange(len(old) - 2)
                    phrase = [(x, True) for x in old[i:i + 2]]
                w, known = phrase.pop(0) if phrase else pick(before, last, j / max(1, n - 1), row, above if j == 0 and not opens else None)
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
                if 0 < j < n - 2 and w[0] and len(w[0]) < len(text) and text.startswith(w[0]) and rng.random() < S["gap"]:
                    text, rest = w[0], text[len(w[0]):]
                row.append(text)
                written.append(w)
                if (w[4] != "am" or s == "A") and (known or rng.random() < of("remember", s)):   # in style B an m belongs to the line end
                    old.append(w)
                before, last = signs(text)[-1], w
            above = first_sign(row[0])
            out[p["name"], l["number"]] = row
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


if __name__ == "__main__":
    save(write(int(sys.argv[1])), sys.argv[2])
