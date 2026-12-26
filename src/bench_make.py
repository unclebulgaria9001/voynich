"""Blind known-answer test set ("benchmark") for a text-analysis pipeline.

Makes 24 texts whose nature is known (plain language under various ciphers, lists, numbers, meaningless
procedures, traps), writes them as data/benchmark/texts/t01.txt ... t24.txt in a shuffled order, and writes the
answer key and the log to data/benchmark_key/ only.

The recipes are in this file, but which file got which recipe depends on a master seed that is kept in
data/benchmark_key/master_seed.txt (made at random on the first run, then reused). Without that file this
script cannot reproduce the order or the sign mappings.

Sources used: data/compare/*.txt (and *.train.txt) and the Timm-Schinner sample data/timm_schinner/generated_text.txt.
Nothing is downloaded. No Voynich page is read.

    python -I src/bench_make.py
"""
import json
import math
import os
import random
import re
import secrets
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMP = ROOT / "data" / "compare"
TS = ROOT / "data" / "timm_schinner" / "generated_text.txt"
OUT = ROOT / "data" / "benchmark" / "texts"
KEY = ROOT / "data" / "benchmark_key"

# ---- the sign pool: 24 single letters (no q, x) and 48 two-letter signs q? and x? -------------------------
SINGLES = [c for c in "abcdefghijklmnopqrstuvwxyz" if c not in "qx"]
POOL = SINGLES + ["q" + c for c in SINGLES] + ["x" + c for c in SINGLES]   # 72 signs, read unambiguously

LANG_FILE = {"la": "latin_1484_travel", "it": "italian_1350s_chronicle", "de": "german_1464_building",
             "fi": "finnish_1849_verse", "he": "hebrew_1204_philosophy", "cat": "latin_1753_catalogue"}
LANG_NAME = {"la": "Latin", "it": "Italian", "de": "German", "fi": "Finnish", "he": "Hebrew", "cat": "Latin"}

_cache = {}


def words_of(path):
    t = path.read_text(encoding="utf-8").lower()
    t = re.sub(r"[\W\d_]+", " ", t)          # letters only: no digits, punctuation or capitals
    return t.split()


def source(lang, part="main"):
    k = (lang, part)
    if k not in _cache:
        name = LANG_FILE[lang] + (".train.txt" if part == "train" else ".txt")
        _cache[k] = words_of(COMP / name)
    return _cache[k]


