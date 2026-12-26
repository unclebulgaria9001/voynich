"""Controls of known kind for calibrating the blind benchmark checks. Built ONLY from the FIRST half of each
comparison book (the shelf in data/shelf2 holds the second half), or from nothing at all (generated texts).

None of this reads data/benchmark_key or src/bench_make.py. The recipes here are my own guesses at each kind,
written from the general description in BENCHMARK.md; they are not the benchmark's recipes.

Every control comes back as pages -> lines -> words, each sign one private-use character, signs labelled at random.
"""
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import controls  # noqa: E402
from any_shelf2 import halves  # noqa: E402

CODE0 = 0xE100
PAGES, LINES = 16, 30


def shape(seed, pages=PAGES, lines=LINES):
    rng = random.Random(seed)
    return [[rng.randint(5, 12) for _ in range(lines)] for _ in range(pages)]


def relabel(pages, seed):
    """Every distinct sign gets a random private-use character (the benchmark's made-up signs)."""
    rng = random.Random(seed)
    signs = sorted({ch for p in pages for l in p for w in l for ch in w})
    codes = [chr(CODE0 + i) for i in range(len(signs))]
    rng.shuffle(codes)
    key = dict(zip(signs, codes))
    return [[["".join(key[c] for c in w) for w in l] for l in p] for p in pages]


def first_half_words(lang, seed, n):
    words = halves(lang)[0]
    start = random.Random(seed).randrange(0, max(1, len(words) - n))
    return words[start:start + n]


def poured(words, seed):
    return controls.pour(words, shape(seed))


def n_words(seed):
    return sum(map(sum, shape(seed)))


# ---------- cipher controls of real language ----------

def plain_sub(lang, seed):
    return relabel(poured(first_half_words(lang, seed, n_words(seed)), seed), seed)


def respaced(lang, seed, gap=0.2):
    rng = random.Random(seed + 1)
    pages = poured(first_half_words(lang, seed, n_words(seed)), seed)
    out = []
    for p in pages:
        newp = []
        for line in p:
            s = "".join(line)
            words, cur = [], ""
            for ch in s:
                cur += ch
                if rng.random() < gap:
                    words.append(cur)
                    cur = ""
            if cur:
                words.append(cur)
            newp.append(words)
        out.append(newp)
    return relabel(out, seed)


def inword(lang, seed):
    rng = random.Random(seed + 2)
    pages = poured(first_half_words(lang, seed, n_words(seed)), seed)
    return relabel([[["".join(rng.sample(w, len(w))) for w in l] for l in p] for p in pages], seed)


