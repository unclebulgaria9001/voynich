"""Round 63, the scribe who starts from the letter, and a library of made-up books. Reads no page and no word list of the manuscript.

    python -X utf8 -I src/round63_scribe.py proof               # one book of each kind, read back
    python -X utf8 -I src/round63_scribe.py plan                # how many books the library will hold
    python -X utf8 -I src/round63_scribe.py library K OF [N]    # writes them to data/library63 (kept on this machine)

He has a table: each letter (or pair) has a few spellings, as real clerks' keys of 1395 to 1430 had. For the next letter he picks one of its
spellings, sooner one he has just used on the page, puts a front on it by habit, and writes it. Now and then he writes a word that says nothing.
The reader has only the page and the table: a word that is in the table says its letter; a word that is not, but can be cut into two that are, says two;
every other word says nothing. He checks each word by that rule, so nothing is ever misread.
"""
import gzip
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

ROOT = Path(__file__).resolve().parent.parent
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


def carrier(text, kind):
    """The part of a word that carries the letter."""
    if kind == "word":
        return text
    if kind == "ends":                                            # front and ending, whatever is in the middle
        m = HEART.search(text)
        return "-" + text if not m else text[:m.start()] + "|" + re.sub(r"^(?:cth|ckh|cph|cfh|ch|sh|[ktpfe])+", "", text[m.start():])
    return core(text)


def reads(text, table, kind):
    """What the reader takes from one written word."""
    c = carrier(text, kind)
    if c in table:
        return [table[c]]
    for k in range(len(text) - 2, 1, -1):
        a, b = carrier(text[:k], kind), carrier(text[k:], kind)
        if a in table and b in table:
            return [table[a], table[b]]
    return []


REAL = {"a": 3, "e": 4, "i": 4, "o": 3, "u": 3, "r": 2, "s": 2, "t": 2, "n": 2, "l": 2}      # about what keys of 1401 to 1430 have; others 1
SLOTS = {"core": (1, 2, 3, 4), "ends": (0, 4), "word": (0, 1, 2, 3, 4)}


def make_table(twin_words, units, spellings, kind, silent, rng, speak=0.0):
    """{style: ({carrier: unit}, {unit: [(word, weight)]})}. Spellings come from the scribe's own common words; the commonest go to the commonest units."""
    out, want = {}, Counter(units)
    for s in "AB":
        c, example = Counter(), {}
        for w in twin_words[s]:
            t = "".join(w)
            k = carrier(t, kind)
            if w[1] and t and (kind != "ends" or w[4]):
                c[k] += 1
                example.setdefault(k, w)
        cores = [k for k, _n in c.most_common()][silent:]
        many = {u: spellings if spellings else REAL.get(u, 1) for u in want}
        slots = sorted(((want[u] / many[u] * .8 ** i, u) for u in want for i in range(many[u])), reverse=True)     # clerks use the first spelling most
        table, spell = {}, {u: [] for u in want}
        if speak:                                                 # each spelling is a middle and ending he would use about that often anyway, so common words stay common
            total, whole, free, got = sum(c.values()), sum(x for x, _u in slots), sorted((n, k) for k, n in c.items()), []
            for share, _u in slots:
                goal = math.log(speak * total * share / whole)
                i = min(range(len(free)), key=lambda i: abs(math.log(free[i][0]) - goal))
                got.append(free.pop(i)[1])
            cores = got
        for (share, u), k in zip(slots, cores):
            table[k] = u
            spell[u].append((example[k], share))
        out[s] = (table, spell)
    return out


def read(book, key, kind="core", quiet=()):
    """What the reader gets. quiet: pages he is told to skip."""
    out, shape = [], {p["name"]: p for p in json.loads(LAYOUT.read_text(encoding="utf-8"))["pages"]}
    for name, p in shape.items():
        table, fresh = key[p["language"] or "A"][0], True
        for l in p["lines"]:
            if l["count"] and l["kind"][0] == "P":
                if name not in quiet:
                    for w in book[name, l["number"]][1 if l["starts"] or fresh else 0:]:
                        out += reads(w, table, kind)
                fresh = False
    return out


TRIES = 1500


