"""Control texts of known kind for calibrating the any2 checks. New seeds and new cuts (not the any_bench_controls
ones).

Plain text for the language controls comes from the FIRST part of each comparison book (data/compare/<name>.txt,
the first 38,000 words), which the any2 shelf (data/shelf3) does not use; German controls come from the Tucher
book while the German shelf is the Copiale text, so German controls also measure the cost of an unfamiliar
spelling. The Linnaeus catalogue is used only as a control for the list check, never as a language model.

Recipes: my own versions of each kind, written after the old benchmark key became public (training material), with
parameters drawn at random around and beyond the old recipes so that marks are not fitted to one setting.

Every control: pages -> lines -> words, each sign one private-use character, signs labelled at random.
"""
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT  # noqa: E402

COMPARE = ROOT / "data" / "compare"
TS = ROOT / "data" / "timm_schinner" / "generated_text.txt"
BOOK = {"latin": "latin_1484_travel", "italian": "italian_1350s_chronicle", "german": "german_1464_building",
        "hebrew": "hebrew_1204_philosophy", "finnish": "finnish_1849_verse", "catalogue": "latin_1753_catalogue"}
CODE0 = 0xE400
_WORDS = {}


def main_words(lang):
    if lang not in _WORDS:
        _WORDS[lang] = (COMPARE / f"{BOOK[lang]}.txt").read_text(encoding="utf-8").split()
    return _WORDS[lang]


def shape(rng, pages=14):
    return [[rng.randint(5, 12) for _ in range(rng.randint(22, 34))] for _ in range(pages)]


def n_of(sh):
    return sum(map(sum, sh))


def pour(words, sh):
    it = iter(words)
    out = []
    for page in sh:
        p = []
        for k in page:
            line = [w for w in (next(it, None) for _ in range(k)) if w is not None]
            if line:
                p.append(line)
        if p:
            out.append(p)
    return out


def cut(lang, rng, n):
    w = main_words(lang)
    s = rng.randrange(0, max(1, len(w) - n))
    return w[s:s + n]


def relabel(pages, rng):
    signs = sorted({ch for p in pages for l in p for w in l for ch in w})
    codes = [chr(CODE0 + i) for i in range(len(signs))]
    rng.shuffle(codes)
    key = dict(zip(signs, codes))
    return [[["".join(key[c] for c in w) for w in l] for l in p] for p in pages]


def sign_pool(rng, k):
    return [chr(0xE800 + i) for i in rng.sample(range(200), k)]


def wordlen_dist(lang):
    c = Counter(len(w) for w in main_words(lang))
    return list(c), list(c.values())


# ---------------- ciphers of real language ----------------

def plain_sub(lang, rng):
    sh = shape(rng)
    return relabel(pour(cut(lang, rng, n_of(sh)), sh), rng), {}


def respaced(lang, rng):
    sh = shape(rng)
    pages = pour(cut(lang, rng, n_of(sh)), sh)
    lens, wts = wordlen_dist(lang)
    out = []
    for p in pages:
        np_ = []
        for line in p:
            s = "".join(line)
            ws = []
            while s:
                k = rng.choices(lens, wts)[0]
                ws.append(s[:k])
                s = s[k:]
            np_.append(ws)
        out.append(np_)
    return relabel(out, rng), {}


def inword(lang, rng):
    sh = shape(rng)
    pages = pour(cut(lang, rng, n_of(sh)), sh)
    return relabel([[["".join(rng.sample(w, len(w))) for w in l] for l in p] for p in pages], rng), {}


