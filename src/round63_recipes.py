"""Round 63, practice books that follow real cipher keys of 1379 to 1440. Made-up books only; reads NO manuscript text.

    python -X utf8 -I src/round63_recipes.py make [K OF]     # write the books to data/library63p (restart safe: a book on disk is kept)
    python -X utf8 -I src/round63_recipes.py proof           # read every book back with its own true table; load each with the search's loader
    python -X utf8 -I src/round63_recipes.py close           # the scribe's closeness measure, each kind beside the plain half-words book
    python -X utf8 -I src/round63_recipes.py table           # work/par/r1400/BOOKS.md

The scribe (round63_scribe) is imported and left unchanged. His writer already takes any list of units, and checks every word he writes by
the reader's rule, so a unit may be one letter, several letters ("qua", "ll", "et"), a code word, a null or a space. What is new here:
the units of each recipe in data/ciphers1400_recipes.json and the way the Latin is cut into them (longest match first: code words, short
words and shorthand marks, syllables, doubled letters, single letters), a table maker that takes a number of spellings for each unit, signs
made of two strokes that are also signs alone (U4), two alphabets in turn (A1), spaces dropped and cut again (P1), and the owner's two
kinds with signs for "space between Latin words" (SP1) and also "end of sentence" (SP2).

What a book file holds, beside the scribe's usual fields:
  "table"        {style: {carrier: first letter of its unit}}: what the search's own "right" count reads. Nulls, spaces and sentence ends are left
                 out, so they count as silent; a many-letter unit counts by its first letter (the recipes' own rule for judging).
  "table full"   {style: {carrier: unit}}, "unit types" {unit: type}, "unit letters" {unit: the letters it carries}.
  "carries"      [[page, line, [[units of word 1], [units of word 2], ...]]], word by word as written: what each word says to a reader with
                 the true table (none, one, or two units; a unit may hold several letters).
  "hidden"       the Latin as hidden, after the recipe's own rule (spaces as " ", sentence ends as "."), only the part the book holds.
  P1 only: "true lines" [[page, line, the words before the spaces were dropped]]; "carries" there is given for those words.
"""
import gzip
import json
import math
import random
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import round63_scribe as sc  # noqa: E402

ROOT = sc.ROOT
OUT = ROOT / "data/library63p"
WORK = ROOT / "work/par/r1400"
RECIPES = {r["id"]: r for r in json.loads((ROOT / "data/ciphers1400_recipes.json").read_text(encoding="utf-8"))["recipes"]}
LETTERS = "abcdefghilmnopqrstux"
VOWELS = "aeiou"
KINDS = ["L1", "V1", "U1", "U2", "U3", "U4", "S1", "P1", "A1", "SP1", "SP2"]
QUARTER = ("V1", "U2", "SP1", "SP2")
FIRST = 96000                                          # start numbers: 96000 upward, a block of 100 for each kind
HOW = {**sc.BASE, "match": True, "again": .2}           # the settings of the books the search was proved on
S1_STRENGTH = {"bar": .6, "cut": .5}                    # the middle of the recipe's three strengths
SPACE_SIGNS, SENTENCE_SIGNS = 3, 3                      # the owner's "small set" of words for a space, and for a sentence end
TYPES = ("letter", "doubled letter", "syllable", "short word or shorthand mark", "code word", "null", "space", "sentence end")


# ---------------------------------------------------------------- the Latin

def latin_words(name, rng, letters=60000):
    """The scribe's own text, as words (the scribe's letter rules), from a place chosen by chance, about `letters` letters long."""
    path = next(p for p in (sc.BANK / f"{sc.TEXTS[name]}.txt", ROOT / "data/compare" / f"{sc.TEXTS[name]}.txt") if p.exists())
    swap = {"w": "uu", "j": "i", "k": "c", "y": "i", "z": "s", "v": "u"}
    words = ["".join(swap.get(c, c) for c in w) for w in re.findall(r"[a-z]+", path.read_text(encoding="utf-8").lower())]
    i = rng.randrange(len(words))
    words = words[i:] + words[:i]
    out, n = [], 0
    while n < letters:
        out.append(words[len(out) % len(words)])
        n += len(out[-1])
    return out


def sentence_lengths():
    """Sentence lengths in words from the one Latin text we hold with its stops (Isidore). Our usual text has no stops, so sentence ends in
    it are placed by chance with these lengths."""
    t = (sc.BANK / "latin_0630_plants_medicine_isidore.txt").read_text(encoding="utf-8")
    return [n for n in (len(re.findall(r"[^\W\d_]+", x)) for x in re.split(r"[.?!]", t)) if n]


# ---------------------------------------------------------------- a key: its units and how the Latin is cut into them