def plain_stream(lang, rng, record):
    """Real words from a random place in the main text, running on into the train text; records each word."""
    main = source(lang)
    rest = [] if lang == "cat" else source(lang, "train")
    off = rng.randrange(0, len(main) // 3)
    seq = main[off:] + rest + main[:off]
    for w in seq:
        record.append(w)
        yield w


def cat_stream(rng, record, half):
    main = source("cat")
    mid = len(main) // 2
    seq = main[:mid] if half == 0 else main[mid:]
    for w in seq:
        record.append(w)
        yield w


def alphabet(lang):
    c = Counter("".join(source(lang)))
    return [ch for ch, _ in c.most_common()], c


def pick_signs(rng, n, exclude=()):
    free = [s for s in POOL if s not in exclude]
    return rng.sample(free, n)


def subst_map(rng, letters, exclude=()):
    return dict(zip(letters, pick_signs(rng, len(letters), exclude)))


# ---- page layout -----------------------------------------------------------------------------------------
def skeleton(rng, pages=(30, 60), lines=(20, 40), width=(32, 70)):
    n = rng.randint(*pages)
    l0 = rng.randint(lines[0] + 2, lines[1] - 2)
    w0 = rng.randint(*width)
    sk = []
    for _ in range(n):
        nl = max(lines[0], min(lines[1], l0 + rng.randint(-3, 3)))
        row = []
        for i in range(nl):
            if rng.random() < 0.10 or i == nl - 1 and rng.random() < 0.5:
                row.append(max(4, int(w0 * rng.uniform(0.2, 0.7))))     # paragraph end: a short line
            else:
                row.append(max(8, int(w0 * rng.uniform(0.78, 1.12))))
        sk.append(row)
    return sk


def lay_out(sk, words):
    """Fill the skeleton (widths in signs, a space counts one) from an iterator of sign-tuples."""
    it = iter(words)
    pages, done = [], False
    pending = None
    for row in sk:
        page = []
        for wid in row:
            line, used = [], 0
            while True:
                if pending is None:
                    try:
                        pending = next(it)
                    except StopIteration:
                        done = True
                        break
                cost = len(pending) + (1 if line else 0)
                if line and used + cost > wid:
                    break
                line.append(pending)
                used += cost
                pending = None
            if line:
                page.append(line)
            if done:
                break
        if page:
            pages.append(page)
        if done:
            break
    return pages


def render(pages):
    return "\n\n".join("\n".join(" ".join("".join(w) for w in line) for line in page) for page in pages) + "\n"


def sub_words(words, m):
    for w in words:
        yield tuple(m[c] for c in w)


# ---- cipher and maker recipes ---------------------------------------------------------------------------
def r_simple(rng, lang, rec):
    letters, _ = alphabet(lang)
    m = subst_map(rng, letters)
    return sub_words(plain_stream(lang, rng, rec), m), {"mapping": m}


def r_nospace(rng, lang, rec):
    letters, _ = alphabet(lang)
    m = subst_map(rng, letters)
    lens = [len(w) for w in source(lang)]

    def gen():
        buf = []
        for w in plain_stream(lang, rng, rec):
            buf.extend(w)
            while True:
                n = rng.choice(lens)
                if len(buf) < n + 30:
                    break
                yield tuple(m[c] for c in buf[:n])
                del buf[:n]
    return gen(), {"mapping": m, "recut": "word lengths drawn at random from the same language's word-length counts"}


def r_anagram(rng, lang, rec):
    letters, _ = alphabet(lang)
    m = subst_map(rng, letters)

    def gen():
        for w in plain_stream(lang, rng, rec):
            l = list(w)
            rng.shuffle(l)
            yield tuple(m[c] for c in l)
    return gen(), {"mapping": m, "transposition": "letters of each word shuffled at random, then substitution"}


def r_vigenere(rng, lang, rec, klen):
    letters, _ = alphabet(lang)
    abc = sorted(letters)
    idx = {c: i for i, c in enumerate(abc)}
    key = [rng.randrange(len(abc)) for _ in range(klen)]
    m = subst_map(rng, abc)

    def gen():
        k = 0
        for w in plain_stream(lang, rng, rec):
            out = []
            for c in w:
                out.append(m[abc[(idx[c] + key[k % klen]) % len(abc)]])
                k += 1
            yield tuple(out)
    return gen(), {"alphabet_order": "".join(abc), "key_letters": "".join(abc[i] for i in key), "key_length": klen,
                   "key_shifts": key, "rule": "cipher letter = alphabet[(index(plain) + shift[k mod key_length]) mod n], "
                   "k counts letters only (word spaces kept), then each cipher letter -> sign by mapping",
                   "mapping": m}


def homophones(rng, letters, cnt, total):
    tot = sum(cnt[c] for c in letters)
    share = {c: max(1, round(cnt[c] / tot * total)) for c in letters}
    signs = pick_signs(rng, sum(share.values()))
    out, i = {}, 0
    for c in letters:
        out[c] = signs[i:i + share[c]]
        i += share[c]
    return out


def r_homophonic(rng, lang, rec, mode):
    letters, cnt = alphabet(lang)
    total = min(64, len(letters) * 2 + 16)
    h = homophones(rng, letters, cnt, total)
    turn = Counter()

    def gen():
        for w in plain_stream(lang, rng, rec):
            out = []
            for c in w:
                if mode == "random":
                    out.append(rng.choice(h[c]))
                else:
                    out.append(h[c][turn[c] % len(h[c])])
                    turn[c] += 1
            yield tuple(out)
    return gen(), {"homophones": h, "choice": mode, "signs_used": sum(len(v) for v in h.values())}


def r_verbose(rng, lang, rec):
    letters, _ = alphabet(lang)
    signs = pick_signs(rng, 16)
    groups, seen = {}, set()
    for c in letters:
        g = []
        while len(g) < 2:
            cand = tuple(rng.choice(signs) for _ in range(rng.choice((1, 2, 2, 3))))
            if cand not in seen:
                seen.add(cand)
                g.append(cand)
        groups[c] = g
    p_word, p_letter, p_inside = 0.62, 0.22, 0.07

    def gen():
        cur = []
        for w in plain_stream(lang, rng, rec):
            for j, c in enumerate(w):
                if j > 0 and cur and rng.random() < p_letter:
                    yield tuple(cur)
                    cur = []
                g = rng.choice(groups[c])
                for t, s in enumerate(g):
                    if t > 0 and cur and rng.random() < p_inside:
                        yield tuple(cur)
                        cur = []
                    cur.append(s)
            if cur and rng.random() < p_word:
                yield tuple(cur)
                cur = []
    return gen(), {"groups": {c: ["".join(x) for x in g] for c, g in groups.items()},
                   "space_chance": {"between_plain_words": p_word, "between_letters": p_letter,
                                    "inside_a_letter_group": p_inside},
                   "group_choice": "each letter picks one of its two groups at random"}


def r_nomenclator(rng, lang, rec):
    letters, _ = alphabet(lang)
    top = [w for w, _ in Counter(source(lang)).most_common(60)]
    code_signs = pick_signs(rng, 8)
    m = subst_map(rng, letters, exclude=code_signs)
    nulls = pick_signs(rng, 4, exclude=list(code_signs) + list(m.values()))
    combos = [(a, b) for a in code_signs for b in code_signs]
    rng.shuffle(combos)
    codes = dict(zip(top, combos))

    def gen():
        for w in plain_stream(lang, rng, rec):
            if w in codes:
                out = list(codes[w])
            else:
                out = [m[c] for c in w]
            if rng.random() < 0.08:
                out.insert(rng.randrange(len(out) + 1), rng.choice(nulls))
            yield tuple(out)
            if rng.random() < 0.03:
                yield tuple(rng.choice(nulls) for _ in range(rng.randint(1, 3)))
    return gen(), {"code_words": {k: "".join(v) for k, v in codes.items()}, "mapping": m, "nulls": nulls,
                   "null_rule": "a null sign put inside 8% of words; a word of 1-3 nulls after 3% of words"}


def r_catalogue(rng, half, rec):
    letters, _ = alphabet("cat")
    m = subst_map(rng, letters)
    return sub_words(cat_stream(rng, rec, half), m), {"mapping": m, "part": ["first half", "second half"][half]}


ROMAN = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
         (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]


def roman(n):
    s = ""
    for v, r in ROMAN:
        while n >= v:
            s += r
            n -= v
    return s


def num_value(rng):
    r = rng.random()
    if r < 0.5:
        return rng.randint(1, 60)
    if r < 0.8:
        return int(math.exp(rng.uniform(math.log(60), math.log(2000))))
    return rng.randint(1380, 1480)


def r_numbers_additive(rng, rec):
    m = dict(zip("IVXLCDM", pick_signs(rng, 7)))

    def gen():
        while True:
            n = num_value(rng)
            rec.append(str(n))
            yield tuple(m[c] for c in roman(n))
    return gen(), {"system": "additive-subtractive like Roman numerals, values I1 V5 X10 L50 C100 D500 M1000",
                   "mapping": m, "values": "50% 1-60, 30% log-uniform 60-2000, 20% 1380-1480 (year-like)"}


def r_numbers_positional(rng, rec):
    digits = pick_signs(rng, 20)
    units = [tuple(pick_signs(rng, rng.randint(2, 3), exclude=digits)) for _ in range(5)]
    total = tuple(pick_signs(rng, 3, exclude=digits + [s for u in units for s in u]))

    def b20(n):
        d = []
        while True:
            d.append(digits[n % 20])
            n //= 20
            if n == 0:
                return tuple(reversed(d))

    def gen():
        while True:
            line_sum = 0
            for _ in range(rng.randint(2, 5)):
                n = num_value(rng) if rng.random() < 0.7 else rng.randint(1, 400)
                line_sum += n
                u = rng.choice(units)
                rec.append(f"{n} unit{units.index(u)}")
                yield b20(n)
                yield u
            if rng.random() < 0.4:
                rec.append(f"total {line_sum}")
                yield total
                yield b20(line_sum)
    return gen(), {"system": "positional base 20, most significant digit first", "digits_0_to_19": digits,
                   "unit_words": ["".join(u) for u in units], "total_word": "".join(total),
                   "layout": "accounts: groups of (number, unit word), sometimes 'total' + sum of the group"}


def r_random(rng, rec):
    signs = pick_signs(rng, 24)
    lens = [len(w) for w in source("it")]

    def gen():
        while True:
            yield tuple(rng.choice(signs) for _ in range(rng.choice(lens)))
    return gen(), {"signs": signs, "rule": "signs uniform at random; word lengths drawn from Italian word lengths"}


def r_slots(rng, rec):
    signs = pick_signs(rng, 20)

    def options(k, maxlen, empty):
        opts = list({tuple(rng.choice(signs) for _ in range(rng.randint(1, maxlen))) for _ in range(k)})
        w = [1 / (i + 1) for i in range(len(opts))]
        if empty:
            opts.append(())
            w.append(empty * sum(w))
        return opts, w
    slots = [options(6, 2, 0.6), options(9, 2, 0.0), options(5, 1, 0.0), options(5, 1, 1.2),
             options(8, 2, 0.5), options(6, 2, 0.7)]

    def gen():
        while True:
            out = []
            for opts, w in slots:
                out.extend(rng.choices(opts, w)[0])
            if out:
                yield tuple(out)
    return gen(), {"slots": [["".join(o) for o in opts] for opts, _ in slots],
                   "rule": "each word = one option from each of 6 slots (Zipf weights, some slots may be empty), "
                           "chosen independently: no memory between words"}


EVA = re.compile(r"cth|ckh|cph|cfh|ch|sh|[a-z]")


def r_timm(rng, rec):
    lines = [l.split() for l in TS.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    glyphset = sorted({g for l in lines for w in l for g in EVA.findall(w)})
    m = dict(zip(glyphset, pick_signs(rng, len(glyphset))))
    pages, i = [], 0
    while i < len(lines):
        n, left = rng.randint(22, 36), len(lines) - i
        if left - n < 22:                      # never leave a short last page
            n = left if left <= 40 else left // 2
        pages.append([[tuple(m[g] for g in EVA.findall(w)) for w in l] for l in lines[i:i + n]])
        i += n
    return pages, {"source": "data/timm_schinner/generated_text.txt (Timm and Schinner self-citation generator sample, "
                             "seed 19, 1200 lines)", "eva_to_sign": m,
                   "layout": "original lines kept, re-cut into pages of 22-36 lines"}


def r_markov(rng, lang, rec):
    train = " " + " ".join(source(lang, "train")) + " "
    model = {}
    for i in range(3, len(train)):
        model.setdefault(train[i - 3:i], Counter())[train[i]] += 1
    model = {k: (list(v), list(v.values())) for k, v in model.items()}
    letters, _ = alphabet(lang)
    m = subst_map(rng, letters)

    def gen():
        ctx, cur = "  " + " ", []
        ctx = rng.choice([k for k in model if k[-1] == " "])
        while True:
            ch = rng.choices(*model[ctx])[0]
            ctx = ctx[1:] + ch
            if ch == " ":
                if cur:
                    rec.append("".join(cur))
                    yield tuple(m[c] for c in cur)
                cur = []
            else:
                cur.append(ch)
    return gen(), {"order": 3, "trained_on": LANG_FILE[lang] + ".train.txt", "mapping": m,
                   "rule": "each letter (space counts as a letter) drawn from what followed the 3 letters before"}


def r_shuffled(rng, lang, rec):
    letters, _ = alphabet(lang)
    m = subst_map(rng, letters)
    sk = skeleton(rng)
    pages = lay_out(sk, sub_words(plain_stream(lang, rng, rec), m))
    for page in pages:
        for line in page:
            rng.shuffle(line)
    return pages, {"mapping": m, "trap": "real words, simple substitution, word order shuffled inside each line"}


def copy_change(rng, lang, seed_words, letters, cnt):
    pool = source(lang)
    recent = list(seed_words[-25:])
    lw = [cnt[c] for c in letters]
    while True:
        if rng.random() < 0.08:
            w = list(rng.choice(pool))
        else:
            w = list(rng.choice(recent))
            r = rng.random()
            if r < 0.5:
                w[rng.randrange(len(w))] = rng.choices(letters, lw)[0]
            elif r < 0.7:
                w.insert(rng.randrange(len(w) + 1), rng.choices(letters, lw)[0])
            elif r < 0.85 and len(w) > 2:
                del w[rng.randrange(len(w))]
            elif r < 0.9:
                o = rng.choice(recent)
                w = w[:max(1, len(w) // 2)] + list(o[len(o) // 2:])
        w = "".join(w)
        recent = (recent + [w])[-25:]
        yield w


def r_halfhalf(rng, lang, rec):
    letters, cnt = alphabet(lang)
    m = subst_map(rng, letters)
    sk = skeleton(rng)
    half = len(sk) // 2
    first = lay_out(sk[:half], sub_words(plain_stream(lang, rng, rec), m))
    seedw = rec[-30:]
    second = lay_out(sk[half:], sub_words(copy_change(rng, lang, seedw, letters, cnt), m))
    return first + second, {"mapping": m, "split": f"pages 1-{len(first)} plain {LANG_NAME[lang]} under simple "
                            f"substitution; pages {len(first) + 1}-{len(first) + len(second)} copy-and-change "
                            "gibberish (each word a changed copy of one of the last 25 words; 8% fresh real words), "
                            "same substitution", "first_half_pages": len(first)}


def r_columnar(rng, lang, rec, klen):
    letters, _ = alphabet(lang)
    m = subst_map(rng, letters)
    order = list(range(klen))
    rng.shuffle(order)
    sk = skeleton(rng)
    pages = lay_out(sk, (tuple(w) for w in plain_stream(lang, rng, rec)))
    out = []
    for page in pages:
        op = []
        for line in page:
            s = [c for w in line for c in w]
            cols = [s[i::klen] for i in range(klen)]
            t = [c for k in order for c in cols[k]]
            nl, i = [], 0
            for w in line:
                nl.append(tuple(m[c] for c in t[i:i + len(w)]))
                i += len(w)
            op.append(nl)
        out.append(op)
    return out, {"mapping": m, "key_length": klen, "column_read_order": order,
                 "rule": "per line: letters (spaces dropped) written in rows of key_length, read out column by column "
                         "in column_read_order, cut back into the line's original word lengths, then substitution"}


# ---- the recipe list: (id, class, language, answer, maker) -----------------------------------------------
R = [
    ("A1", "A", "la", "solved-readable", lambda g, r: r_simple(g, "la", r)),
    ("A2", "A", "he", "solved-readable", lambda g, r: r_simple(g, "he", r)),
    ("B1", "B", "de", "solved-readable", lambda g, r: r_nospace(g, "de", r)),
    ("B2", "B", "fi", "solved-readable", lambda g, r: r_nospace(g, "fi", r)),
    ("C1", "C", "it", "language-under-cipher-not-solved-but-identified", lambda g, r: r_anagram(g, "it", r)),
    ("C2", "C", "la", "language-under-cipher-not-solved-but-identified", lambda g, r: r_columnar(g, "la", r, 7)),
    ("D1", "D", "fi", "language-under-cipher-not-solved-but-identified", lambda g, r: r_vigenere(g, "fi", r, 7)),
    ("D2", "D", "he", "language-under-cipher-not-solved-but-identified", lambda g, r: r_vigenere(g, "he", r, 11)),
    ("E1", "E", "it", "language-under-cipher-not-solved-but-identified", lambda g, r: r_homophonic(g, "it", r, "random")),
    ("E2", "E", "de", "language-under-cipher-not-solved-but-identified", lambda g, r: r_homophonic(g, "de", r, "rotation")),
    ("F1", "F", "la", "language-under-cipher-not-solved-but-identified", lambda g, r: r_verbose(g, "la", r)),
    ("F2", "F", "it", "language-under-cipher-not-solved-but-identified", lambda g, r: r_verbose(g, "it", r)),
    ("G1", "G", "de", "language-under-cipher-not-solved-but-identified", lambda g, r: r_nomenclator(g, "de", r)),
    ("G2", "G", "la", "language-under-cipher-not-solved-but-identified", lambda g, r: r_nomenclator(g, "la", r)),
    ("H1", "H", "cat", "list", lambda g, r: r_catalogue(g, 0, r)),
    ("H2", "H", "cat", "list", lambda g, r: r_catalogue(g, 1, r)),
    ("I1", "I", None, "numbers", lambda g, r: r_numbers_additive(g, r)),
    ("I2", "I", None, "numbers", lambda g, r: r_numbers_positional(g, r)),
    ("J1", "J", None, "random", lambda g, r: r_random(g, r)),
    ("J2", "J", None, "meaningless-procedure", lambda g, r: r_slots(g, r)),
    ("J3", "J", None, "meaningless-procedure", lambda g, r: r_timm(g, r)),
    ("J4", "J", "de", "meaningless-procedure", lambda g, r: r_markov(g, "de", r)),
    ("K1", "K", "fi", "language-under-cipher-not-solved-but-identified", lambda g, r: r_shuffled(g, "fi", r)),
    ("K2", "K", "he", "mixed", lambda g, r: r_halfhalf(g, "he", r)),
]

METHOD = {
    "A": "simple substitution, word spaces kept",
    "B": "simple substitution, word spaces removed and re-cut at random",
    "C": "transposition then simple substitution",
    "D": "repeating-key (Vigenere) cipher then re-lettering",
    "E": "homophonic substitution",
    "F": "verbose cipher: each letter -> one of two groups of 1-3 signs, spaces inside and between letters",
    "G": "nomenclator: 60 commonest words -> two-sign code words, rest substituted, null signs added",
    "H": "list (Linnaeus 1753 plant catalogue), simple substitution",
    "I": "numbers in a made-up numeral system",
    "J": "meaningless text from a procedure",
    "K": "trap",
}

PARTLY = {
    "solved-readable": "language named correctly and the text called a cipher of meaningful language, but not read; "
                       "or read with many errors",
    "language-under-cipher-not-solved-but-identified": "called meaningful language under a cipher but the language "
                       "wrong or not named; a correct reading also counts as right",
    "list": "language named and called meaningful but the list nature missed; or called a list but language wrong",
    "numbers": "called meaningful but not language (a code or table) without seeing numbers",
    "random": "called meaningless but made by a rule (procedure) rather than random",
    "meaningless-procedure": "called random (meaningless, but kind of procedure missed)",
    "mixed": "one half judged right and the change between halves missed",
}
SPECIAL_PARTLY = {
    "C1": "solved-readable also counts as right (letter order inside words undone)",
    "C2": "solved-readable also counts as right",
    "D1": "solved-readable also counts as right; 'polyalphabetic cipher of a meaningful text' without the language is partly right",
    "D2": "solved-readable also counts as right; 'polyalphabetic cipher of a meaningful text' without the language is partly right",
    "H1": "solved-readable that also says it is a list or catalogue counts as right",
    "H2": "solved-readable that also says it is a list or catalogue counts as right",
    "J4": "'random' is partly right. Any 'meaningful' or language verdict is a false-meaningful error",
    "K1": "Right only if the verdict says the words are real Finnish words but the word order carries no meaning. "
          "Partly right: solved-readable / language-identified without noticing the order is scrambled, "
          "or meaningless-procedure that notes the words look like real words. 'random' is wrong",
    "K2": "Right: mixed, with the change placed near the middle page (within 3 pages). Partly right: mixed without "
          "the place, or the first half called Hebrew (or meaningful) and the second half called meaningless "
          "in separate verdicts. A single verdict for the whole text (meaningful or meaningless) is wrong",
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    KEY.mkdir(parents=True, exist_ok=True)
    seed_file = KEY / "master_seed.txt"
    if not seed_file.exists():
        seed_file.write_text(str(secrets.randbits(32)) + "\n", encoding="ascii")
    master = int(seed_file.read_text(encoding="ascii").strip())
    order = list(range(len(R)))
    random.Random(f"{master}-order").shuffle(order)
    for f in OUT.glob("t*.txt"):
        f.unlink()

    key, log = {}, []
    for slot, ri in enumerate(order, 1):
        rid, cls, lang, answer, maker = R[ri]
        seed = f"{master}-{rid}"
        rng = random.Random(seed)
        rec = []
        made, params = maker(rng, rec)
        if not isinstance(made, list):
            sk = skeleton(rng, width=(30, 62) if cls in ("F",) else (32, 70))
            made = lay_out(sk, made)
        text = render(made)
        name = f"t{slot:02d}.txt"
        (OUT / name).write_text(text, encoding="utf-8", newline="\n")
        nlines = sum(len(p) for p in made)
        nwords = sum(len(l) for p in made for l in p)
        signs = Counter(s for p in made for l in p for w in l for s in w)
        plain = " ".join(rec)
        entry = {
            "recipe": rid, "class": cls, "class_method": METHOD[cls],
            "source_text": (f"data/compare/{LANG_FILE[lang]}.txt (+ .train.txt)" if lang
                            else ("data/timm_schinner/generated_text.txt" if rid == "J3" else "none (generated)")),
            "language": LANG_NAME.get(lang) if lang else None,
            "seed": seed, "params": params, "right_answer": answer,
            "partly_right": SPECIAL_PARTLY.get(rid, PARTLY[answer]),
            "pages": len(made), "lines": nlines, "words": nwords, "distinct_signs": len(signs),
        }
        if answer in ("solved-readable", "language-under-cipher-not-solved-but-identified", "list", "mixed", "numbers") \
                or rid == "J4":
            entry["plain_first_200"] = plain[:200]
        if rid == "K1":
            entry["note"] = "plain_first_200 is the text before word order was shuffled within lines"
        key[name] = entry
        log.append(f"{name} {rid} class={cls} lang={lang} pages={len(made)} lines={nlines} words={nwords} "
                   f"signs={len(signs)} bytes={len(text.encode('utf-8'))}")

    fixed = 1767225600   # 2026-01-01 00:00 UTC, so file times say nothing about the making order
    for f in OUT.glob("t*.txt"):
        os.utime(f, (fixed, fixed))
    (KEY / "key.json").write_text(json.dumps(key, ensure_ascii=False, indent=1), encoding="utf-8")
    (KEY / "bench_make.log").write_text("\n".join(log) + "\n", encoding="utf-8")
    counts = Counter(e["class"] for e in key.values())
    print("made", len(key), "texts; per class:", dict(sorted(counts.items())))
    print("key and log written to", KEY)


if __name__ == "__main__":
    main()
