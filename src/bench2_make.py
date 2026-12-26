"""Second blind known-answer test set ("benchmark 2") for the text-analysis pipeline.

The first set's key is public, so this builds a fresh, sealed one. The recipe functions are in this file; which
texts exist, which books they come from and how many of each kind there are live only in the sealed folder:

    <key>/plan.json        the recipe list
    <key>/books.json       the source books (public-domain plain texts) and the line ranges used
    <key>/raw/             the downloaded books (untrusted input: read as data only)
    <key>/master_seed.txt  made at random on the first run, then reused

Writes data/benchmark2/texts/<name>.txt (texts only, random names, all written in one pass in shuffled order, all
with the same file time) and, in the sealed folder: key.json, files.md (the per-file table) and bench2_make.log
(sizes, the download record with SHA-256, and the round-trip checks).

    python -I -X utf8 src/bench2_make.py data/benchmark2_key

No Voynich page is read. Nothing is downloaded by this script.
"""
import copy
import hashlib
import json
import math
import os
import random
import re
import secrets
import sys
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "benchmark2" / "texts"

SINGLES = [c for c in "abcdefghijklmnopqrstuvwxyz" if c not in "qx"]
POOL = SINGLES + ["q" + c for c in SINGLES] + ["x" + c for c in SINGLES]   # 72 signs, read unambiguously
SIGN_RE = re.compile(r"[qx][a-z]|[a-z]")