class Key:
    def __init__(self):
        self.many, self.type, self.letters = {}, {}, {}
        self.code, self.word_marks, self.start, self.end, self.inner = {}, {}, [], [], {}
        self.nulls, self.null_rate = [], 0.0

    def add(self, unit, spellings, typ, letters):
        self.many[unit], self.type[unit], self.letters[unit] = spellings, typ, letters

    def cut(self, word):
        """One Latin word -> its units, longest match first."""
        if word in self.code:
            return [self.code[word]]
        if word in self.word_marks:
            return [self.word_marks[word]]
        front, back = [], []
        for pre, u in self.start:
            if word.startswith(pre) and len(word) > len(pre):
                front, word = [u], word[len(pre):]
                break
        for suf, u in self.end:
            if word.endswith(suf) and len(word) > len(suf):
                back, word = [u], word[:-len(suf)]
                break
        mid, i = [], 0
        while i < len(word):
            for n in (4, 3, 2):
                if word[i:i + n] in self.inner:
                    mid.append(self.inner[word[i:i + n]])
                    i += n
                    break
            else:
                mid.append(word[i])
                i += 1
        return front + mid + back

    def text_of(self, units):
        return "".join(self.letters[u] for u in units)


def units_from_recipe(key, rid, only=None):
    """Fill a key from the 'units' lists of one recipe. only: take just the units of that sort (U2's 'letters as recipe U1')."""
    r = RECIPES[rid]
    tag = ""
    for u in r.get("units", []):
        k = u["kind"]
        if only and k != only:
            continue
        if k == "letter" and "as" in u:
            units_from_recipe(key, u["as"].split()[-1], only="letter")
        elif k == "as":
            units_from_recipe(key, u["recipe"].split(",")[0])
        elif k == "letter":
            for c in u["which"].split():
                key.add(c + tag, u["spellings_each"], "letter", c)
        elif k == "doubled letter":
            for d in u["which"]:
                key.add(d + tag, u["spellings_each"], "doubled letter", d)
                key.inner[d] = d + tag
        elif k == "syllable":
            for s in u["which"]:
                key.add(s + tag, u["spellings_each"], "syllable", s)
                key.inner[s] = s + tag
        elif k in ("short word", "shorthand mark"):
            for m in u["which"]:
                key.add(m + tag, u["spellings_each"], "short word or shorthand mark", m)
                if m == "et":
                    key.word_marks["et"] = "et" + tag
                elif m == "con":                                   # the syllable at the start of a word, and the word cum (the recipes' guess)
                    key.start.append(("con", "con" + tag))
                    key.word_marks["cum"] = "con" + tag
                elif m == "us":                                    # the word ending
                    key.end.append(("us", "us" + tag))
        elif k == "code list":
            key.code_size = u["signs"]                             # filled by add_code_list, which needs the text
        elif k == "null":
            for i in range(u["signs"]):
                key.add(f"~{i}", 1, "null", "")
                key.nulls.append(f"~{i}")
    if "null_rate" in r and not only:
        key.null_rate = r["null_rate"]
    return key


def add_code_list(key, words, size, leave_out=()):
    """The commonest words of 3 letters or more in the plain text, one sign each."""
    common = [w for w, _n in Counter(w for w in words if len(w) >= 3 and w not in leave_out).most_common()][:size]
    for w in common:
        key.add("#" + w, 1, "code word", w)
        key.code[w] = "#" + w


def under_a_mark(key, w):
    return w in key.word_marks or any(w.startswith(p) and len(w) > len(p) for p, _u in key.start) or any(w.endswith(s) and len(w) > len(s) for s, _u in key.end)


def shorten(words, rng, bar, cut):
    """S1 steps 1 and 4 on whole words: doubled consonants written once; the 60 commonest words of 4 letters or more cut to their first two
    letters and last letter with the chance 'cut'. Steps 2 and 3 are done on the units (see build)."""
    words = [re.sub(r"([^aeiou])\1", r"\1", w) for w in words]
    common = {w for w, _n in Counter(w for w in words if len(w) >= 4).most_common(60)}
    return [w[:2] + w[-1] if w in common and rng.random() < cut else w for w in words]