def columnar(lang, rng, keyed=True):
    sh = shape(rng)
    width = rng.randint(4, 10)
    order = list(range(width))
    if keyed:
        rng.shuffle(order)
    pages = pour(cut(lang, rng, n_of(sh)), sh)
    out = []
    for p in pages:
        np_ = []
        for line in p:
            s = "".join(line)
            rows = -(-len(s) // width)
            ct = "".join(s[r * width + j] for j in order for r in range(rows) if r * width + j < len(s))
            ws, at = [], 0
            for w in line:
                ws.append(ct[at:at + len(w)])
                at += len(w)
            np_.append(ws)
        out.append(np_)
    return relabel(out, rng), {"width": width, "keyed": keyed}


def vigenere(lang, rng):
    sh = shape(rng)
    words = cut(lang, rng, n_of(sh))
    alpha = sorted(set("".join(words)))
    pos = {c: i for i, c in enumerate(alpha)}
    period = rng.randint(4, 14)
    key = [rng.randrange(len(alpha)) for _ in range(period)]
    t, out = 0, []
    for w in words:
        cw = ""
        for ch in w:
            cw += alpha[(pos[ch] + key[t % period]) % len(alpha)]
            t += 1
        out.append(cw)
    return relabel(pour(out, sh), rng), {"period": period}


def homophonic(lang, rng):
    sh = shape(rng)
    words = cut(lang, rng, n_of(sh))
    lc = Counter("".join(words))
    total = rng.randint(45, 70)
    letters = [c for c, _ in lc.most_common()]
    k = {c: 1 for c in letters}
    spare = max(0, total - len(letters))
    tot = sum(lc.values())
    for c in letters:
        k[c] += round(spare * lc[c] / tot)
    pool = iter(chr(0xE500 + i) for i in range(1000))
    homs = {c: [next(pool) for _ in range(k[c])] for c in letters}
    rot = rng.random() < 0.5
    turn = Counter()
    out = []
    for w in words:
        s = ""
        for ch in w:
            if rot:
                s += homs[ch][turn[ch] % len(homs[ch])]
                turn[ch] += 1
            else:
                s += rng.choice(homs[ch])
        out.append(s)
    return relabel(pour(out, sh), rng), {"signs": total, "rotation": rot}


def verbose(lang, rng):
    sh = shape(rng)
    words = cut(lang, rng, n_of(sh))
    letters = sorted(set("".join(words)))
    pool = sign_pool(rng, rng.randint(12, 20))
    variants = rng.choice([1, 2, 2, 3])
    groups, used = {}, set()
    for c in letters:
        gs = []
        while len(gs) < variants:
            g = "".join(rng.choice(pool) for _ in range(rng.choice([1, 2, 2, 3, 3])))
            if g not in used:
                used.add(g)
                gs.append(g)
        groups[c] = gs
    pw, pl, pi = rng.uniform(0.5, 0.8), rng.uniform(0.1, 0.3), rng.uniform(0.0, 0.1)
    stream = []      # list of (sign, space_before)
    for w in words:
        for j, ch in enumerate(w):
            g = rng.choice(groups[ch])
            for i, s in enumerate(g):
                if i == 0:
                    sp = (pw if j == 0 else pl)
                else:
                    sp = pi
                stream.append((s, rng.random() < sp))
    toks, cur = [], ""
    for s, sp in stream:
        if sp and cur:
            toks.append(cur)
            cur = ""
        cur += s
    if cur:
        toks.append(cur)
    return relabel(pour(toks, sh), rng), {"variants": variants, "space": (round(pw, 2), round(pl, 2), round(pi, 2))}


def nomenclator(lang, rng):
    sh = shape(rng)
    words = cut(lang, rng, n_of(sh))
    ncode = rng.randint(30, 90)
    top = [w for w, _ in Counter(main_words(lang)).most_common(ncode)]
    calpha = sign_pool(rng, rng.randint(6, 12))
    clen = rng.choice([2, 2, 3])
    codes, used = {}, set()
    for w in top:
        while True:
            c = "".join(rng.choice(calpha) for _ in range(clen if rng.random() < 0.8 else rng.randint(1, 3)))
            if c not in used:
                used.add(c)
                codes[w] = c
                break
    nulls = [chr(0xE700 + i) for i in range(rng.randint(2, 5))]
    rin, rword = rng.uniform(0.0, 0.1), rng.uniform(0.0, 0.05)
    out = []
    for w in words:
        s = codes.get(w, w)
        if rng.random() < rin:
            i = rng.randrange(len(s) + 1)
            s = s[:i] + rng.choice(nulls) + s[i:]
        out.append(s)
        if rng.random() < rword:
            out.append("".join(rng.choice(nulls) for _ in range(rng.randint(1, 3))))
    return relabel(pour(out, sh), rng), {"codes": ncode, "code length": clen}


def catalogue(lang, rng):
    sh = shape(rng)
    return relabel(pour(cut("catalogue", rng, n_of(sh)), sh), rng), {}


def markov(lang, rng, order=None):
    order = order or rng.choice([2, 3, 3, 4])
    sh = shape(rng)
    train = " ".join(main_words(lang))
    table = defaultdict(Counter)
    for i in range(len(train) - order):
        table[train[i:i + order]][train[i + order]] += 1
    need = n_of(sh)
    state, out, cur = train[:order], [], ""
    while len(out) < need:
        nxt = table.get(state)
        if not nxt:
            state = train[:order]
            continue
        ch = rng.choices(list(nxt), list(nxt.values()))[0]
        state = state[1:] + ch
        if ch == " ":
            if cur:
                out.append(cur)
            cur = ""
        else:
            cur += ch
    return relabel(pour(out, sh), rng), {"order": order}


def salad(lang, rng):
    sh = shape(rng)
    pages = pour(cut(lang, rng, n_of(sh)), sh)
    if rng.random() < 0.5:
        pages = [[rng.sample(l, len(l)) for l in p] for p in pages]
        how = "inside each line"
    else:
        ws = [w for p in pages for l in p for w in l]
        rng.shuffle(ws)
        pages = pour(ws, sh)
        how = "whole text"
    return relabel(pages, rng), {"shuffled": how}


# ---------------- no language ----------------

def random_signs(lang, rng):
    sh = shape(rng)
    k = rng.randint(16, 34)
    pool = sign_pool(rng, k)
    lens, wts = wordlen_dist(rng.choice(["latin", "italian", "finnish"]))
    return [[["".join(rng.choice(pool) for _ in range(rng.choices(lens, wts)[0])) for _ in range(n)] for n in page]
            for page in sh], {"signs": k}


def grammar(lang, rng):
    sh = shape(rng)
    pool = sign_pool(rng, rng.randint(14, 24))
    nslots = rng.randint(3, 7)
    slots = []
    for _ in range(nslots):
        opts = ["".join(rng.choice(pool) for _ in range(rng.randint(1, 2))) for _ in range(rng.randint(3, 9))]
        if rng.random() < 0.6:
            opts.append("")
        wts = [1 / (i + 1) ** rng.uniform(0.8, 1.5) for i in range(len(opts))]
        slots.append((opts, wts))
    out = []
    for page in sh:
        p = []
        for n in page:
            line = []
            while len(line) < n:
                w = "".join(rng.choices(o, wt)[0] for o, wt in slots)
                if w:
                    line.append(w)
            p.append(line)
        out.append(p)
    return out, {"slots": nslots}


def change(word, rng, alphabet):
    w = list(word)
    r = rng.random()
    if r < 0.4 and w:
        w[rng.randrange(len(w))] = rng.choice(alphabet)
    elif r < 0.7:
        w.insert(rng.randrange(len(w) + 1), rng.choice(alphabet))
    elif len(w) > 2:
        del w[rng.randrange(len(w))]
    return "".join(w)


def copy_change_from(seed_words, n, rng, fresh_words=None, reach=25, fresh=0.08):
    alphabet = sorted(set("".join(seed_words)))
    hist = list(seed_words[-reach:])
    out = []
    while len(out) < n:
        if fresh_words and rng.random() < fresh:
            w = rng.choice(fresh_words)
        else:
            w = hist[-rng.randint(1, min(reach, len(hist)))]
            if rng.random() < 0.7:
                w = change(w, rng, alphabet)
        out.append(w)
        hist.append(w)
    return out


def copy_change(lang, rng):
    sh = shape(rng)
    if rng.random() < 0.5 and TS.exists():
        lines = [l.split() for l in TS.read_text(encoding="utf-8").splitlines() if l.split()]
        s = rng.randrange(0, max(1, len(lines) - 400))
        ws = [w for l in lines[s:s + 600] for w in l]
        return relabel(pour(ws, sh), rng), {"source": "Timm-Schinner sample"}
    seed = cut(lang, rng, 40)
    return relabel(pour(copy_change_from(seed, n_of(sh), rng, main_words(lang)), sh), rng), {"source": "own maker"}


ROMAN = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
         (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]


def roman(v, sub):
    out = ""
    for val, s in ROMAN:
        if not sub and len(s) == 2:
            continue
        while v >= val:
            out += s
            v -= val
    return out


def numbers(lang, rng):
    sh = shape(rng)
    kind = rng.choice(["additive", "positional", "accounts"])

    def value():
        r = rng.random()
        return rng.randint(1, 60) if r < 0.5 else int(10 ** rng.uniform(1.7, 3.3)) if r < 0.8 else rng.randint(1300, 1500)
    if kind == "additive":
        sub = rng.random() < 0.5
        ws = [roman(value(), sub) for _ in range(n_of(sh))]
    else:
        base = rng.choice([10, 12, 16, 20])
        digits = [chr(0xE600 + i) for i in range(base)]

        def write(v):
            d = []
            while v:
                d.append(v % base)
                v //= base
            return "".join(digits[x] for x in reversed(d)) or digits[0]
        if kind == "positional":
            ws = [write(value()) for _ in range(n_of(sh))]
        else:
            units = ["".join(chr(0xE680 + rng.randrange(20)) for _ in range(rng.randint(2, 5))) for _ in range(5)]
            ws = []
            while len(ws) < n_of(sh):
                grp = [rng.randint(1, 300) for _ in range(rng.randint(2, 5))]
                for v in grp:
                    ws += [write(v), rng.choice(units)]
                if rng.random() < 0.3:
                    ws += [units[0] + units[1], write(sum(grp))]
    return relabel(pour(ws, sh), rng), {"system": kind}


def mixed(lang, rng):
    """Half real text, half copy-and-change grown from it (same signs), or half real, half letter chain."""
    sh = shape(rng, pages=rng.randint(12, 18))
    half = len(sh) // 2
    n1 = n_of(sh[:half])
    real = cut(lang, rng, n1)
    if rng.random() < 0.6:
        rest = copy_change_from(real, n_of(sh[half:]), rng, real)
        how = "copy-and-change"
    else:
        rest = None
        how = "letter chain"
    p1 = pour(real, sh[:half])
    if rest is not None:
        p2 = pour(rest, sh[half:])
        return relabel(p1 + p2, rng), {"change after page": half, "second half": how}
    # letter chain: make it in letters, not relabelled, then join and relabel together
    order = 3
    train = " ".join(main_words(lang))
    table = defaultdict(Counter)
    for i in range(len(train) - order):
        table[train[i:i + order]][train[i + order]] += 1
    need = n_of(sh[half:])
    state, out, cur = train[:order], [], ""
    while len(out) < need:
        nxt = table.get(state)
        if not nxt:
            state = train[:order]
            continue
        ch = rng.choices(list(nxt), list(nxt.values()))[0]
        state = state[1:] + ch
        if ch == " ":
            if cur:
                out.append(cur)
            cur = ""
        else:
            cur += ch
    return relabel(p1 + pour(out, sh[half:]), rng), {"change after page": half, "second half": how}


KINDS = {"plain_sub": plain_sub, "respaced": respaced, "inword": inword,
         "columnar": lambda l, r: columnar(l, r, keyed=r.random() < 0.6), "vigenere": vigenere,
         "homophonic": homophonic, "verbose": verbose, "nomenclator": nomenclator, "catalogue": catalogue,
         "markov": markov, "salad": salad, "random": random_signs, "grammar": grammar, "copy_change": copy_change,
         "numbers": numbers, "mixed": mixed}
LANG_FREE = {"catalogue", "random", "grammar", "numbers"}
EXPECT = {"plain_sub": "solved-readable", "respaced": "solved-readable", "inword": "language-under-cipher",
          "columnar": "language-under-cipher", "vigenere": "language-under-cipher",
          "homophonic": "language-under-cipher", "verbose": "language-under-cipher",
          "nomenclator": "language-under-cipher", "catalogue": "list", "markov": "meaningless-procedure",
          "salad": "language-under-cipher", "random": "random", "grammar": "meaningless-procedure",
          "copy_change": "meaningless-procedure", "numbers": "numbers", "mixed": "mixed"}


def make(kind, lang, seed):
    rng = random.Random(f"any2-{kind}-{lang}-{seed}")
    pages, info = KINDS[kind](lang, rng)
    info.update({"kind": kind, "lang": lang, "seed": seed})
    return pages, info