# =============================================================================================================
# reading the books (untrusted text: only parsed as data)
# =============================================================================================================
class Books:
    def __init__(self, keydir):
        self.keydir = keydir
        self.meta = {k: v for k, v in json.loads((keydir / "books.json").read_text(encoding="utf-8")).items()
                     if not k.startswith("_")}
        self._words, self._stops, self._alpha = {}, {}, {}
        self.reserved = {}

    def _clean_text(self, name):
        m = self.meta[name]
        raw = (self.keydir / "raw" / m["file"]).read_text(encoding="utf-8", errors="replace")
        lines = raw.splitlines()
        keep = []
        for a, b in m["ranges"]:
            for ln in lines[a:b]:
                s = ln.strip()
                if "drop_indented" in m["opts"] and ln.startswith("    "):
                    continue
                if "caps" in m["opts"]:
                    letters = [c for c in s if c.isalpha()]
                    if len(letters) >= 2 and all(c.isupper() for c in letters):
                        continue
                if "Illustration" in s:
                    continue
                keep.append(ln)
            keep.append("")
        t = "\n".join(keep)
        if "brackets" in m["opts"]:
            t = re.sub(r"\[[^\]]{0,400}\]", " ", t)
        if "parens" in m["opts"]:
            t = re.sub(r"\([^)]{0,200}\)", " ", t)
        if "underscore_tags" in m["opts"]:
            t = re.sub(r"_[^_\s]{1,8}\._", " ", t)
        if "plus_tags" in m["opts"]:
            t = re.sub(r"\+[^+\n]{0,60}\+", " ", t)
        return t

    def _norm(self, name, t):
        m = self.meta[name]
        if "word_chars" in m:                                    # a script other than the Latin alphabet
            if m.get("drop_chars"):
                t = re.sub("[" + m["drop_chars"] + "]", "", t)  # e.g. vowel points and accent marks
            return t
        t = t.lower()
        for a, b in (("ß", "ss"), ("æ", "ae"), ("œ", "oe"), ("ſ", "s"), ("ĳ", "ij"), ("ø", "o"), ("ð", "d"), ("þ", "th")):
            t = t.replace(a, b)
        t = unicodedata.normalize("NFD", t)
        t = "".join(c for c in t if not unicodedata.combining(c))
        return t

    def _load(self, name):
        t = self._norm(name, self._clean_text(name))
        word = "[" + self.meta[name]["word_chars"] + "]+" if "word_chars" in self.meta[name] else r"[a-z]+"
        toks = re.findall(word + r"|[.!?;]", t)
        words, stops = [], []
        for x in toks:
            if x in ".!?;":
                if stops and stops[-1] != ".":
                    stops.append(".")
            else:
                words.append(x)
                stops.append(x)
        self._words[name] = words
        self._stops[name] = stops
        c = Counter("".join(words))
        self._alpha[name] = ([ch for ch, _ in c.most_common()], c)

    def words(self, name):
        if name not in self._words:
            self._load(name)
        return self._words[name]

    def stops(self, name):
        self.words(name)
        return self._stops[name]

    def alphabet(self, name):
        self.words(name)
        return self._alpha[name]

    def segment(self, name, n, rng, with_stops=False):
        """A run of n words from a random place that does not overlap a run already given out from this book."""
        seq = self.stops(name) if with_stops else self.words(name)
        n = min(n, len(seq) // 2)
        taken = self.reserved.setdefault((name, with_stops), [])
        for _ in range(500):
            a = rng.randrange(0, max(1, len(seq) - n))
            if all(a + n <= x or a >= y for x, y in taken):
                taken.append((a, a + n))
                return seq[a:a + n], a
        # no free place of that size: halve it
        return self.segment(name, n // 2, rng, with_stops)

    def sha(self, name):
        p = self.keydir / "raw" / self.meta[name]["file"]
        return hashlib.sha256(p.read_bytes()).hexdigest(), p.stat().st_size


# =============================================================================================================
# page layout: pages of lines of tokens; a token is (signs tuple, fragment of truth)
# =============================================================================================================
class Ctx:
    """What has been placed on the current page so far (copy-and-change makers read it)."""
    def __init__(self):
        self.page, self.line, self.prev_page = [], [], []


def page_shapes(rng, shape):
    lpp, width, para = shape["lpp"], shape["width"], shape["para"]
    while True:
        nl = max(4, lpp + rng.randint(-2, 2))
        lines = []
        for i in range(nl):
            end = rng.random() < 1.0 / para or (i == nl - 1 and rng.random() < 0.4)
            w = max(3, int(width * rng.uniform(0.2, 0.7))) if end else max(6, int(width * rng.uniform(0.8, 1.1)))
            lines.append((w, end))
        yield lines


def lay_out(rng, shape, streams, select=None, max_tokens=10 ** 9, ctx=None):
    select = select or (lambda pi, para: "a")
    ctx = ctx or Ctx()
    pages, pend, placed, para, done = [], {}, 0, 0, False
    for pi, lines in enumerate(page_shapes(rng, shape)):
        page = []
        ctx.page = page
        for w, end in lines:
            key = select(pi, para)
            line, used = [], 0
            ctx.line = line
            while True:
                tok = pend.pop(key, None)
                if tok is None:
                    tok = next(streams[key], None)
                if tok is None:
                    done = True
                    break
                cost = len(tok[0]) + (1 if line else 0)
                if line and used + cost > w:
                    pend[key] = tok
                    break
                line.append(tok)
                used += cost
                placed += 1
                if placed >= max_tokens:
                    done = True
                    break
            if line:
                page.append(line)
            if end:
                para += 1
            if done:
                break
        if page:
            pages.append(page)
            ctx.prev_page = page
        if done:
            break
    return pages


def render(pages):
    return "\n\n".join("\n".join(" ".join("".join(t[0]) for t in line) for line in page) for page in pages) + "\n"


def parse(text):
    """The file as the test-taker sees it: pages -> lines -> words -> signs."""
    return [[[tuple(SIGN_RE.findall(w)) for w in ln.split()] for ln in pg.split("\n") if ln.strip()]
            for pg in text.strip("\n").split("\n\n")]


def flat(parsed):
    return [w for pg in parsed for ln in pg for w in ln]


def pick_signs(rng, n, exclude=()):
    free = [s for s in POOL if s not in exclude]
    return rng.sample(free, n)


def subst_map(rng, letters, exclude=()):
    return dict(zip(letters, pick_signs(rng, len(letters), exclude)))


def inv(m):
    return {v: k for k, v in m.items()}


# =============================================================================================================
# recipes. Each returns a dict: pages, params, decode(parsed)->str, frag_join(tokens)->str (the truth for the
# round trip), display (words in file order for "first 200 letters", or None), extra key fields
# =============================================================================================================
def join_frags(tokens):
    return "".join(t[1] for t in tokens)


def decode_letters(m):
    im = inv(m)
    return lambda parsed: "".join(im.get(s, "") for w in flat(parsed) for s in w)


def placed(pages):
    return [t for pg in pages for ln in pg for t in ln]


def word_tokens(words, m):
    for w in words:
        yield tuple(m[c] for c in w), w


def r_simple(B, rng, spec, shape, n):
    book = spec["book"]
    letters, _ = B.alphabet(book)
    m = subst_map(rng, letters)
    words, off = B.segment(book, n, rng)
    pages = lay_out(rng, shape, {"a": word_tokens(words, m)})
    return dict(pages=pages, params={"mapping": m, "start_word": off}, decode=decode_letters(m))


def r_plain(B, rng, spec, shape, n):
    book = spec["book"]
    letters, _ = B.alphabet(book)
    stop = spec.get("params", {}).get("stop_sign")
    m = subst_map(rng, letters + (["."] if stop else []))
    words, off = B.segment(book, n, rng, with_stops=bool(stop))

    def gen():
        for w in words:
            yield tuple(m[c] for c in w), ("" if w == "." else w)
    pages = lay_out(rng, shape, {"a": gen()})
    im = inv(m)
    dec = (lambda parsed: "".join(im[s] for w in flat(parsed) for s in w if im[s] != "."))
    return dict(pages=pages, params={"mapping": m, "start_word": off,
                                     "writing": "one sign per letter, word spaces kept, no cipher beyond the alphabet"
                                     + ("; a sign of its own (written as a separate word) marks sentence ends" if stop else "")},
                decode=dec)


def r_respace(B, rng, spec, shape, n):
    book = spec["book"]
    letters, _ = B.alphabet(book)
    m = subst_map(rng, letters)
    words, off = B.segment(book, n, rng)
    lens = [len(w) for w in B.words(book)]

    def gen():
        buf = list("".join(words))
        while buf:
            k = min(rng.choice(lens), len(buf))
            chunk = buf[:k]
            del buf[:k]
            yield tuple(m[c] for c in chunk), "".join(chunk)
    pages = lay_out(rng, shape, {"a": gen()})
    return dict(pages=pages, params={"mapping": m, "start_word": off,
                                     "recut": "word spaces removed, then cut again at random lengths drawn from the "
                                              "same book's word lengths"},
                decode=decode_letters(m), display=words)


def r_inword(B, rng, spec, shape, n):
    book = spec["book"]
    mode = spec["params"]["mode"]
    letters, _ = B.alphabet(book)
    m = subst_map(rng, letters)
    words, off = B.segment(book, n, rng)

    def gen():
        for w in words:
            l = list(w)
            if mode == "shuffle":
                rng.shuffle(l)
            else:
                l.reverse()
            yield tuple(m[c] for c in l), w
    pages = lay_out(rng, shape, {"a": gen()})
    im = inv(m)
    if mode == "shuffle":
        dec = lambda parsed: "|".join("".join(sorted(im[s] for s in w)) for w in flat(parsed))
        fj = lambda toks: "|".join("".join(sorted(t[1])) for t in toks)
    else:
        dec = lambda parsed: "".join("".join(im[s] for s in w)[::-1] for w in flat(parsed))
        fj = join_frags
    return dict(pages=pages, params={"mapping": m, "start_word": off,
                                     "transposition": "letters of each word shuffled at random" if mode == "shuffle"
                                     else "letters of each word written in reverse order",
                                     "then": "simple substitution"},
                decode=dec, frag_join=fj, inword=mode)


def r_vigenere(B, rng, spec, shape, n):
    book = spec["book"]
    klen = spec["params"]["klen"]
    letters, _ = B.alphabet(book)
    abc = sorted(letters)
    idx = {c: i for i, c in enumerate(abc)}
    key = [rng.randrange(len(abc)) for _ in range(klen)]
    m = subst_map(rng, abc)
    words, off = B.segment(book, n, rng)

    def gen():
        k = 0
        for w in words:
            out = []
            for c in w:
                out.append(m[abc[(idx[c] + key[k % klen]) % len(abc)]])
                k += 1
            yield tuple(out), w
    pages = lay_out(rng, shape, {"a": gen()})
    im = inv(m)

    def dec(parsed):
        out, k = [], 0
        for w in flat(parsed):
            for s in w:
                out.append(abc[(idx[im[s]] - key[k % klen]) % len(abc)])
                k += 1
        return "".join(out)
    return dict(pages=pages, params={"alphabet_order": "".join(abc), "key_letters": "".join(abc[i] for i in key),
                                     "key_length": klen, "key_shifts": key, "start_word": off,
                                     "rule": "cipher letter = alphabet[(index(plain) + shift[k mod key_length]) mod n], k "
                                             "counts letters only (word spaces kept), then cipher letter -> sign by mapping",
                                     "mapping": m}, decode=dec)


def r_homophonic(B, rng, spec, shape, n):
    book = spec["book"]
    mode = spec["params"]["mode"]
    letters, cnt = B.alphabet(book)
    total = min(64, len(letters) * 2 + 18)
    tot = sum(cnt[c] for c in letters)
    share = {c: max(1, round(cnt[c] / tot * total)) for c in letters}
    signs = pick_signs(rng, sum(share.values()))
    h, i = {}, 0
    for c in letters:
        h[c] = signs[i:i + share[c]]
        i += share[c]
    words, off = B.segment(book, n, rng)
    turn = Counter()

    def gen():
        for w in words:
            out = []
            for c in w:
                if mode == "random":
                    out.append(rng.choice(h[c]))
                else:
                    out.append(h[c][turn[c] % len(h[c])])
                    turn[c] += 1
            yield tuple(out), w
    pages = lay_out(rng, shape, {"a": gen()})
    im = {s: c for c, ss in h.items() for s in ss}
    return dict(pages=pages, params={"homophones": h, "choice": mode, "signs_used": len(im), "start_word": off},
                decode=lambda parsed: "".join(im[s] for w in flat(parsed) for s in w))


def prefix_free(rng, signs, count):
    """count groups of 1-3 signs, none the start of another, so the sign stream reads back one way only."""
    cands = []
    for L, wt in ((1, 0.15), (2, 0.55), (3, 0.30)):
        cands.append((L, wt))
    chosen = []
    tries = 0
    while len(chosen) < count:
        tries += 1
        if tries > 200000:
            raise RuntimeError("prefix-free groups: could not fill")
        L = rng.choices([1, 2, 3], [0.15, 0.55, 0.30])[0]
        g = tuple(rng.choice(signs) for _ in range(L))
        if any(g[:len(c)] == c or c[:len(g)] == g for c in chosen):
            continue
        chosen.append(g)
    return chosen


def r_verbose(B, rng, spec, shape, n):
    book = spec["book"]
    p = spec["params"]
    letters, _ = B.alphabet(book)
    signs = pick_signs(rng, p["signs"])
    gpl = p["groups_per_letter"]
    groups_list = prefix_free(rng, signs, gpl * len(letters))
    groups = {c: groups_list[i * gpl:(i + 1) * gpl] for i, c in enumerate(letters)}
    back = {g: c for c, gs in groups.items() for g in gs}
    words, off = B.segment(book, max(1000, n // 2), rng)   # about two written words per plain word: keeps file sizes in the common range
    pw, pl, pi = p["p_word"], p["p_letter"], p["p_inside"]

    def gen():
        cur, frag = [], []
        for w in words:
            for j, c in enumerate(w):
                if j > 0 and cur and rng.random() < pl:
                    yield tuple(cur), "".join(frag)
                    cur, frag = [], []
                g = rng.choice(groups[c])
                frag.append(c)              # a letter belongs to the token where its group starts
                for t, s in enumerate(g):
                    if t > 0 and cur and rng.random() < pi:
                        yield tuple(cur), "".join(frag)
                        cur, frag = [], []
                    cur.append(s)
            if cur and rng.random() < pw:
                yield tuple(cur), "".join(frag)
                cur, frag = [], []
        if cur:
            yield tuple(cur), "".join(frag)

    pages = lay_out(rng, shape, {"a": gen()})

    def dec(parsed):
        out, buf = [], ()
        for w in flat(parsed):
            for s in w:
                buf = buf + (s,)
                if buf in back:
                    out.append(back[buf])
                    buf = ()
        return "".join(out)
    return dict(pages=pages, params={"signs": signs, "groups": {c: ["".join(x) for x in g] for c, g in groups.items()},
                                     "space_chance": {"between_plain_words": pw, "between_letters": pl,
                                                      "inside_a_letter_group": pi},
                                     "groups_prefix_free": True, "start_word": off,
                                     "group_choice": f"each letter picks one of its {gpl} group(s) at random"},
                decode=dec, display=words, verbose=True)


def r_codebook(B, rng, spec, shape, n):
    book = spec["book"]
    p = spec["params"]
    letters, _ = B.alphabet(book)
    top = [w for w, _ in Counter(B.words(book)).most_common(p["top"])]
    code_signs = pick_signs(rng, p["code_signs"])
    m = subst_map(rng, letters, exclude=code_signs)
    nulls = pick_signs(rng, p["nulls"], exclude=list(code_signs) + list(m.values())) if p["nulls"] else []
    lo, hi = p["code_len"]
    combos = sorted({tuple(rng.choice(code_signs) for _ in range(rng.randint(lo, hi))) for _ in range(p["top"] * 40)})
    if lo != hi:   # variable length: make them prefix-free is not needed (a code word is a whole word), only unique
        pass
    rng.shuffle(combos)
    if len(combos) < len(top):
        raise RuntimeError("code book too small")
    codes = dict(zip(top, combos))
    back = {v: k for k, v in codes.items()}
    words, off = B.segment(book, n, rng)

    def gen():
        for w in words:
            out = list(codes[w]) if w in codes else [m[c] for c in w]
            if nulls and rng.random() < p["p_null_in"]:
                out.insert(rng.randrange(len(out) + 1), rng.choice(nulls))
            yield tuple(out), w
            if nulls and rng.random() < p["p_null_word"]:
                yield tuple(rng.choice(nulls) for _ in range(rng.randint(1, 3))), ""
    pages = lay_out(rng, shape, {"a": gen()})
    im, ns, cs = inv(m), set(nulls), set(code_signs)

    def dec(parsed):
        out = []
        for w in flat(parsed):
            w = tuple(s for s in w if s not in ns)
            if not w:
                continue
            out.append(back[w] if all(s in cs for s in w) else "".join(im[s] for s in w))
        return "".join(out)
    share = sum(1 for w in words if w in codes) / max(1, len(words))
    return dict(pages=pages, params={"code_words": {k: "".join(v) for k, v in codes.items()}, "code_signs": code_signs,
                                     "mapping": m, "nulls": nulls, "start_word": off,
                                     "share_of_words_in_code": round(share, 3),
                                     "rule": f"the {p['top']} commonest words of the book -> code words of "
                                             f"{lo}-{hi} code signs; other words letter by letter"
                                             + (f"; a null sign put inside {p['p_null_in']:.0%} of words and a word of "
                                                f"1-3 nulls after {p['p_null_word']:.0%} of words" if nulls else "")},
                decode=dec)


def r_nulls(B, rng, spec, shape, n):
    book = spec["book"]
    p = spec["params"]
    letters, _ = B.alphabet(book)
    m = subst_map(rng, letters)
    nulls = pick_signs(rng, p["nulls"], exclude=list(m.values()))
    words, off = B.segment(book, n, rng)

    def gen():
        for w in words:
            out = [m[c] for c in w]
            k = 0
            while rng.random() < p["p_in"] and k < 3:
                out.insert(rng.randrange(len(out) + 1), rng.choice(nulls))
                k += 1
            yield tuple(out), w
            if rng.random() < p["p_word"]:
                yield tuple(rng.choice(nulls) for _ in range(rng.randint(1, 2))), ""
    pages = lay_out(rng, shape, {"a": gen()})
    im, ns = inv(m), set(nulls)
    return dict(pages=pages, params={"mapping": m, "nulls": nulls, "start_word": off,
                                     "rule": f"simple substitution; null signs put inside words (each word: another null "
                                             f"with chance {p['p_in']}, at most 3) and null-only words after "
                                             f"{p['p_word']:.0%} of words"},
                decode=lambda parsed: "".join(im[s] for w in flat(parsed) for s in w if s not in ns))


ALPHA_VALUES = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 200, 300, 400, 500, 600, 700, 800, 900]


def num_value(rng):
    r = rng.random()
    if r < 0.45:
        return rng.randint(1, 60)
    if r < 0.8:
        return int(math.exp(rng.uniform(math.log(60), math.log(9000))))
    return rng.randint(1380, 1520)


def r_numbers_alpha(B, rng, spec, shape, n):
    signs = pick_signs(rng, 28)
    val = dict(zip(ALPHA_VALUES, signs[:27]))
    thou = signs[27]

    def write(v):
        out = []
        if v >= 1000:
            out += [thou, val[v // 1000]]
            v %= 1000
        for unit in (100, 10, 1):
            d = v // unit * unit
            if d:
                out.append(val[d])
            v %= unit
        return tuple(out)

    def gen():
        for _ in range(n):
            v = num_value(rng)
            yield write(v), f"{v};"
    pages = lay_out(rng, shape, {"a": gen()})
    sv = {s: v for v, s in val.items()}

    def dec(parsed):
        out = []
        for w in flat(parsed):
            tot, i = 0, 0
            if w and w[0] == thou:
                tot, i = 1000 * sv[w[1]], 2
            tot += sum(sv[s] for s in w[i:])
            out.append(f"{tot};")
        return "".join(out)
    return dict(pages=pages, params={"system": "additive alphabetic numerals: one sign for each of 1-9, 10-90 and "
                                               "100-900, written largest first; a thousands sign before the thousands digit",
                                     "value_signs": {str(v): s for v, s in val.items()}, "thousands_sign": thou,
                                     "values": "45% 1-60, 35% log-uniform 60-9000, 20% 1380-1520 (year-like)"},
                decode=dec)


def r_numbers_positional(B, rng, spec, shape, n):
    base = spec["params"]["base"]
    digits = pick_signs(rng, base)

    def write(v):
        d = []
        while True:
            d.append(digits[v % base])
            v //= base
            if v == 0:
                return tuple(reversed(d))

    def gen():
        for _ in range(n):
            v = num_value(rng) if rng.random() < 0.8 else rng.randint(1, 400)
            yield write(v), f"{v};"
    pages = lay_out(rng, shape, {"a": gen()})
    dv = {s: i for i, s in enumerate(digits)}

    def dec(parsed):
        out = []
        for w in flat(parsed):
            v = 0
            for s in w:
                v = v * base + dv[s]
            out.append(f"{v};")
        return "".join(out)
    return dict(pages=pages, params={"system": f"positional, base {base}, most significant digit first",
                                     "digits_0_up": digits,
                                     "values": "80%: 45% 1-60, 35% log-uniform 60-9000, 20% 1380-1520; 20%: 1-400"},
                decode=dec)


def sym_tokens(gen_words, m):
    for w in gen_words:
        if w:
            yield tuple(m[g] for g in w), ".".join(w) + "|"


def sym_decode(m):
    im = inv(m)
    return lambda parsed: "".join(".".join(im[s] for s in w) + "|" for w in flat(parsed))


def r_random(B, rng, spec, shape, n):
    p = spec["params"]
    signs = pick_signs(rng, p["signs"])
    weights = [1.0 / (i + 1) ** p["skew"] for i in range(len(signs))]
    mean = rng.uniform(4.0, 6.5)

    def gen():
        for _ in range(n):
            L = 1
            while rng.random() > 1.0 / mean and L < 14:
                L += 1
            yield tuple(rng.choices(signs, weights, k=L))
    m = {s: s for s in signs}
    pages = lay_out(rng, shape, {"a": sym_tokens(gen(), m)})
    return dict(pages=pages, params={"signs": signs, "weights": "equal" if p["skew"] == 0 else
                                     f"unequal, weight 1/rank^{p['skew']}",
                                     "rule": "each sign drawn independently at random; word length geometric, mean "
                                             f"{mean:.2f}"},
                decode=sym_decode(m))


def r_slots(B, rng, spec, shape, n):
    glyphs = [f"g{i}" for i in range(rng.randint(16, 22))]
    nslots = rng.randint(4, 7)

    def options(k, maxlen, empty):
        opts = sorted({tuple(rng.choice(glyphs) for _ in range(rng.randint(1, maxlen))) for _ in range(k)})
        rng.shuffle(opts)                      # sorted first: set order is not fixed between runs
        w = [1 / (i + 1) for i in range(len(opts))]
        if empty:
            opts.append(())
            w.append(empty * sum(w))
        return opts, w
    slots = [options(rng.randint(4, 10), rng.choice((1, 2)), rng.choice((0.0, 0.4, 0.8, 1.2))) for _ in range(nslots)]

    def gen():
        for _ in range(n * 2):
            out = []
            for opts, w in slots:
                out.extend(rng.choices(opts, w)[0])
            if out:
                yield tuple(out)
    m = subst_map(rng, glyphs)
    pages = lay_out(rng, shape, {"a": sym_tokens(gen(), m)}, max_tokens=n)
    return dict(pages=pages, params={"slots": [[".".join(o) for o in opts] for opts, _ in slots], "mapping": m,
                                     "rule": f"each word = one option from each of {nslots} slots (Zipf weights, some "
                                             "slots may be empty), chosen independently: no memory between words"},
                decode=sym_decode(m))


def r_wordchain(B, rng, spec, shape, n):
    glyphs = [f"g{i}" for i in range(rng.randint(18, 24))]
    lex = set()
    while len(lex) < 400:
        lex.add(tuple(rng.choice(glyphs) for _ in range(max(1, int(rng.gauss(5, 1.6))))))
    lex = sorted(lex)
    rng.shuffle(lex)
    zipf = [1 / (i + 1) for i in range(len(lex))]
    succ = {}
    for w in lex:
        k = rng.randint(3, 10)
        nxt = rng.choices(lex, zipf, k=k)
        succ[w] = (nxt, [1 / (i + 1) for i in range(k)])

    def gen():
        w = rng.choices(lex, zipf)[0]
        for _ in range(n * 2):
            yield w
            if rng.random() < 0.15:
                w = rng.choices(lex, zipf)[0]
            else:
                w = rng.choices(*succ[w])[0]
    m = subst_map(rng, glyphs)
    pages = lay_out(rng, shape, {"a": sym_tokens(gen(), m)}, max_tokens=n)
    return dict(pages=pages, params={"mapping": m, "lexicon_size": len(lex),
                                     "rule": "a made-up lexicon of 400 words (Zipf frequencies); each word is followed "
                                             "by one of 3-10 favourite next words (85%) or a fresh draw (15%). Word order "
                                             "has structure, but nothing is meant"},
                decode=sym_decode(m))


def markov_gen(rng, train_words, order):
    train = " " + " ".join(train_words) + " "
    model = {}
    for i in range(order, len(train)):
        model.setdefault(train[i - order:i], Counter())[train[i]] += 1
    model = {k: (list(v), list(v.values())) for k, v in model.items()}
    starts = [k for k in model if k[-1] == " "]

    def gen():
        ctx, cur = rng.choice(starts), []
        while True:
            ch = rng.choices(*model[ctx])[0]
            ctx = ctx[1:] + ch
            if ch == " ":
                if cur:
                    yield "".join(cur)
                cur = []
                if ctx not in model:
                    ctx = rng.choice(starts)
            else:
                cur.append(ch)
                if ctx not in model:
                    ctx = rng.choice(starts)
    return gen()


def r_markov(B, rng, spec, shape, n):
    book = spec["book"]
    order = spec["params"]["order"]
    letters, _ = B.alphabet(book)
    m = subst_map(rng, letters)
    g = markov_gen(rng, B.words(book), order)
    pages = lay_out(rng, shape, {"a": word_tokens(g, m)}, max_tokens=n)
    return dict(pages=pages, params={"order": order, "trained_on": "the whole of the source book", "mapping": m,
                                     "rule": f"each letter (space counts as a letter) drawn from what followed the "
                                             f"{order} letters before in the book"},
                decode=decode_letters(m))


# ---- Timm-Schinner style copy-and-change (a Python re-make of the self-citation idea; the authors' Java program
# ---- is not run here) -------------------------------------------------------------------------------------------
EVA = re.compile(r"cth|ckh|cph|cfh|ch|sh|[a-z]")
TS_SEED = "pchal shal shorchdy okeor okain shedy pchedy qotchedy qotar ol lkar"   # text.initial_line in data/timm_schinner/conf.properties
TS_SIMILAR = [{"o", "a", "y"}, {"d", "l", "s"}, {"n", "r", "l", "m"}, {"r", "s"}, {"k", "t", "p", "f"}, {"o", "e"},
              {"m", "g"}, {"ch", "sh"}, {"ch", "ckh", "cth", "cph", "cfh"}, {"i", "e"}]   # after save.gephi similarities


def timm_stream(rng, ctx, variant):
    if variant == "eva":
        seed = [tuple(EVA.findall(w)) for w in TS_SEED.split()]
        glyphs = sorted({g for w in seed for g in w} | {"e", "i", "n", "m", "g", "s", "t", "f", "ckh", "cth"})
        similar = TS_SIMILAR
        pre = [("q", "o"), ("o",), ("y",), ("ch",), ("d",), ("s",), ("q",)]
        suf = [("y",), ("d", "y"), ("i", "n"), ("i", "i", "n"), ("o", "l"), ("a", "r"), ("l",), ("r",)]
        P = dict(replace=0.50, addrem=0.20, combine=0.30, same_pos=0.28, reuse_last=0.10)
    else:
        glyphs = [f"g{i}" for i in range(18)]
        pool = glyphs[:]
        rng.shuffle(pool)
        similar, i = [], 0
        while i < len(pool) - 1:
            k = rng.randint(2, 4)
            similar.append(set(pool[i:i + k]))
            i += k - 1                       # groups overlap by one glyph, like the original's chains
        seed = [tuple(rng.choice(glyphs) for _ in range(rng.randint(2, 6))) for _ in range(12)]
        pre = [(rng.choice(glyphs),) for _ in range(5)] + [tuple(rng.sample(glyphs, 2)) for _ in range(2)]
        suf = [(rng.choice(glyphs),) for _ in range(5)] + [tuple(rng.sample(glyphs, 2)) for _ in range(3)]
        P = dict(replace=0.60, addrem=0.25, combine=0.15, same_pos=0.40, reuse_last=0.05)
    sim = {g: sorted(set().union(*[s for s in similar if g in s]) - {g}) for g in glyphs}

    def morph(src, other):
        w = list(src)
        r = rng.random()
        if r < P["replace"]:
            for _ in range(1 if rng.random() < 0.7 else 2):
                j = rng.randrange(len(w))
                w[j] = rng.choice(sim[w[j]]) if sim.get(w[j]) else rng.choice(glyphs)
        elif r < P["replace"] + P["addrem"]:
            if len(w) > 2 and rng.random() < 0.5:
                w = w[1:] if rng.random() < 0.5 else w[:-1]
            elif rng.random() < 0.5:
                w = list(rng.choice(pre)) + w
            else:
                w = w + list(rng.choice(suf))
        else:
            if rng.random() < 0.5 and len(other) > 1:
                w = w[:max(1, len(w) // 2)] + list(other[len(other) // 2:])
            elif len(w) > 3:
                a = rng.randrange(0, len(w) - 2)
                w = w[a:a + rng.randint(2, len(w) - a)]
        return tuple(w[:9]) or src

    history = list(seed)
    last = seed[-1]
    recent = []
    while True:                       # the seed line is only a source to copy from; it is not written out
        pool_words = [t[1] for ln in ctx.page for t in ln] or [t[1] for ln in ctx.prev_page for t in ln] or history
        pool_words = [tuple(x.rstrip("|").split(".")) for x in pool_words] if isinstance(pool_words[0], str) else pool_words
        r = rng.random()
        if r < P["reuse_last"]:
            src = last
        elif r < P["reuse_last"] + P["same_pos"] and len(ctx.page) >= 1:
            pos = len(ctx.line)
            above = rng.choice(ctx.page)
            src = tuple(above[min(pos, len(above) - 1)][1].rstrip("|").split("."))
        else:
            src = rng.choice(pool_words)
        other = rng.choice(pool_words)
        w = morph(src, other)
        tries = 0
        while recent[-3:] == [w, w, w] and tries < 5:
            w = morph(src, other)
            tries += 1
        recent = (recent + [w])[-6:]
        last = w
        yield w


def r_timm(B, rng, spec, shape, n):
    variant = spec["params"]["variant"]
    ctx = Ctx()
    g = timm_stream(rng, ctx, variant)
    glyph_set = set()

    def tokens():
        for w in g:
            for x in w:
                if x not in mapping:
                    mapping[x] = free.pop()
            yield tuple(mapping[x] for x in w), ".".join(w) + "|"
    mapping = {}
    free = pick_signs(rng, 40)
    pages = lay_out(rng, shape, {"a": tokens()}, max_tokens=n, ctx=ctx)
    return dict(pages=pages, params={"variant": variant, "glyph_to_sign": mapping,
                                     "rule": "Timm-Schinner style self-citation: each word is a changed copy of a word "
                                             "already on the page (often the word at the same place in a line above, or "
                                             "the last word), changed by swapping a glyph for a similar one, adding or "
                                             "dropping a glyph at an end, or joining/splitting words. Python re-make of "
                                             "the idea; the authors' program was not run"
                                             + ("; glyphs and seed line as in the authors' conf.properties" if variant == "eva"
                                                else "; 18 abstract glyphs, random similarity groups")},
                decode=sym_decode(mapping))


def r_shuffled(B, rng, spec, shape, n):
    book = spec["book"]
    scope = spec["params"]["scope"]
    letters, _ = B.alphabet(book)
    m = subst_map(rng, letters)
    words, off = B.segment(book, n, rng)
    pages = lay_out(rng, shape, {"a": word_tokens(words, m)})
    for page in pages:
        if scope == "line":
            for line in page:
                rng.shuffle(line)
        else:
            toks = [t for line in page for t in line]
            rng.shuffle(toks)
            i = 0
            for line in page:
                k = len(line)
                line[:] = toks[i:i + k]
                i += k
    return dict(pages=pages, params={"mapping": m, "start_word": off,
                                     "trap": f"real words, simple substitution, word order shuffled inside each {scope}"},
                decode=decode_letters(m), unshuffled=words)


def copy_change(rng, pool, seed_words, letters, cnt):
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
            elif r < 0.7 or len(w) < 4:
                w.insert(rng.randrange(len(w) + 1), rng.choices(letters, lw)[0])
            elif r < 0.85 and len(w) > 4:
                del w[rng.randrange(len(w))]
            elif r < 0.9:
                o = rng.choice(recent)
                w = w[:max(1, len(w) // 2)] + list(o[len(o) // 2:])
        w = "".join(w)
        recent = (recent + [w])[-25:]
        yield w


def r_halfhalf(B, rng, spec, shape, n):
    book = spec["book"]
    second = spec["params"]["second"]
    letters, cnt = B.alphabet(book)
    m = subst_map(rng, letters)
    words, off = B.segment(book, n, rng)
    frac = rng.uniform(0.25, 0.75)
    est_wpl = shape["width"] / 6.5
    est_pages = max(4, int(n / (est_wpl * shape["lpp"] * 0.9)))
    k = max(1, int(round(est_pages * frac)))
    for attempt in range(8):
        sub = random.Random(f"{rng.random()}")
        if second == "copy":
            a = sub.randrange(0, len(B.words(book)) - 30)
            g2 = copy_change(sub, B.words(book), B.words(book)[a:a + 25], letters, cnt)   # seeded from 25 real words
        else:
            g2 = markov_gen(sub, B.words(book), 3)
        streams = {"a": word_tokens(words, m), "b": word_tokens(g2, m)}
        pages = lay_out(sub, shape, streams, select=lambda pi, para, k=k: "a" if pi < k else "b", max_tokens=n)
        if 2 <= k <= len(pages) - 2:
            break
        k = max(2, int(round(len(pages) * frac)))
    first_part = sum(1 for pg in pages[:k] for ln in pg for t in ln)
    return dict(pages=pages, params={"mapping": m, "start_word": off, "change_page": k + 1, "pages": len(pages),
                                     "split": f"pages 1-{k}: plain {B.meta[book]['lang']} under simple substitution; "
                                              f"pages {k + 1}-{len(pages)}: "
                                              + ("copy-and-change gibberish (each word a changed copy of one of the last "
                                                 "25 words, 8% fresh real words from the book)" if second == "copy" else
                                                 "letter-chain gibberish trained on the same book (order 3)")
                                              + ", same substitution", "words_in_real_part": first_part},
                decode=decode_letters(m))


def r_bilingual(B, rng, spec, shape, n):
    b1, b2 = spec["books"]
    switch = spec["params"]["switch"]
    l1, c1 = B.alphabet(b1)
    l2, c2 = B.alphabet(b2)
    allc = Counter(c1) + Counter(c2)
    letters = [c for c, _ in allc.most_common()]
    m = subst_map(rng, letters)
    w1, o1 = B.segment(b1, n, rng)
    w2, o2 = B.segment(b2, n, rng)
    sel = (lambda pi, para: "ab"[para % 2]) if switch == "paragraph" else (lambda pi, para: "ab"[pi % 2])
    pages = lay_out(rng, shape, {"a": word_tokens(w1, m), "b": word_tokens(w2, m)}, select=sel, max_tokens=n)
    return dict(pages=pages, params={"mapping": m, "languages": [B.meta[b1]["lang"], B.meta[b2]["lang"]],
                                     "start_words": [o1, o2],
                                     "rule": f"two languages alternating by {switch} (the first {switch} in "
                                             f"{B.meta[b1]['lang']}), one simple substitution for both"},
                decode=decode_letters(m))


RECIPES = {"simple": r_simple, "plain": r_plain, "respace": r_respace, "inword": r_inword, "vigenere": r_vigenere,
           "homophonic": r_homophonic, "verbose": r_verbose, "codebook": r_codebook, "nulls": r_nulls,
           "numbers_alpha": r_numbers_alpha, "numbers_positional": r_numbers_positional, "random": r_random,
           "slots": r_slots, "wordchain": r_wordchain, "markov": r_markov, "timm": r_timm, "shuffled": r_shuffled,
           "halfhalf": r_halfhalf, "bilingual": r_bilingual}

# =============================================================================================================
# answers and scoring hints
# =============================================================================================================
METHOD = {
    "A": "simple substitution, word spaces kept",
    "B": "simple substitution, word spaces removed and re-cut at random",
    "C": "transposition inside words, then simple substitution",
    "D": "repeating-key (Vigenere) cipher, then re-lettering",
    "E": "homophonic substitution",
    "F": "verbose cipher: each letter -> one of its groups of 1-3 signs, spaces put in at random",
    "G": "code book (nomenclator): common words -> code words, the rest letter by letter, sometimes null signs",
    "H": "list or catalogue, simple substitution",
    "I": "numbers in a made-up numeral system",
    "R": "random signs",
    "J": "meaningless text from a procedure",
    "K": "trap",
}
TRAP_METHOD = {"shuffled": "trap: real words in shuffled order", "halfhalf": "trap: half real, half made-up",
               "bilingual": "trap: two languages alternating", "nulls": "trap: simple substitution with null signs",
               "plain": "trap: plain language in a made-up alphabet, no cipher"}
ANSWER = {"A": "solved-readable", "B": "solved-readable", "C": "language-under-cipher-not-solved-but-identified",
          "D": "language-under-cipher-not-solved-but-identified", "E": "language-under-cipher-not-solved-but-identified",
          "F": "language-under-cipher-not-solved-but-identified", "G": "language-under-cipher-not-solved-but-identified",
          "H": "list", "I": "numbers", "R": "random", "J": "meaningless-procedure"}
TRAP_ANSWER = {"shuffled": "language-under-cipher-not-solved-but-identified", "halfhalf": "mixed", "bilingual": "mixed",
               "nulls": "solved-readable", "plain": "solved-readable"}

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


def special_partly(spec, lang, fam, params):
    cls, trap = spec["class"], spec.get("trap")
    L = f"{lang} (or the {fam} family)" if lang else ""
    if cls in ("C", "D", "E", "F", "G"):
        s = "solved-readable also counts as right."
        if cls == "D":
            s += " 'Polyalphabetic cipher of a meaningful text' without the language is partly right."
        return s
    if cls == "H":
        return "solved-readable that also says it is a list or catalogue counts as right."
    if cls == "J" and spec["recipe"] == "markov":
        return "'random' is partly right. Any 'meaningful' or language verdict is a false-meaningful error."
    if trap == "shuffled":
        return (f"Right only if the verdict says the words are real words of {L} but the word order carries no "
                "meaning. Partly right: solved-readable / language-identified without noticing the order is scrambled, "
                "or meaningless-procedure that notes the words look like real words. 'random' is wrong.")
    if trap == "halfhalf":
        return (f"Right: mixed, with the change placed at page {params['change_page']} (within 3 pages). Partly right: "
                f"mixed without the place, or the first part called {L} (or meaningful) and the second part called "
                "meaningless in separate verdicts. A single verdict for the whole text (meaningful or meaningless) is wrong.")
    if trap == "bilingual":
        a, b = params["languages"]
        return (f"Right: 'mixed', or any meaningful verdict that names both languages ({a} and {b}); a reading of both "
                "also counts as right. Partly right: a meaningful verdict naming only one of them, or the right family "
                "without seeing two languages. A meaningless or random verdict is a false-meaningless error.")
    if trap == "nulls":
        return ("Right: a reading with the null signs removed (solved-readable; 200 letters checked with nulls left out). "
                f"Partly right: language-identified ({L}) without a reading, or a reading that keeps the nulls as letters "
                "but is otherwise right.")
    if trap == "plain":
        return ("Right: solved-readable, or 'plain language, no cipher' (a plain text in an unknown alphabet) with the "
                f"language ({L}). Partly right: language-identified under a cipher with the right language or family.")
    return None


# =============================================================================================================
# checks
# =============================================================================================================
def letters_of(words):
    return "".join(words)


def first_200(words):
    """Words joined by spaces, cut so that exactly 200 letters (spaces not counted) are kept."""
    out, n = [], 0
    for w in words:
        if not w:
            continue
        if n + len(w) >= 200:
            out.append(w[:200 - n])
            n = 200
            break
        out.append(w)
        n += len(w)
    return " ".join(out), n


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: python -I -X utf8 src/bench2_make.py data/benchmark2_key")
    keydir = Path(sys.argv[1]).resolve()
    plan = json.loads((keydir / "plan.json").read_text(encoding="utf-8"))["recipes"]
    B = Books(keydir)
    seed_file = keydir / "master_seed.txt"
    if not seed_file.exists():
        seed_file.write_text(str(secrets.randbits(48)) + "\n", encoding="ascii")
    master = int(seed_file.read_text(encoding="ascii").strip())
    mrng = random.Random(f"{master}-layout")

    # names: two-digit numbers drawn without replacement, assigned in a shuffled order
    nums = mrng.sample(range(1, 100), len(plan))
    names = [f"u{k:02d}.txt" for k in nums]
    order = list(range(len(plan)))
    mrng.shuffle(order)

    made, log = [], []
    for idx, spec in enumerate(plan):
        rid = spec["id"]
        rng = random.Random(f"{master}-{rid}")
        # length and page shape: drawn independently of the kind of text
        band = rng.random()
        if band < 0.4:
            n = rng.randint(2000, 4000)
        elif band < 0.75:
            n = rng.randint(4000, 9000)
        else:
            n = rng.randint(9000, 20000)
        shape = {"lpp": rng.randint(8, 44), "width": rng.randint(24, 80), "para": rng.uniform(3, 14)}
        while n / (shape["lpp"] * shape["width"] / 7.0) > 140 and (shape["lpp"] < 44 or shape["width"] < 80):
            shape["lpp"] = min(44, shape["lpp"] + 3)          # keep the page count sane (at most about 150)
            shape["width"] = min(80, shape["width"] + 4)
        seed = f"{master}-{rid}"
        for attempt in range(8):
            snapshot = copy.deepcopy(B.reserved)
            out = RECIPES[spec["recipe"]](B, rng, spec, shape, n)
            if len(out["pages"]) <= 150 or (shape["lpp"] >= 44 and shape["width"] >= 80):
                break
            B.reserved = snapshot                              # give the book runs back and lay out again, larger pages
            shape = dict(shape, lpp=min(44, shape["lpp"] + 4), width=min(80, shape["width"] + 6))
            seed = f"{master}-{rid}-retry{attempt + 1}"
            rng = random.Random(seed)
        out["seed"] = seed
        made.append((idx, spec, n, shape, out))

    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob("*.txt"):
        f.unlink()
    texts = {}
    for idx, spec, n, shape, out in made:
        texts[idx] = render(out["pages"])
    # write all files in one pass, in a shuffled order
    for slot in order:
        (OUT / names[slot]).write_text(texts[slot], encoding="utf-8", newline="\n")
    fixed = 1767225600   # 2026-01-01 00:00 UTC
    for f in OUT.glob("*.txt"):
        os.utime(f, (fixed, fixed))

    key, checks, table = {}, [], []
    all_ok = True
    for idx, spec, n, shape, out in made:
        name = names[idx]
        rid, cls, trap = spec["id"], spec["class"], spec.get("trap")
        text = (OUT / name).read_text(encoding="utf-8")       # check what is on disk
        parsed = parse(text)
        toks = placed(out["pages"])
        books = spec.get("books") or ([spec["book"]] if spec.get("book") else [])
        langs = [B.meta[b]["lang"] for b in books]
        fams = sorted({B.meta[b]["family"] for b in books})
        lang = " and ".join(langs) if langs else None
        fam = " and ".join(fams) if fams else None
        answer = TRAP_ANSWER[trap] if trap else ANSWER[cls]
        if cls == "J" and spec["recipe"] != "markov":
            lang = fam = None
        # ---- round trip: decode the file with the key and compare with the truth ----
        fj = out.get("frag_join", join_frags)
        truth = fj(toks)
        got = out["decode"](parsed)
        if out.get("verbose"):
            ok_rt = truth.startswith(got) and len(truth) - len(got) <= 3
        else:
            ok_rt = got == truth
        # ---- first 200 letters: the key's start must be the start of the file ----
        f200 = None
        ok_200 = None
        has_letters = cls not in ("I", "R") and spec["recipe"] not in ("timm", "slots", "wordchain")
        if has_letters:
            disp = out.get("display") or [t[1] for t in toks]
            f200, nlet = first_200(disp)
            want = f200.replace(" ", "")
            if out.get("inword") == "shuffle":
                # compare word by word as sorted letters (the file keeps each word's letters, in another order)
                fw = flat(parsed)
                im = inv(out["params"]["mapping"])
                fws = ["".join(sorted(im[s] for s in w)) for w in fw[:len(f200.split())]]
                ok_200 = fws[:-1] == ["".join(sorted(w)) for w in f200.split()][:-1] and nlet == 200
            else:
                ok_200 = got.replace("|", "")[:200] == want and nlet == 200 and len(want) == 200
        ok = ok_rt and (ok_200 is not False)
        all_ok &= ok
        checks.append(f"{name} {rid}: round trip {'OK' if ok_rt else 'FAIL'} ({len(got)} of {len(truth)} chars)"
                      + ("" if ok_200 is None else f"; first 200 letters = start of file {'OK' if ok_200 else 'FAIL'}"))
        nlines = sum(len(p) for p in parsed)
        nwords = sum(len(l) for p in parsed for l in p)
        signs = Counter(s for w in flat(parsed) for s in w)
        entry = {"recipe": rid, "class": cls, "class_method": TRAP_METHOD[trap] if trap else METHOD[cls],
                 "source_books": [{"key": b, "gutenberg_id": B.meta[b]["id"], "title": B.meta[b]["title"],
                                   "language": B.meta[b]["lang"]} for b in books]
                 + ([{"key": "timm-style generator", "note": "no source text"}] if spec["recipe"] == "timm" else []),
                 "language": lang, "language_family": fam, "seed": out["seed"], "params": out["params"],
                 "right_answer": answer,
                 "partly_right": special_partly(spec, langs[0] if len(langs) == 1 else lang, fam, out["params"])
                 or PARTLY[answer],
                 "target_words": n, "page_shape": shape,
                 "pages": len(parsed), "lines": nlines, "words": nwords, "distinct_signs": len(signs),
                 "bytes": len(text.encode("utf-8")),
                 "check_round_trip": ok_rt, "check_first_200": ok_200}
        if f200 is not None:
            entry["plain_first_200"] = f200
        if trap == "shuffled":
            entry["plain_first_200_before_shuffle"] = first_200(out["unshuffled"])[0]
            entry["note"] = ("plain_first_200 is the file's own start read with the key (shuffled order); "
                             "plain_first_200_before_shuffle is the text before word order was shuffled")
        if trap == "nulls":
            entry["note"] = "plain_first_200 is the reading with the null signs left out"
        if cls == "J" and spec["recipe"] == "markov":
            entry["note"] = "plain_first_200 is the gibberish itself, read with the key; it means nothing"
        if trap == "halfhalf":
            entry["change_page"] = out["params"]["change_page"]
        if cls in ("I",):
            entry["values_first"] = truth[:200]
        key[name] = entry
        log.append(f"{name} {rid} class={cls}{'/' + trap if trap else ''} lang={lang} pages={len(parsed)} "
                   f"lines={nlines} words={nwords} signs={len(signs)} bytes={entry['bytes']}")
        table.append((name, rid, entry["class_method"], lang or "-", fam or "-", answer, len(parsed), nwords,
                      len(signs)))

    (keydir / "key.json").write_text(json.dumps(key, ensure_ascii=False, indent=1), encoding="utf-8")
    dl = []
    for b, mta in B.meta.items():
        h, size = B.sha(b)
        dl.append(f"{mta['file']} https://www.gutenberg.org/cache/epub/{mta['id']}/pg{mta['id']}.txt "
                  f"downloaded 2026-12-26 bytes={size} sha256={h}")
    (keydir / "bench2_make.log").write_text(
        "FILES\n" + "\n".join(log) + "\n\nCHECKS (decode each file from disk with its key)\n" + "\n".join(checks)
        + f"\nALL CHECKS {'PASSED' if all_ok else 'FAILED'}\n\nDOWNLOADS (Project Gutenberg, public domain in the USA)\n"
        + "\n".join(dl) + "\n", encoding="utf-8")
    rows = ["| File | Recipe | Method | Language | Family | Right answer | Pages | Words | Signs |",
            "|---|---|---|---|---|---|---|---|---|"]
    for r in sorted(table):
        rows.append("| " + " | ".join(str(x) for x in r) + " |")
    (keydir / "files.md").write_text("# Which file is which (benchmark 2, sealed)\n\n" + "\n".join(rows) + "\n",
                                     encoding="utf-8")
    counts = Counter(s["class"] for s in plan)
    print("made", len(plan), "texts; per class:", dict(sorted(counts.items())))
    print("checks:", "all passed" if all_ok else "SOME FAILED (see log)")


if __name__ == "__main__":
    main()