def build(kind, words, rng):
    """-> (key, the words as hidden after the recipe's rule, the unit stream). The stream holds nulls, spaces and sentence ends too."""
    key, said = Key(), words
    if kind in ("L1", "V1", "P1", "A1"):
        units_from_recipe(key, "L1" if kind == "L1" else "V1")
        if kind != "L1" and "x" not in key.many:                  # Venice has no sign for x; given one, as the recipe does for f and h
            key.add("x", 1, "letter", "x")
        add_code_list(key, words, key.code_size, leave_out=("cum",))
        if kind == "A1":                                          # the second alphabet: every unit again, with signs of its own
            for u in list(key.many):
                key.add(u + "|2", key.many[u], key.type[u], key.letters[u])
            key.nulls += [n + "|2" for n in key.nulls]
    elif kind in ("U1", "U2", "U4"):
        units_from_recipe(key, "U2" if kind == "U2" else "U1")
    elif kind == "U3":
        units_from_recipe(key, "U3")
        add_code_list(key, [w for w in words if not under_a_mark(key, w)], key.code_size, leave_out=("et", "cum"))
    elif kind == "S1":
        said = shorten(words, rng, **S1_STRENGTH)
        units_from_recipe(key, "V1")
        if "x" not in key.many:
            key.add("x", 1, "letter", "x")
        for m in ("et", "con"):                                   # V1's two short words give way to the eight shorthand units
            del key.many[m], key.type[m], key.letters[m]
        key.word_marks, key.start, key.end = {}, [], []
        for m in ("et", "con", "us", "rum", "per", "pro", "pre", "que"):
            key.add(m, 2, "short word or shorthand mark", m)
        key.word_marks = {"et": "et"}
        key.start = [("prae", "pre"), ("con", "con"), ("com", "con"), ("cum", "con"), ("pro", "pro"), ("pre", "pre")]
        key.end = [("rum", "rum"), ("que", "que"), ("us", "us")]
        key.inner.update({"per": "per", "par": "per", "por": "per"})
        add_code_list(key, said, key.code_size)
    elif kind in ("SP1", "SP2"):
        for c in LETTERS:
            key.add(c, sc.REAL.get(c, 1), "letter", c)
        key.add("_", SPACE_SIGNS, "space", " ")
        if kind == "SP2":
            key.add(".", SENTENCE_SIGNS, "sentence end", ".")
    else:
        raise ValueError(kind)

    cuts = [key.cut(w) for w in said]
    if kind == "S1":                                              # step 3: m or n before a consonant, or at the end of a word, left out with the chance 'bar'
        for us in cuts:
            for i in range(len(us) - 1, -1, -1):
                nxt = key.letters[us[i + 1]][:1] if i + 1 < len(us) else ""
                if len(us) > 1 and us[i] in ("m", "n") and (nxt == "" or nxt not in VOWELS) and rng.random() < S1_STRENGTH["bar"]:
                    del us[i]
    said = [key.text_of(us) for us in cuts]                       # the Latin as hidden: 'cum' written with the 'con' sign, and S1's shortening
    if kind != "S1":                                              # outside S1 the only word not given back as it was is 'cum'
        assert all(a == b or a == "cum" for a, b in zip(words, said)), kind

    stream = []
    if kind == "A1":                                              # set c: the writer changes alphabet every 10 units
        n, nulls = 0, {"": [x for x in key.nulls if "|" not in x], "|2": [x for x in key.nulls if "|" in x]}
        for us in cuts:
            for u in us:
                tag = "|2" if (n // 10) % 2 else ""
                stream.append(u + tag)
                if rng.random() < key.null_rate:
                    stream.append(rng.choice(nulls[tag]))
                n += 1
        return key, said, stream
    if kind in ("SP1", "SP2"):
        ends, left = set(), 0
        if kind == "SP2":
            lengths = sentence_lengths()
            for i in range(len(said)):
                if left <= 0:
                    left = rng.choice(lengths)
                left -= 1
                if left == 0:
                    ends.add(i)
        for i, us in enumerate(cuts):
            stream += us + ["." if i in ends else "_"]
        return key, said, stream
    for us in cuts:
        for u in us:
            stream.append(u)
            if key.nulls and rng.random() < key.null_rate:
                stream.append(rng.choice(key.nulls))
    return key, said, stream


# ---------------------------------------------------------------- the table and the book

def make_table(twin_words, stream, many, speak, kind="core"):
    """As round63_scribe.make_table with 'match' on, but each unit has its own number of spellings. A unit of the key that the text never
    uses still gets its signs. One more rule: a word part with no middle sign is never a sign, because its carrier then holds the front,
    which the scribe puts on by habit, so the word for that unit would almost never come out right (he tried such a word up to 1,500 times).
    {style: ({carrier: unit}, {unit: [(word, weight)]})}."""
    want, out = Counter(stream), {}
    for s in "AB":
        c, example = Counter(), {}
        for w in twin_words[s]:
            t = "".join(w)
            k = sc.carrier(t, kind)
            if w[1] and t and not k.startswith("-"):
                c[k] += 1
                example.setdefault(k, w)
        slots = sorted(((max(want[u], .5) / many[u] * .8 ** i, u) for u in many for i in range(many[u])), key=lambda x: (-x[0], x[1]))
        total, whole = sum(c.values()), sum(x for x, _u in slots)
        free = sorted((n, k) for k, n in c.items())
        if len(free) < len(slots):
            raise ValueError(f"style {s}: {len(slots)} signs wanted, {len(free)} word parts known")
        table, spell = {}, {u: [] for u in many}
        for share, u in slots:
            goal = math.log(speak * total * share / whole)
            i = min(range(len(free)), key=lambda i: abs(math.log(free[i][0]) - goal))
            table[free[i][1]] = u
            spell[u].append((example[free[i][1]], share))
            free.pop(i)
        out[s] = (table, spell)
    return out


def two_strokes(code, rng, count, kind="core"):
    """U4: `count` signs, chosen by chance, are each written as two word parts run together, where each part alone is the sign of another
    unit. The reader looks up the whole first (longest match), and only then tries the two parts."""
    made = {}
    for s in "AB":
        table, spell = code[s]
        slots = [(u, i) for u in spell for i in range(len(spell[u]))]
        rng.shuffle(slots)
        done, used = [], set()
        for u, i in slots:
            if len(done) == count:
                break
            if len(spell[u]) < 2 and not u.startswith("~"):          # a letter keeps at least one sign of one stroke
                continue
            for _ in range(50):
                p, q = rng.sample([x for x in slots if x[0] != u and x not in used and x != (u, i)], 2)
                wa, wb = spell[p[0]][p[1]][0], spell[q[0]][q[1]][0]
                new = (wa[0], wa[1], wa[2], wa[3], wa[4] + "".join(wb))
                k = sc.carrier("".join(new), kind)
                if k not in table and sc.reads("".join(new), {k: u}, kind) == [u]:
                    old = sc.carrier("".join(spell[u][i][0]), kind)
                    del table[old]
                    table[k] = u
                    spell[u][i] = (new, spell[u][i][1])
                    used |= {(u, i), p, q}
                    done.append([u, "".join(new), p[0], q[0]])
                    break
        made[s] = done
    return made


def per_word(book, table, quiet, kind="core"):
    """{(page, line): [[units] for each word]} by the reader's own rule (round63_scribe.read), word by word."""
    out = {}
    pages = json.loads(sc.LAYOUT.read_text(encoding="utf-8"))["pages"]
    for p in pages:
        t, fresh = table[p["language"] or "A"], True
        for l in p["lines"]:
            if not l["count"]:
                continue
            ws = book[p["name"], l["number"]]
            got = [[] for _ in ws]
            if l["kind"][0] == "P":
                if p["name"] not in quiet:
                    first = 1 if l["starts"] or fresh else 0
                    for j in range(first, len(ws)):
                        got[j] = sc.reads(ws[j], t, kind)
                fresh = False
            out[p["name"], l["number"]] = got
    return out


def in_order(carries):
    """The units in reading order (the order of round63_scribe.read)."""
    pages = json.loads(sc.LAYOUT.read_text(encoding="utf-8"))["pages"]
    return [u for p in pages for l in p["lines"] if l["count"] and (p["name"], l["number"]) in carries for w in carries[p["name"], l["number"]] for u in w]


def drop_spaces(book, quiet, rng):
    """P1 set b: in every line of running text the spaces are dropped and the line is cut again by length alone; lengths are drawn from the
    scribe's own word lengths in the same book. The first word of a paragraph (which the reader skips) stays as it was."""
    pages = json.loads(sc.LAYOUT.read_text(encoding="utf-8"))["pages"]
    lengths = [len(w) for (_p, _l), ws in book.items() for w in ws]
    new, true = dict(book), {}
    for p in pages:
        fresh = True
        for l in p["lines"]:
            if not l["count"] or l["kind"][0] != "P":
                continue
            first = 1 if l["starts"] or fresh else 0
            fresh = False
            if p["name"] in quiet:
                continue
            ws = book[p["name"], l["number"]]
            run, pieces = "".join(ws[first:]), list(ws[:first])
            while run:
                n = rng.choice(lengths)
                pieces.append(run[:n])
                run = run[n:]
            new[p["name"], l["number"]], true[p["name"], l["number"]] = pieces, ws
    return new, true


def carries_by_piece(pieces, words, said):
    """P1: the units of each original word, given to the written piece that holds the word's last sign."""
    ends, at = [], 0
    for w in words:
        at += len(w)
        ends.append(at)
    out, at = [[] for _ in pieces], 0
    for i, piece in enumerate(pieces):
        lo, hi = at, at + len(piece)
        for e, us in zip(ends, said):
            if lo < e <= hi:
                out[i] += us
        at = hi
    return out


def make_book(kind, seed, order, speak, tiny_letters=60000):
    """-> the book file as a dict."""
    how = {**HOW, "speak": speak, "order": order, "kind": kind, "maker": "round63_recipes", "recipe": RECIPES.get(kind, {}).get("name", "the owner's idea")}
    rng = random.Random(f"r1400 {kind} {seed}")
    words = latin_words(how["text"], rng, tiny_letters)
    key, said, stream = build(kind, words, rng)
    if order == "shuffled":
        rng.shuffle(stream)
    twin = {"A": [], "B": []}
    S = {"split": how["split"]}
    sc.write(seed, S, keep=twin)
    code = make_table(twin, stream, key.many, speak)
    extra = {}
    if kind == "U4":
        extra["two-stroke signs"] = two_strokes(code, random.Random(f"r1400 two strokes {seed}"), RECIPES["U4"]["numbers"]["two_stroke_signs"])
    if any(not v for s in "AB" for v in code[s][1].values()):
        raise ValueError("a unit has no spelling")
    tell = {}
    book = sc.write(seed, S, latin=stream, code=code, tell=tell, speak=speak, kind=how["carrier"], quiet=set(), join=how["join"], look=how["look"], again=how["again"])
    sent = stream[:tell["letters"]]
    table = {s: code[s][0] for s in "AB"}
    carries = per_word(book, table, set())
    assert in_order(carries) == sc.read(book, code, how["carrier"]) == sent
    hidden = key.text_of(sent)
    d = {"group": "r1400", "seed": seed, "how": how, "units": len(sent),
         "table": {s: {k: key.letters[u][0] for k, u in table[s].items() if key.letters[u].isalpha()} for s in "AB"},
         "table full": table, "unit types": key.type, "unit letters": key.letters,
         "pages with nothing": [], "gave up": tell["gave_up"], "hidden": hidden, **extra}
    if kind == "S1":
        d["how"]["shortening"] = S1_STRENGTH
        d["letters left out by the shortening, per 100"] = round(100 * (1 - sum(map(len, said)) / sum(map(len, words))), 1)
    if kind == "P1":
        book2, true = drop_spaces(book, set(), random.Random(f"r1400 spaces {seed}"))
        d["lines"] = [[p, l, ws] for (p, l), ws in book2.items()]
        d["true lines"] = [[p, l, ws] for (p, l), ws in true.items()]
        d["carries"] = [[p, l, carries_by_piece(book2[p, l], true[p, l], carries[p, l]) if (p, l) in true else carries[p, l]] for (p, l) in book2]
        d["carries of the true words"] = [[p, l, carries[p, l]] for (p, l) in true]
    else:
        d["lines"] = [[p, l, ws] for (p, l), ws in book.items()]
        d["carries"] = [[p, l, carries[p, l]] for (p, l) in book]
    d["words changed by the recipe's rule"] = sum(a != b for a, b in zip(words, said))
    d["whole hidden text"] = " ".join(said) if kind in ("SP1", "SP2") else None
    return d


# ---------------------------------------------------------------- the plan

def plan():
    """(file name, kind, start number, order, speak)."""
    jobs = []
    for i, kind in enumerate(KINDS):
        b = FIRST + 100 * i
        jobs += [(kind, "half", "latin", b + n, .5) for n in range(6)] + [(kind, "half", "shuffled", b + n, .5) for n in range(2)]
        if kind in QUARTER:
            jobs += [(kind, "quarter", "latin", b + 50 + n, .25) for n in range(3)] + [(kind, "quarter", "shuffled", b + 50, .25)]
    return [(f"r1400_{k}_{size}_{o}_{s}.json.gz", k, s, o, sp) for k, size, o, s, sp in jobs]


def make(k=0, of=1):
    for n, (name, kind, seed, order, speak) in enumerate(plan()):
        path = OUT / name
        if n % of != k or path.exists():
            continue
        d = make_book(kind, seed, order, speak)
        d.pop("whole hidden text", None)
        path.write_bytes(gzip.compress(json.dumps(d, ensure_ascii=False).encode()))
        print("wrote", name, d["units"], "units, gave up", d["gave up"], flush=True)


# ---------------------------------------------------------------- the proofs

def read_back(d):
    """Read a book with its own true table and nothing else (P1: and its true word ends, which the recipe's rule needs). -> (units, text)."""
    table = d["table full"]
    lines = {(p, l): ws for p, l, ws in d["lines"]}
    if "true lines" in d:
        for p, l, ws in d["true lines"]:
            assert "".join(lines[p, l]) == "".join(ws), (p, l)     # the cut changed the spaces only
            lines[p, l] = ws
    got = per_word(lines, table, set(d["pages with nothing"]), d["how"]["carrier"])
    units = in_order(got)
    return units, "".join(d["unit letters"][u] for u in units)


def truth_stats(d, least=15):
    """From the truth alone: the best that a search giving each word part one letter or silent could recover. Spaces and sentence ends are
    not letters. least: the search leaves out word parts seen fewer times than this in a style; the second ceiling allows for that."""
    L, T = d["unit letters"], d["unit types"]
    said = lambda c: "".join(L[u] for u in c if L[u].isalpha())  # noqa: E731
    style = {p["name"]: p["language"] or "A" for p in json.loads(sc.LAYOUT.read_text(encoding="utf-8"))["pages"]}
    pieces = {(p, l): ws for p, l, ws in d["lines"]}
    seen = Counter((style[p], sc.carrier(w, "core")) for (p, _l), ws in pieces.items() for w in ws)
    items = []                                                    # (units, can the search see this word part whole, its class)
    if "true lines" in d:                                         # P1: the piece that ends where the word ends must have the word's own middle and ending
        for (p, l, ws), (_p, _l, cs) in zip(d["true lines"], d["carries of the true words"]):
            ends, a = {}, 0
            for piece in pieces[p, l]:
                a += len(piece)
                ends[a] = sc.carrier(piece, "core")
            a = 0
            for w, c in zip(ws, cs):
                a += len(w)
                items.append((c, ends.get(a) == sc.carrier(w, "core"), (style[p], sc.carrier(w, "core"))))
    else:
        for p, l, cs in d["carries"]:
            items += [(c, True, (style[p], sc.carrier(w, "core"))) for w, c in zip(pieces[p, l], cs)]
    speaking = [x for x in items if said(x[0])]
    single = [x for x in speaking if len(x[0]) == 1 and T[x[0][0]] == "letter" and x[1]]
    letters = sum(len(said(c)) for c, _w, _k in speaking)
    return {"speaking words": len(speaking), "single-letter words": len(single), "ceiling by words": len(single) / len(speaking),
            "ceiling by letters": len(single) / letters, "ceiling without rare parts": sum(seen[k] >= least for _c, _w, k in single) / len(speaking),
            "words with two units": sum(len(c) > 1 for c, _w, _k in items), **unit_counts(d)}


def unit_counts(d):
    L, T = d["unit letters"], d["unit types"]
    units = [u for _p, _l, ws in (d.get("carries of the true words") or d["carries"]) for w in ws for u in w]
    by_type = Counter(T[u] for u in units)
    letters = sum(len(L[u]) for u in units if L[u].isalpha())
    many = sum(len(L[u]) for u in units if len(L[u]) >= 2)
    signs = Counter(T[u] for u in d["table full"]["A"].values())
    kinds = Counter(T[u] for u in set(d["table full"]["A"].values()))
    return {"written units by type": dict(by_type), "hidden letters": letters, "share of letters in many-letter units": many / letters if letters else 0.0,
            "signs in style A by type": dict(signs), "units in style A by type": dict(kinds)}


def proof():
    import round63_keysearch2 as ks2
    import round63_keysearch as ks
    WORK.mkdir(parents=True, exist_ok=True)
    rows, bad = [], []
    for name, kind, seed, order, speak in plan():
        path = OUT / name
        if not path.exists():
            bad.append(f"{name}: missing")
            continue
        d = ks2.load(path)                                         # the search's own loader
        ks.words_by_page(d)                                        # and its own reading of the lines (no search)
        units, text = read_back(d)
        ok_units = units == in_order({(p, l): c for p, l, c in (d.get("carries of the true words") or d["carries"])})
        ok_text = text == d["hidden"]
        if order == "latin":                                       # and against the Latin itself, made again from the start number
            rng = random.Random(f"r1400 {kind} {seed}")
            words = latin_words(d["how"]["text"], rng)
            key, said, stream = build(kind, words, rng)
            want = " ".join(said) + " " if kind in ("SP1", "SP2") else "".join(said)
            got = text.replace(".", " ")                           # SP2: a sentence end stands in the place of a space
            ok_latin = want.startswith(got) and len(got) > 1000 and stream[:len(units)] == units
        else:
            ok_latin = None
        r = {"file": name, "units": len(units), "read back units": ok_units, "read back text": ok_text, "same as the Latin": ok_latin, "gave up": d.get("gave up")}
        rows.append(r)
        if not (ok_units and ok_text and ok_latin in (True, None)):
            bad.append(json.dumps(r))
        print(json.dumps(r), flush=True)
    (WORK / "proof.json").write_text(json.dumps({"books": rows, "failed": bad}, indent=1), encoding="utf-8")
    print(len(rows), "books read back;", len(bad), "failed", bad[:5])


# ---------------------------------------------------------------- the closeness measure

def close():
    """The scribe's own closeness measure (round63_loop.miss over the published habits it fits), on the six Latin books at a half of each kind,
    beside six plain half-words books of the scribe written with the same settings."""
    import round46_habits3 as h3
    import round63_loop as lp
    WORK.mkdir(parents=True, exist_ok=True)
    path = WORK / "closeness.json"
    done = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}

    def offs(book):
        got = h3.habits(book)
        return [None if got.get(n) is None else (got[n] - h3.TARGETS[n][0]) / h3.TARGETS[n][2] for n in lp.FIT]

    import numpy as np
    for kind in ["plain half"] + KINDS:
        if kind in done:
            continue
        rows, extra = [], {}
        if kind == "plain half":
            single = speaking = letters = 0
            for s in range(FIRST + 1190, FIRST + 1196):
                book, table, sent, quiet, _t = sc.one_book(s, {**HOW, "speak": .5})
                rows.append(offs(book))
                ws = [c for cs in per_word(book, {x: table[x][0] for x in "AB"}, set(quiet)).values() for c in cs if c]
                speaking += len(ws)
                letters += sum(map(len, ws))
                single += sum(len(c) == 1 for c in ws)
            extra = {"ceiling by words": single / speaking, "ceiling by letters": single / letters, "signs": sum(sc.REAL.get(c, 1) for c in LETTERS)}
        else:
            for name, k, seed, order, speak in plan():
                if k == kind and order == "latin" and speak == .5:
                    d = json.load(gzip.open(OUT / name))
                    rows.append(offs({(p, l): ws for p, l, ws in d["lines"]}))
        Y = np.array([[np.nan if x is None else x for x in r] for r in rows], float)
        m, _by = lp.miss(Y, lp.FIT)
        mid = np.nanmedian(Y, 0)
        done[kind] = {"miss": round(m, 3), "close, of": [int(np.sum(np.abs(mid) <= 1)), len(lp.FIT)], "books": len(rows), **extra}
        path.write_text(json.dumps(done, indent=1), encoding="utf-8")
        print(kind, done[kind], flush=True)