def columnar(lang, seed, width=None, keep_lengths=True):
    rng = random.Random(seed + 3)
    width = width or rng.randint(3, 9)
    pages = poured(first_half_words(lang, seed, n_words(seed)), seed)
    out = []
    for p in pages:
        newp = []
        for line in p:
            s = "".join(line)
            rows = -(-len(s) // width)
            ct = "".join(s[r * width + j] for j in range(width) for r in range(rows) if r * width + j < len(s))
            words, at = [], 0
            lengths = [len(w) for w in line] if keep_lengths else None
            if lengths:
                for ln in lengths:
                    words.append(ct[at:at + ln])
                    at += ln
            newp.append(words)
        out.append(newp)
    return relabel(out, seed), width


def alphabet(lang):
    words = halves(lang)[1][:20000]
    lc = set("".join(words))
    return sorted(lc) if lang.startswith("hebrew") else sorted(lc | set("abcdefghijklmnopqrstuvwxyz"))


def vigenere(lang, seed, period=None):
    rng = random.Random(seed + 4)
    period = period or rng.randint(5, 12)
    alpha = alphabet(lang)
    pos = {c: i for i, c in enumerate(alpha)}
    key = [rng.randrange(len(alpha)) for _ in range(period)]
    pages = poured(first_half_words(lang, seed, n_words(seed)), seed)
    t = 0
    out = []
    for p in pages:
        newp = []
        for line in p:
            nl = []
            for w in line:
                cw = ""
                for ch in w:
                    cw += alpha[(pos[ch] + key[t % period]) % len(alpha)]
                    t += 1
                nl.append(cw)
            newp.append(nl)
        out.append(newp)
    return relabel(out, seed), period


def homophonic(lang, seed, total=50):
    words = first_half_words(lang, seed, n_words(seed))
    cw, _ = controls.homophonic(words, seed, signs_total=total)
    return relabel(poured(cw, seed), seed)


def verbose(lang, seed, random_spaces=False):
    words = first_half_words(lang, seed, n_words(seed))
    cw, _ = controls.verbose(words, seed)
    pages = poured(cw, seed)
    if random_spaces:
        rng = random.Random(seed + 5)
        out = []
        for p in pages:
            newp = []
            for line in p:
                s = "".join(line)
                ws, cur = [], ""
                for ch in s:
                    cur += ch
                    if rng.random() < 0.25:
                        ws.append(cur)
                        cur = ""
                if cur:
                    ws.append(cur)
                newp.append(ws)
            out.append(newp)
        pages = out
    return relabel(pages, seed)


def nomenclator(lang, seed, codes=40, nulls=3, null_rate=0.05):
    rng = random.Random(seed + 6)
    words = first_half_words(lang, seed, n_words(seed))
    top = [w for w, _ in Counter(words).most_common(codes)]
    code = {w: chr(0xE800 + i) for i, w in enumerate(top)}
    null = [chr(0xE900 + i) for i in range(nulls)]
    out = []
    for w in words:
        s = code.get(w, w)
        s2 = ""
        for ch in s:
            if rng.random() < null_rate:
                s2 += rng.choice(null)
            s2 += ch
        out.append(s2)
    return relabel(poured(out, seed), seed)


def markov(lang, seed, order=3):
    rng = random.Random(seed + 7)
    train = " ".join(halves(lang)[0])
    table = defaultdict(Counter)
    for i in range(len(train) - order):
        table[train[i:i + order]][train[i + order]] += 1
    need = n_words(seed)
    state = train[:order]
    out, cur = [], ""
    while len(out) < need:
        nxt = table.get(state)
        if not nxt:
            state = " " + rng.choice(train.split())[:order - 1]
            continue
        ch = rng.choices(list(nxt), list(nxt.values()))[0]
        state = state[1:] + ch
        if ch == " ":
            if cur:
                out.append(cur)
            cur = ""
        else:
            cur += ch
    return relabel(poured(out, seed), seed)


def salad(lang, seed):
    words = first_half_words(lang, seed, n_words(seed))
    random.Random(seed + 8).shuffle(words)
    return relabel(poured(words, seed), seed)


def catalogue(seed):
    return relabel(poured(first_half_words("latin_1753_catalogue", seed, n_words(seed)), seed), seed)


# ---------- language-free controls ----------

def random_signs(seed, nsigns=None):
    rng = random.Random(seed + 9)
    nsigns = nsigns or rng.randint(20, 40)
    sh = shape(seed)
    return [[["".join(chr(CODE0 + rng.randrange(nsigns)) for _ in range(rng.randint(1, 9))) for _ in range(k)]
             for k in page] for page in sh]


def grammar(seed):
    """Words from slots (front, middle, end), chosen with fixed weights, each word independent of the last."""
    rng = random.Random(seed + 10)
    sig = [chr(CODE0 + i) for i in range(rng.randint(16, 24))]

    def part():
        return "".join(rng.choice(sig) for _ in range(rng.randint(0, 2)))
    slots = [[part() for _ in range(rng.randint(5, 10))] for _ in range(3)]
    weights = [[rng.random() ** 2 for _ in s] for s in slots]
    sh = shape(seed)
    out = []
    for page in sh:
        newp = []
        for k in page:
            line = []
            while len(line) < k:
                w = "".join(rng.choices(s, wt)[0] for s, wt in zip(slots, weights))
                if w:
                    line.append(w)
            newp.append(line)
        out.append(newp)
    return out


def copy_change(seed):
    return relabel(controls.self_copy(shape(seed), seed), seed)


ROMAN = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
         (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]


def roman(v, subtractive):
    out = ""
    for val, s in ROMAN:
        if not subtractive and len(s) == 2:
            continue
        while v >= val:
            out += s
            v -= val
    return out


def numbers(seed, kind="additive"):
    rng = random.Random(seed + 11)
    sh = shape(seed)

    def value():
        return int(10 ** rng.uniform(0, 3.6))
    if kind == "positional":
        base = rng.choice([10, 12, 20])

        def write(v):
            d = []
            while v:
                d.append(v % base)
                v //= base
            return "".join(chr(0xE300 + x) for x in reversed(d)) or chr(0xE300)
    else:
        sub = kind == "subtractive"

        def write(v):
            return roman(v, sub)
    pages = [[[write(value()) for _ in range(k)] for k in page] for page in sh]
    return relabel(pages, seed)


LANG_KINDS = ["plain_sub", "respaced", "inword", "columnar", "vigenere", "homophonic", "verbose", "verbose_rs",
              "nomenclator", "markov", "salad"]
FREE_KINDS = ["catalogue", "random", "grammar", "copy_change", "numbers_add", "numbers_sub", "numbers_pos"]


def make(kind, lang, seed):
    """Returns (pages, info)."""
    if kind == "plain_sub":
        return plain_sub(lang, seed), {}
    if kind == "respaced":
        return respaced(lang, seed), {}
    if kind == "inword":
        return inword(lang, seed), {}
    if kind == "columnar":
        p, w = columnar(lang, seed)
        return p, {"width": w}
    if kind == "vigenere":
        p, per = vigenere(lang, seed)
        return p, {"period": per}
    if kind == "homophonic":
        return homophonic(lang, seed), {}
    if kind == "verbose":
        return verbose(lang, seed), {}
    if kind == "verbose_rs":
        return verbose(lang, seed, random_spaces=True), {}
    if kind == "nomenclator":
        return nomenclator(lang, seed), {}
    if kind == "markov":
        return markov(lang, seed), {}
    if kind == "salad":
        return salad(lang, seed), {}
    if kind == "catalogue":
        return catalogue(seed), {}
    if kind == "random":
        return random_signs(seed), {}
    if kind == "grammar":
        return grammar(seed), {}
    if kind == "copy_change":
        return copy_change(seed), {}
    if kind == "numbers_add":
        return numbers(seed, "additive"), {}
    if kind == "numbers_sub":
        return numbers(seed, "subtractive"), {}
    if kind == "numbers_pos":
        return numbers(seed, "positional"), {}
    raise ValueError(kind)