def write(seed, settings=None, cut=None, keep=None, latin=(), code=None, tell=None, speak=0.0, kind="core", quiet=(), join=0.0, look=0.3, again=0.0):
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
    at, short, joined, recent = 0, 0, 0, []                                              # letters of the Latin written; words where he gave up looking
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
        written, recent = [], []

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
                table, spell = code[s] if code and p["name"] not in quiet else ({}, {})
                skip = j == 0 and opens                           # the first word of a paragraph says nothing
                wants = bool(table) and not skip and at < len(latin) and rng.random() < speak
                for turn in range(TRIES):
                    rest = None
                    w, known = phrase.pop(0) if phrase and not wants and turn == 0 else pick(before, last, j / max(1, n - 1), row, above if j == 0 and not opens else None)
                    if wants:                                     # from the letter to one of its spellings
                        ways = spell[latin[at]]
                        near = [x for x in ways if x[0] in recent[-40:]] if rng.random() < look else []
                        put = rng.choices([x[0] for x in near or ways], [x[1] for x in near or ways])[0]
                        w, known = tuple(put[i] if i in SLOTS[kind] else w[i] for i in range(5)), False
                        chosen = put
                        if again and turn < 40 and rng.random() < again:      # a whole word from this page or its slip that says the letter
                            same = [x for x in written[-60:] + slip if table.get(carrier("".join(x), kind)) == latin[at]]
                            if same:
                                w = rng.choice(same[-12:] if rng.random() < .5 else same)
                                chosen = next((x[0] for x in ways if carrier("".join(x[0]), kind) == carrier("".join(w), kind)), put)
                    text = "".join(w)
                    if j == 0 and opens:
                        if rng.random() < S["tall"] and first_sign(text)[0] not in "ktpf":
                            text = ("pol" if s == "B" and rng.random() < S["pol"] else rng.choices("ptkf", (50, 22, 22, 6))[0]) + text.removeprefix("q")
                    elif j == 0 and first_sign(text) not in ("d", "s", "y") and rng.random() < S["start mark"]:
                        text = rng.choice([m for m in "dsy" if m != above]) + text.removeprefix("q")
                    if not wants and j == n - 1 and n > 1 and rng.random() < of("m", s):
                        for e in ("aiin", "ain", "ar", "al", "or", "ol", "dy", "y"):
                            if text.endswith(e):
                                text = text[:len(text) - len(e)] + ("om" if e[0] == "o" else "am" if e[0] == "a" else e[:-1] + "am")
                                break
                    if opens and w[2] == "":
                        text = "".join({"k": "p", "t": "f"}.get(c, c) if c in "kt" and rng.random() < S["first line p"] and text[i:i + 2] not in ("ke", "te") else c
                                       for i, c in enumerate(text))
                    if not wants and 0 < j < n - 1 and rng.random() < S["lone"]:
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
                    says = [x for t in ([] if skip else [text]) + ([rest] if rest else []) for x in reads(t, table, kind)]
                    if says == list(latin[at:at + len(says)]) and (bool(says) == wants or turn > TRIES // 2):
                        break
                else:
                    text = next(t for t, _n in used[s].most_common() if not reads(t, table, kind))
                    rest, w, known, says = None, ("", "", "", "", text), False, []
                    short += 1
                if wants and says:
                    recent.append(chosen)
                at += len(says)
                if rest and cut is not None:
                    cut.append((s, text, rest))
                row.append(text)
                used[s][text] += 1
                if any(w[:4]):
                    written.append(w)
                if any(w[:4]) and (w[4] != "am" or s == "A") and (known or rng.random() < of("remember", s)):   # in style B an m belongs to the line end
                    old.append(w)
                if keep is not None and any(w[1:4]):
                    keep[s].append(w)
                before, last = signs(text)[-1], w
            above = first_sign(row[0])
            i = 1 if opens else 0
            while join and i < len(row) - 1:                      # two words run together, only where the reader still gets the same
                both = row[i] + row[i + 1]
                if rng.random() < join and len(both) <= 11 and reads(both, table, kind) == reads(row[i], table, kind) + reads(row[i + 1], table, kind):
                    row[i:i + 2] = [both]
                    joined += 1
                i += 1
            out[p["name"], l["number"]] = row
    if tell is not None:
        tell.update(letters=at, gave_up=short, joined=joined)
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


def units_of(text, unit):
    """Latin letters, or common pairs where they fit and letters elsewhere."""
    if unit == "letter":
        return list(text)
    pairs = {p for p, _n in Counter(text[i:i + 2] for i in range(len(text) - 1)).most_common(40)}
    out, i = [], 0
    while i < len(text):
        n = 2 if text[i:i + 2] in pairs else 1
        out.append(text[i:i + n])
        i += n
    return out


BANK = ROOT.parent / "cipher-bank/books/texts"
TEXTS = {"plants": "latin_0077_plants_pliny", "medicine": "latin_0030_medicine_celsus", "recipes": "latin_0400_cookery", "herbal verse": "latin_1070_herbal_verse",
         "shorthand medicine": "latin_1250_medicine_shorthand", "shorthand school": "latin_1300_school_shorthand"}
BASE = {"text": "plants", "order": "latin", "speak": .5, "spellings": 0, "unit": "letter", "carrier": "core", "split": .42, "join": 0.0, "silent": 0,
        "where": "all", "look": .3, "doubles": "kept"}
CHOICES = {"text": list(TEXTS), "order": ["latin", "shuffled"], "speak": [.1, .25, .5, .7, .9], "spellings": [0, 3, 9], "unit": ["letter", "pair"],
           "carrier": ["core", "ends", "word"], "split": [0.0, .42, .8], "join": [0.0, .05, .15], "silent": [0, 12, 40],
           "where": ["all", "style A", "style B", "half the pages", "a quarter in one block"], "look": [0.0, .3, .8], "doubles": ["kept", "dropped"]}


def plain(name):
    t = "".join(c for c in next(p for p in (BANK / f"{TEXTS[name]}.txt", ROOT / "data/compare" / f"{TEXTS[name]}.txt") if p.exists()).read_text(encoding="utf-8").lower() if c.isalpha())
    return "".join({"w": "uu", "j": "i", "k": "c", "y": "i", "z": "s", "v": "u"}.get(c, c) for c in t)


def one_book(seed, how):
    """-> (book, table, units sent, pages to skip, notes)"""
    rng = random.Random(f"round 63 library {seed}")
    pages = json.loads(LAYOUT.read_text(encoding="utf-8"))["pages"]
    text = plain(how["text"])
    i = rng.randrange(len(text))
    text = (text[i:] + text[:i]) * (1 + 60000 // len(text))
    text = text[:60000]
    if how["doubles"] == "dropped":
        text = re.sub(r"(.)\1", r"\1", text)
    units = units_of(text, how["unit"])
    rare = {u for u, n in Counter(units).items() if n < 20}      # a few signs too rare to have a place in the table
    units = [u for u in units if u not in rare]
    if how["order"] == "shuffled":                               # the same scribe and table with nothing to say
        rng.shuffle(units)
    names = [p["name"] for p in pages]
    quiet = {"all": [], "style A": [p["name"] for p in pages if p["language"] == "B"], "style B": [p["name"] for p in pages if p["language"] != "B"],
             "half the pages": rng.sample(names, len(names) // 2), "a quarter in one block": []}[how["where"]]
    if how["where"] == "a quarter in one block":
        k = rng.randrange(len(names) * 3 // 4)
        quiet = names[:k] + names[k + len(names) // 4:]
    twin = {"A": [], "B": []}
    S = {"split": how["split"], **how.get("dials", {})}
    write(seed, S, keep=twin)
    table, tell = make_table(twin, units, how["spellings"], how["carrier"], how["silent"], rng, how["speak"] if how.get("match") else 0.0), {}
    if any(not v for s in "AB" for v in table[s][1].values()):
        raise ValueError("a letter has no spelling")
    book = write(seed, S, latin=units, code=table, tell=tell, speak=how["speak"], kind=how["carrier"], quiet=set(quiet), join=how["join"], look=how["look"], again=how.get("again", 0.0))
    return book, table, units[:tell["letters"]], quiet, tell


def plan():
    """Books: the base and every single change six times (each start number used by all), then 300 mixes of choices taken by chance."""
    jobs = []
    kinds = [dict(BASE)] + [{**BASE, k: v} for k, vs in CHOICES.items() for v in vs if v != BASE[k]]
    for n in range(6):
        jobs += [("one change", 66000 + n, k) for k in kinds]
    rng = random.Random("round 63 mixes")
    for n in range(300):
        jobs.append(("mix", 67000 + n, {k: rng.choice(v) for k, v in CHOICES.items()}))
    return jobs


def library(k, of, most):
    out = ROOT / "data/library63"
    out.mkdir(parents=True, exist_ok=True)
    for n, (group, seed, how) in enumerate(plan()[:most]):
        path = out / f"{n:04}.json.gz"
        if n % of != k or path.exists():
            continue
        try:
            book, table, sent, quiet, tell = one_book(seed, how)
        except ValueError as e:
            path.write_bytes(gzip.compress(json.dumps({"n": n, "group": group, "seed": seed, "how": how, "failed": str(e)}).encode()))
            continue
        right = read(book, table, how["carrier"], set(quiet)) == sent
        path.write_bytes(gzip.compress(json.dumps({"n": n, "group": group, "seed": seed, "how": how, "units": len(sent), "read back right": right, **{x: tell[x] for x in ("gave_up", "joined")},
                         "sent": sent, "table": {s: table[s][0] for s in "AB"}, "pages with nothing": quiet, "lines": [[p, l, ws] for (p, l), ws in book.items()]}, ensure_ascii=False).encode()))


if __name__ == "__main__":
    if sys.argv[1] == "plan":
        print(Counter(g for g, _s, _h in plan()))
    elif sys.argv[1] == "library":
        library(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else None)
    else:
        import time
        for change in [{}] + [{k: v} for k, vs in CHOICES.items() for v in vs if v != BASE[k]]:
            t = time.time()
            how = {**BASE, **change}
            try:
                book, table, sent, quiet, tell = one_book(7, how)
            except ValueError as e:
                print(change, e, flush=True)
                continue
            got = read(book, table, how["carrier"], set(quiet))
            ws = [w for _p, _l, x in rows(book) for w in x]
            print(change, "| units", len(sent), "| right", got == sent, "| gave up", tell["gave_up"], "| joined", tell["joined"], "| words", len(ws), "different", len(set(ws)), "|", round(time.time() - t), "s |", "".join(got[:40]), flush=True)