# ---------------------------------------------------------------- the plain table

SAYS = {
    "L1": "One sign for each of 20 letters, signs for 'et' and 'con', 12 code words for the commonest words, 6 nulls at 8 in 100.",
    "V1": "Venice 1411: vowels a, e, i, u have 3 signs, o, s, m have 2, other letters 1; one sign for 'quo'; signs for 'et' and 'con'; 12 code words; 12 nulls at 10 in 100.",
    "U1": "Urbino 1440, letters only: 3 signs for each vowel, 2 for each consonant; 7 nulls at 10 in 100.",
    "U2": "Urbino 1440 with signs for several letters (recipe set d): as U1, plus 10 doubled letters (ll, ss ...), 5 syllables (qua, que, qui, quo, quu) and 3 shorthand marks with 2 signs each ('et', 'con', the ending 'us').",
    "U3": "As U2, plus a code list of the 114 commonest words.",
    "U4": "As U1, but 10 signs are each written as two word parts run together, where each part alone is the sign of another unit.",
    "S1": "Shortened Latin underneath (middle strength), then the Venice key: doubled letters written once, 8 shorthand marks (et, con, us, rum, per, pro, pre, que) with 2 signs each, m and n left out, common words cut short.",
    "P1": "The Venice key with the spaces dropped: each line of running text is run together and cut again at lengths drawn by chance from the scribe's own word lengths.",
    "A1": "Two whole Venice keys with no sign in common; the writer changes key every 10 units.",
    "SP1": "The owner's idea (a): each speaking word is one letter (the scribe's usual table), and 3 other words mean 'space', written at every Latin word end.",
    "SP2": "The owner's idea (b): as SP1, and 3 more words mean 'end of sentence', written in place of the space at a sentence end.",
}


def table():
    rows, off = {}, []
    for name, kind, seed, order, speak in plan():
        if order != "latin" or speak != .5:
            continue
        d = json.load(gzip.open(OUT / name))
        rows.setdefault(kind, []).append(truth_stats(d))
        off += [d[x] for x in ("letters left out by the shortening, per 100",) if x in d]
    closeness = json.loads((WORK / "closeness.json").read_text(encoding="utf-8")) if (WORK / "closeness.json").exists() else {}
    proofs = json.loads((WORK / "proof.json").read_text(encoding="utf-8")) if (WORK / "proof.json").exists() else None
    pct = lambda x: f"{100 * x:.0f} in 100"  # noqa: E731
    out = ["# Practice books that follow real cipher keys of 1379 to 1440", "",
           "30 December 2026. Made-up books only. The manuscript was not read for this page. AI did this work. No person has checked it.", "",
           "Each book hides the scribe's usual Latin (Pliny on plants) in half of the words, as the scribe's own books do. Only the key changes.",
           "The recipes are in `data/ciphers1400_recipes.json` and `CIPHERS-1400.md`. The code is `src/round63_recipes.py`.", "",
           "## What is in each kind", "",
           "| Kind | What it is, in everyday words |", "|---|---|"]
    out += [f"| {k} | {SAYS[k]} |" for k in KINDS]
    out += ["", "## How many signs of each sort, and the best a one-letter search could do", "",
            "A sign here is a word part that the key gives a meaning to. Numbers are for writing style A; style B is the same.",
            "\"Several-letter share\" is the share of the hidden letters that sit in signs for two or more letters (a doubled letter, a syllable, a short word, a code word).",
            "\"Best a one-letter search could recover\" is worked out from the truth: of the words that carry letters, the share that carry exactly one single letter.",
            "Our search can give a word part only one letter or \"silent\", so this is the most it could ever get right. The letter-based figure beside it counts letters, not words.", "",
            "| Kind | Signs: letters | Signs: several letters | Signs: code words | Signs: nulls | Signs: space or sentence end | Several-letter share | Best a one-letter search could recover (words) | The same, counted in letters | The same in words, without word parts seen under 15 times | Closeness: miss (plain half-words book in the first row) |",
            "|---|---|---|---|---|---|---|---|---|---|---|"]
    if "plain half" in closeness:
        c = closeness["plain half"]
        out.append(f"| The scribe's plain book, half the words | {c['signs']} | 0 | 0 | 0 | 0 | 0 in 100 | {pct(c['ceiling by words'])} | {pct(c['ceiling by letters'])} | not counted | {c['miss']} ({c['close, of'][0]} of {c['close, of'][1]} close) |")
    for k in KINDS:
        rs = rows.get(k, [])
        if not rs:
            out.append(f"| {k} | not made | | | | | | | | | |")
            continue
        sg = rs[0]["signs in style A by type"]
        mean = lambda key: sum(r[key] for r in rs) / len(rs)  # noqa: E731
        several = sum(sg.get(t, 0) for t in ("doubled letter", "syllable", "short word or shorthand mark"))
        c = closeness.get(k)
        out.append(f"| {k} | {sg.get('letter', 0)} | {several} | {sg.get('code word', 0)} | {sg.get('null', 0)} | {sg.get('space', 0) + sg.get('sentence end', 0)} | "
                   f"{pct(mean('share of letters in many-letter units'))} | {pct(mean('ceiling by words'))} | {pct(mean('ceiling by letters'))} | {pct(mean('ceiling without rare parts'))} | "
                   f"{'' if not c else str(c['miss']) + ' (' + str(c['close, of'][0]) + ' of ' + str(c['close, of'][1]) + ' close)'} |")
    two = max(r["words with two units"] for rs in rows.values() for r in rs)
    out += ["", "\"Miss\" is the scribe's own closeness measure (from `src/round63_loop.py`): lower is closer to the published habits. Six books of each kind.",
            f"The most words carrying two signs at once in any of these books is {two}.", "",
            "## How to read these figures", "",
            "- Nulls and space words carry no letters, so they are not counted either way.",
            "- The search leaves out word parts it sees fewer than 15 times in a writing style. The last ceiling column allows for that.",
            "- In U4 the figure is not lowered, because the search as it stands takes the two parts run together as one word part. A search that cuts such words in two would get them wrong.",
            "- In P1 a letter can be right only if a new piece ends where the true word ends and still has that word's middle and ending.",
            f"- In S1 the shortening took off {min(off)} to {max(off)} letters in 100 with each mark spelled out in full, or 12 to 13 in 100 with each mark counted as one letter. The recipe expected about 25, so these books are shortened less than it wanted.", ""]
    out += ["## The books", "",
            "Six books with Latin and two twins with the letters shuffled (same settings and start number), with half the words speaking.",
            "For V1, U2, SP1 and SP2 also three books with Latin and one twin with a quarter of the words speaking.", "",
            "File names: `data/library63p/r1400_<kind>_<half or quarter>_<latin or shuffled>_<start number>.json.gz`. Start numbers 96000 upward, a block of 100 for each kind, in the order of the first table.", ""]
    if proofs is not None:
        out += [f"Round trip: {len(proofs['books']) - len(proofs['failed'])} of {len(proofs['books'])} books read back with their own true table, letter for letter, and load with the search's loader.", ""]
    out += ["## What the recipes asked that was done differently", "",
            "- Only the word layer was made (one written word carries one unit), as the search reads it. The sign layer (one pen stroke for each unit) was not made.",
            "- Venice (V1, P1, S1, A1) has no sign for x in the figure. It was given one sign, as the recipe does for f and h.",
            "- U2 was made as set d (all three sorts together). U3 was made with 114 code words. S1 was made at the middle strength with the Venice key. P1 was made as set b (spaces dropped, then cut again by length) on the Venice key. A1 was made as set c (a new key every 10 units). U1 uses the scribe's own habit of using the first spelling most.",
            "- In P1, nobody holding only the page and the key can find the true word ends again, because half of the words are ordinary words that say nothing. So the round trip for P1 reads with the true word ends, which are kept in the book file.",
            "- Our usual Latin text has no full stops, so in SP2 the sentence ends are put in by chance, with sentence lengths taken from a Latin text that has its stops (Isidore, about 11 words a sentence).",
            "- The 'con' sign also stands for the word 'cum', and in S1 'com', 'cum', 'par', 'por' and 'prae' are written with the signs for 'con', 'per' and 'pre'. The hidden text in the book file is the Latin as written under that rule.", ""]
    WORK.mkdir(parents=True, exist_ok=True)
    (WORK / "BOOKS.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "make":
        make(int(a[1]) if len(a) > 1 else 0, int(a[2]) if len(a) > 2 else 1)
    elif a[0] == "proof":
        proof()
    elif a[0] == "close":
        close()
    elif a[0] == "table":
        table()
