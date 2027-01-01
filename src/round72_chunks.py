"""Round 72: cut the sign stream again by many possible markers, and test the new units. Made-up books and one real solved cipher only;
reads NO manuscript text (no book.py, no graphs, no transliteration). Settings and marks: work/par/r72/RULE.txt.

    python -X utf8 -I src/round72_chunks.py dev [N]            # development books: figures beside the truth (never used for the marks)
    python -X utf8 -I src/round72_chunks.py run SET            # score the books of a set (mark, judge, borg, r81) -> work/par/r72/SET/*.json (restart safe)
    python -X utf8 -I src/round72_chunks.py show               # the counts against RULE.txt -> work/par/r72/RESULT.txt

A book is a dict: {"pages": [[line, ...], ...] where a line is a list of typed words and a word is a string (one character a sign) or a list
of signs; optional "gaps" (same shape, one width for each space before a word, the first word of a line has none), "style" (one letter a
page), "class" (signs of the declared class, e.g. the tall signs)}. score_book(book) gives every figure of the round for it.
The counting is in round72_chunks.rs; the ripple measure is round74_layers.rs, built unchanged; the key search is round63_keysearch3, imported
unchanged. No decoded text is printed or kept: scores only.
"""
import ctypes
import gzip
import hashlib
import json
import math
import random
import re
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

SHUT = re.compile(r"(^|/)(transliteration|round36_answers|weights|ask|graphs|fable_[^/]*|[^/]*_key|[^/]*_sealed)(/|$)|(^|/)book\.py$")


def shut(path):
    return bool(SHUT.search(str(path).replace("\\", "/")))


def _guard(event, args):
    if event in ("open", "os.listdir", "os.scandir") and args and isinstance(args[0], (str, bytes, Path)):
        a = args[0].decode(errors="replace") if isinstance(args[0], bytes) else str(args[0])
        if shut(a) and "cipher-bank" not in a.replace("\\", "/"):
            raise PermissionError("round 72 may not open this: " + a)
    if event == "import" and args and args[0] == "book":
        raise PermissionError("round 72 may not import book")


sys.addaudithook(_guard)
SRC = Path(__file__).resolve().parent
sys.path.insert(0, str(SRC))
sys.dont_write_bytecode = True
import numpy as np  # noqa: E402

ROOT = SRC.parent
OUT = ROOT / "work/par/r72"
RUST = SRC / "round72_chunks.rs"
RIPPLE_RS = SRC / "round74_layers.rs"
TEXTS = ROOT.parent / "cipher-bank/books/texts"
REAL = ROOT.parent / "cipher-bank/books/real_ciphers_private"

# ---------------------------------------------------------------- fixed settings (frozen with the plan)
FUSE = []                       # GAP for the main session: sign pairs to be fused into one unit, e.g. [("c", "h")]; none for made-up books
MARKERS_MANUSCRIPT = None       # GAP for the main session: the list of candidate marker signs for the manuscript; None = the commonest signs
TOP_MARKERS, TOP_PAIRS = 8, 5   # commonest signs tried as single markers; pairs of the commonest 5
SURPRISE = (0.2, 0.35, 0.5)     # share of places cut where the next sign is least foreseeable
LEARNED = (-2.0, 0.0, 2.0)      # cost in bits for each unit of the learned cut (higher = longer units)
UNFORCED = (0.9, 0.99)          # a space is kept when the signs beside it foretell it less than this
GAPKEEP = (0.25, 0.5, 0.75)     # share of the widest gaps kept
LAGS = (1, 2, 3, 4)
MOST, LEAST = 400, 8            # units scored by the ripple: the commonest 400 seen 8 times or more
SHUFFLES = 3
TWINS = 3                       # walk twins for the chance of each chunking (the first of the run key's walks)
WALKS = 20                      # walks for the run key marks
DRIFT_TWIN = (2, 10.0)          # a twin's table: pages within 2 of the page, same style, weight 10 against the whole book
DRIFT_GRID = [(w, b) for w in (2, 4, 8) for b in (3.0, 10.0, 30.0)] + [(0, math.inf)]
LANG_TOP = 6                    # language fit on the best 6 chunkings by ripple
LANG_V, LANG_FAKES, LANG_SWEEPS = 150, 5, 40
KEY_TOP = 3                     # the frozen key search on the best 3
RUNKEY = {"cap": 4, "minc": 5.0, "restarts": 4, "iters": 3, "moves": 300000, "eps": 0.02, "qlen": (0.6, 0.3, 0.1)}
LANGS = ("latin", "short", "italian", "german")
TABLE_TEXTS = {"latin": ["latin_0050bc_war", "latin_1521_medicine", "latin_0630_plants_medicine_isidore"],
               "italian": ["italian_1350_recipes_cucina14", "italian_1585_plants_sassetti", ("italian_1568_plants_mattioli", 500000)],
               "german": ["german_1611_plants_mattioli", "german_1350_recipes_guterspeise"]}
TABLE_TEXTS["short"] = TABLE_TEXTS["latin"]
BOOK_TEXTS = {"latin": [("latin_1310_trial", 0), ("latin_0077_plants_pliny", 0), ("latin_0400_confessions", 0)],
              "short": [("latin_1484_travel", 0), ("latin_1484_travel_vol2", 0), ("latin_1484_travel_vol3", 0)],
              "italian": [("italian_1350s_chronicle", 0), ("italian_1568_plants_mattioli", 0), ("italian_1568_plants_mattioli", 300000)],
              "german": [("german_1464_building", 0), ("german_1550_plants_roesslin", 0), ("german_1350_plants_megenberg-bavarian", 0)]}
SET_START = {"dev": 1000, "mark": 25000, "judge": 50000}
SEEDS = {"dev": 720000, "mark": 721000, "judge": 722000, "borg": 723000, "r81": 817001}


# ---------------------------------------------------------------- limits
def low():
    ctypes.windll.kernel32.SetPriorityClass(ctypes.c_void_p(-1), 0x40)


def guard():
    import psutil
    rss = psutil.Process().memory_info().rss / 2 ** 20
    free = psutil.virtual_memory().available / 2 ** 30
    if rss > 700 or free < 2.0:
        raise SystemExit(f"STOP: memory guard (process {rss:.0f} MB, free {free:.1f} GB)")
    return rss


# ---------------------------------------------------------------- the compiled parts
_LIB, _RIP = None, None


def _build(src, stem):
    dll = OUT / "build" / f"{stem}_{hashlib.sha256(src.read_bytes()).hexdigest()[:16]}.dll"
    if not dll.exists():
        dll.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["rustc", "+stable-x86_64-pc-windows-gnu", "--edition", "2021", "-O", "-C", "target-cpu=x86-64-v3", "-C", "panic=abort",
                        "-C", "strip=symbols", "--crate-type", "cdylib", "-o", str(dll), str(src)], check=True, capture_output=True)
    return ctypes.CDLL(str(dll))


def lib():
    global _LIB
    if _LIB is None:
        _LIB = _build(RUST, "chunks")
        _LIB.units.restype = ctypes.c_size_t
        _LIB.drift_bits.restype = ctypes.c_double
        _LIB.runkey_fit.restype = ctypes.c_size_t
        _LIB.runkey_bits.restype = ctypes.c_double
    return _LIB


def riplib():
    global _RIP
    if _RIP is None:
        _RIP = _build(RIPPLE_RS, "ripple")
        _RIP.ripple.restype = None
    return _RIP


def P(a, t):
    return np.ascontiguousarray(a, dtype=t)


def v(a):
    return a.ctypes.data_as(ctypes.c_void_p)


N = ctypes.c_size_t


def number(text):
    return int.from_bytes(hashlib.sha256(text.encode()).digest()[:8], "little")


# ---------------------------------------------------------------- a book as a stream of signs
def signs_of(w):
    g = list(w) if isinstance(w, str) else list(w)
    if FUSE:
        out, i = [], 0
        while i < len(g):
            if i + 1 < len(g) and (g[i], g[i + 1]) in FUSE:
                out.append(g[i] + g[i + 1]); i += 2
            else:
                out.append(g[i]); i += 1
        g = out
    return g


class Stream:
    """The signs of a book in page order. sign: number (commonest 0); page, line, style; spb: a typed space stands before it; ls: first
    sign of a line; gap: width of that space (nan where none)."""

    def __init__(self, book):
        raw, page, line, spb, ls, gap, style = [], [], [], [], [], [], []
        L = 0
        gaps = book.get("gaps")
        for p, lines in enumerate(book["pages"]):
            st = (book.get("style") or "A" * len(book["pages"]))[p]
            for li, ws in enumerate(lines):
                first = True
                for wi, w in enumerate(ws):
                    for ci, ch in enumerate(signs_of(w)):
                        raw.append(ch); page.append(p); line.append(L); style.append(ord(st))
                        spb.append(ci == 0 and wi > 0 and not first); ls.append(first)
                        gap.append(gaps[p][li][wi - 1] if gaps and ci == 0 and wi > 0 and not first else np.nan)
                        first = False
                L += 1
        count = Counter(raw)
        self.names = [c for c, _n in count.most_common()]
        at = {c: i for i, c in enumerate(self.names)}
        self.sign = P([at[c] for c in raw], np.int32)
        self.page, self.line, self.style = P(page, np.int32), P(line, np.int32), P(style, np.int32)
        self.spb, self.ls, self.gap = np.array(spb), np.array(ls), np.array(gap, float)
        self.k, self.n, self.npages = len(self.names), len(raw), len(book["pages"])
        self.ps = np.r_[True, self.page[1:] != self.page[:-1]]
        self.odd = (self.page % 2 == 1)
        cls = set(book.get("class") or ())
        self.cls = np.array([self.names[s] in cls for s in self.sign]) if cls else None
        self.prev = np.r_[-1, self.sign[:-1]]
        self.prev[self.ps] = -1


# ---------------------------------------------------------------- chunkers: one table
def chunk_table(st, book):
    """[(name, how, keeps line ends)] for this book. Marker signs are the commonest on the odd pages (or the main session's list)."""
    odd_count = Counter(st.sign[st.odd].tolist())
    if MARKERS_MANUSCRIPT is not None and book.get("manuscript"):
        top = [st.names.index(c) for c in MARKERS_MANUSCRIPT if c in st.names]
    else:
        top = [s for s, _n in odd_count.most_common(TOP_MARKERS)]
    T = [("spaces", ("spaces",), True), ("signs, spaces kept", ("signs_spaces",), True)]
    T += [(f"fixed {n} at {o}", ("fixed", n, o), False) for n in (1, 2, 3) for o in range(n)]
    rank = {s: i + 1 for i, s in enumerate(top)}                      # named by rank (1 = commonest), so a twin has the same list
    for s in top:
        nm = f"sign {rank[s]}"
        T += [(f"end {nm} kept", ("end", (s,), False), False), (f"end {nm} dropped", ("end", (s,), True), False), (f"start {nm}", ("start", s), False)]
    t5 = top[:TOP_PAIRS]
    T += [(f"end signs {rank[a]}+{rank[b]}", ("end", (a, b), False), False) for i, a in enumerate(t5) for b in t5[i + 1:]]
    if st.cls is not None:
        T += [("class starts", ("class", "before"), False), ("class ends", ("class", "after"), False)]
    T += [(f"surprise {q}", ("surprise", q), False) for q in SURPRISE]
    T += [(f"learned {c:+.0f}", ("learned", c), False) for c in LEARNED]
    T += [(f"unforced spaces {t}", ("unforced", t), True) for t in UNFORCED]
    if np.isfinite(st.gap).any():
        T += [(f"gaps widest {q}", ("gaps", q), True) for q in GAPKEEP]
    return T


def cut_flags(st, how, lines):
    """u8 per sign: bit 0 = a unit starts here, bit 1 = dropped."""
    s, kind = st.sign, how[0]
    start = st.ps.copy()
    drop = np.zeros(st.n, bool)
    if lines:
        start |= st.ls
    if kind == "spaces":
        start |= st.spb
    elif kind == "signs_spaces":
        start[:] = True
    elif kind == "fixed":
        n, o = how[1], how[2]
        idx = np.arange(st.n)
        first = np.maximum.accumulate(np.where(st.ps, idx, 0))
        start |= ((idx - first - o) % n == 0)
    elif kind == "end":
        start |= np.isin(st.prev, how[1])
        if how[2]:
            drop = np.isin(s, how[1])
    elif kind == "start":
        start |= (s == how[1])
    elif kind == "class":
        c = st.cls
        start |= c if how[1] == "before" else np.r_[False, c[:-1]] & ~st.ps
    elif kind == "surprise":
        x = surprisal(st)
        thr = np.quantile(x[st.odd], 1 - how[1])
        start |= x >= thr
    elif kind == "learned":
        out = np.zeros(st.n, np.uint8)
        lib().lexcut(N(st.n), v(st.sign), v(st.page), v(P(st.odd, np.uint8)), N(4), ctypes.c_double(how[1]), N(6), N(2), ctypes.c_double(5.0), v(out))
        start |= out.astype(bool)
    elif kind == "unforced":
        start |= st.spb & (space_share(st) < how[1])
    elif kind == "gaps":
        thr = np.nanquantile(st.gap[st.odd & st.spb], 1 - how[1])
        start |= st.spb & (st.gap >= thr)
    return P(start.astype(np.uint8) | (drop.astype(np.uint8) << 1), np.uint8)


_MEMO = {}


def surprisal(st):
    key = (id(st), "surprisal")
    if key not in _MEMO:
        out = np.zeros(st.n)
        lib().surprisal(N(st.n), v(st.sign), v(st.page), v(P(st.odd, np.uint8)), N(st.k), v(out))
        _MEMO[key] = out
    return _MEMO[key]


def space_share(st):
    """For each sign: the share of times, on odd pages, that a space stands between its sign before and it (within a line)."""
    inside = ~st.ls & ~st.ps
    a, b = st.prev[inside], st.sign[inside]
    tr = st.odd[inside]
    sp = st.spb[inside]
    code = a * st.k + b
    tot = np.bincount(code[tr], minlength=st.k * st.k).astype(float)
    hit = np.bincount(code[tr & sp], minlength=st.k * st.k).astype(float)
    share = np.where(tot > 0, hit / np.maximum(tot, 1), 0.5)
    out = np.full(st.n, 0.5)
    out[inside] = share[code]
    return out


class Units:
    """The unit stream of one chunking: id (commonest 0), first sign, last sign, page, place in line, start sign position."""

    def __init__(self, st, flags):
        u, s0 = np.zeros(st.n, np.int32), np.zeros(st.n, np.int32)
        m = lib().units(N(st.n), v(st.sign), v(flags), v(u), v(s0))
        u, s0 = u[:m], s0[:m]
        count = np.bincount(u)
        order = np.argsort(-count, kind="stable")
        rank = np.empty_like(order)
        rank[order] = np.arange(len(order))
        self.id = P(rank[u], np.int32)
        self.count = count[order]
        self.start = s0
        self.page, self.line = st.page[s0], st.line[s0]
        kept = (flags & 2) == 0
        # last kept sign of each unit
        ends = np.r_[s0[1:], st.n] - 1
        pos = np.flatnonzero(kept)
        last_pos = pos[np.searchsorted(pos, ends, side="right") - 1]
        self.first, self.last = st.sign[s0], st.sign[last_pos]
        j = np.arange(m)
        ln_start = np.r_[True, self.line[1:] != self.line[:-1]]
        first_in = np.maximum.accumulate(np.where(ln_start, j, 0))
        ln_end = np.r_[self.line[1:] != self.line[:-1], True]
        last_in = np.minimum.accumulate(np.where(ln_end, j, m)[::-1])[::-1]
        pl = j - first_in
        self.place = P(np.where(pl == 0, 0, np.where(pl == 1, 1, np.where(j == last_in, 2, 3))), np.int32)
        self.m, self.flags = m, flags
        self._text = None

    def texts(self, st):
        """unit id -> its signs as one string (one character a sign number), for the word-list figures and the key search."""
        if self._text is None:
            first_of = {}
            for i, x in enumerate(self.id.tolist()):
                if x not in first_of:
                    first_of[x] = i
            t = {}
            ends = np.r_[self.start[1:], st.n]
            for x, i in first_of.items():
                a, b = self.start[i], ends[i]
                t[x] = "".join(chr(0x4e00 + st.sign[q]) for q in range(a, b) if not self.flags[q] & 2)
            self._text = t
        return self._text


def agreement(st, flags, truth):
    """min(share of the chunking's boundaries that are true, share of the true boundaries it finds); page starts left out."""
    a = ((flags & 1) == 1) & ~st.ps
    t = np.asarray(truth, bool) & ~st.ps
    both = (a & t).sum()
    return float(min(both / max(a.sum(), 1), both / max(t.sum(), 1)))


# ---------------------------------------------------------------- test a: ripple between units
def ripple(un):
    k = int(min(MOST, (un.count >= LEAST).sum()))
    z = np.zeros((1 + SHUFFLES, len(LAGS), 2))
    if k < 5 or un.m < 300:
        return z
    ids = P(np.minimum(un.id, k), np.int32)
    g = int(max(un.first.max(), un.last.max())) + 1
    first = np.zeros(k, np.int32)
    last = np.zeros(k, np.int32)
    first[un.id[un.id < k]] = un.first[un.id < k]
    last[un.id[un.id < k]] = un.last[un.id < k]
    M = np.eye(k + 1, dtype=np.uint8)
    pages = P(un.page, np.int32)
    wheel = np.zeros(un.m, np.int32)
    lags = P(LAGS, np.int32)
    riplib().ripple(N(un.m), v(ids), v(ids), v(pages), v(un.place), v(wheel), N(k), N(1), v(first), v(last), N(g), v(M), N(k + 1), v(lags), N(len(LAGS)),
                    N(SHUFFLES), N(0), ctypes.c_int(0), ctypes.c_uint64(number(f"r72 {un.m} {k}")), v(z))
    return z


def ripple_score(z):
    """bits over the shuffles, lags 1 to 4 summed; and the same per 1,000 scored pairs at lag 1."""
    b = z[..., 0]
    base = np.maximum(b[1:].mean(0), 0)
    g = b[0] - base
    pairs = max(z[0, 0, 1], 1)
    return float(g.sum()), float(1000 * g.sum() / pairs)


# ---------------------------------------------------------------- test b: how many units, how evenly used, does a list of units add to the sign rule
def wordlist(st, un):
    import round81_wordlist as r81
    t = un.texts(st)
    words = [t[x] for x in un.id[:35000].tolist()]
    c = Counter(words)
    p = np.array(list(c.values()), float) / len(words)
    out = {"distinct": len(c), "evenness": float(-(p * np.log2(p)).sum() / max(math.log2(len(c)), 1e-9)), "mean length": float(np.mean([len(w) for w in words]))}
    if len(words) >= 1000 and len(c) > 1:
        try:
            f = r81.figures(words)
            f["rule_new"] = r81.rule_new_share(words, np.random.default_rng(number(f"r72 b {len(words)}") % 2 ** 32), times=1)
            out.update({k: float(f[k]) for k in ("a", "b", "c", "d")}, gap=float(100 * (f["new"] - f["rule_new"])))
        except (KeyError, ValueError, IndexError):
            pass
    return out


# ---------------------------------------------------------------- language tables
VOWELS = set("aeiou")


def text_words(name, start=1000):
    return (TEXTS / f"{name}.txt").read_text(encoding="utf-8").split()[start:]


def shorten(w):
    import round81_wordlist as r81
    return r81.shorten(w)


_TABLES = {}


def table(lang):
    """(letters, joint pair shares, letter shares) from texts that no book here is made from. Letters run on across word ends."""
    if lang not in _TABLES:
        words = []
        for t in TABLE_TEXTS[lang]:
            name, start = t if isinstance(t, tuple) else (t, 1000)
            words += text_words(name, start)[:300000]
        if lang == "short":
            words = [shorten(w) for w in words]
        s = "".join(words)
        c = Counter(s)
        letters = sorted(x for x, n in c.items() if n >= 0.0005 * len(s)) if lang == "short" else sorted(set("abcdefghijklmnopqrstuvwxyz"))
        at = {x: i for i, x in enumerate(letters)}
        ids = np.array([at[x] for x in s if x in at])
        L = len(letters)
        J = np.full((L, L), 0.5)
        np.add.at(J, (ids[:-1], ids[1:]), 1)
        J /= J.sum()
        _TABLES[lang] = (letters, J, J.sum(1))
    return _TABLES[lang]


def scramble(J, p, seed):
    """A made-up language with the same letter shares: rows and columns of the table mixed apart, then brought back to the shares."""
    rng = np.random.default_rng(seed)
    L = len(p)
    s, q = rng.permutation(L), rng.permutation(L)
    o = J[np.ix_(s, q)] / np.outer(p[s], p[q]) * np.outer(p, p)
    for _ in range(200):
        o *= (p / o.sum(1))[:, None]
        o *= (p / o.sum(0))[None, :]
    return o / o.sum()


# ---------------------------------------------------------------- test c: does the unit stream fit a language better than made-up languages
def lang_fit(un, seed):
    k = int(min(LANG_V, (un.count >= 20).sum()))
    out = {}
    if k < 5:
        return {g: None for g in LANGS}
    x = P(np.minimum(un.id, k), np.int32)
    for g in LANGS:
        letters, J, p = table(g)
        L = len(letters)
        r = np.zeros(1 + LANG_FAKES)
        lib().lang_fit(N(un.m), v(x), v(P(un.page, np.int32)), N(k), N(L), v(P(J, np.float64)), v(P(p, np.float64)), N(LANG_FAKES), N(LANG_SWEEPS), N(1),
                       ctypes.c_uint64(seed ^ number(g)), v(r))
        out[g] = float((r[0] - r[1:].mean()) / (r[1:].std() + 1.0))
    return out


# ---------------------------------------------------------------- run key: each letter a run of 1 to 3 units
def lm_arrays(J, p, eps):
    L = len(p)
    P2 = J / J.sum(1, keepdims=True)
    lp2 = np.empty((L + 1, L + 1))
    lp2[:L, :L] = np.log((1 - eps) * P2)
    lp2[:L, L] = math.log(eps)
    lp2[L, :L] = np.log((1 - eps) * p / p.sum())
    lp2[L, L] = math.log(eps)
    lp1 = np.r_[np.log((1 - eps) * p / p.sum()), math.log(eps)]
    return P(lp2, np.float64), P(lp1, np.float64)


def rk_stream(st, arm):
    """units (signs after fusing), segment numbers (runs never cross one), for one arm and one style."""
    if arm == "kept":
        seg = np.cumsum(st.ps | st.ls | st.spb)
    else:
        seg = np.cumsum(st.ps)
    return P(seg, np.int32)


def runkey_fit(st, seg, use, J, p, seed, sym=None, k=None, maxrun=3):
    """sym: the units (default: the signs); k: how many kinds of unit. Fitted on positions with use."""
    R = RUNKEY
    sym = st.sign if sym is None else sym
    k = st.k if k is None else k
    lp2, lp1 = lm_arrays(J, p, R["eps"])
    cnt = np.bincount(sym[use], minlength=k) + 0.5
    lq = P(np.log(cnt / cnt.sum()), np.float64)
    ql = P(np.log(R["qlen"]), np.float64)
    room = 4000
    run, let, co, obj = np.zeros(room, np.uint64), np.zeros(room, np.int32), np.zeros(room), np.zeros(1)
    moves = int(min(R["moves"], 3000 * min(k, 400)))
    m = lib().runkey_fit(N(len(sym)), v(P(sym, np.int32)), v(seg), v(P(use, np.uint8)), N(len(p)), v(lp2), v(lp1), N(k), v(lq), v(ql), N(maxrun), N(R["cap"]),
                         ctypes.c_double(R["minc"]), N(R["restarts"] if maxrun > 1 else 2), N(R["iters"] if maxrun > 1 else 0), N(moves), ctypes.c_uint64(seed), N(room), v(run), v(let), v(co), v(obj))
    return {"run": run[:m].copy(), "letter": let[:m].copy(), "count": co[:m].copy(), "lp2": lp2, "lp1": lp1, "lq": lq, "ql": ql, "obj": float(obj[0]),
            "sym": sym, "k": k, "maxrun": maxrun}


def runkey_bits(st, seg, use, key):
    n = np.zeros(1)
    sym = key["sym"]
    b = lib().runkey_bits(N(len(sym)), v(P(sym, np.int32)), v(seg), v(P(use, np.uint8)), N(len(key["lp1"]) - 1), v(key["lp2"]), v(key["lp1"]), N(key["k"]),
                          v(key["lq"]), v(key["ql"]), N(key["maxrun"]), N(len(key["run"])), v(P(key["run"], np.uint64)), v(P(key["letter"], np.int32)),
                          v(P(key["count"], np.float64)), v(n))
    return b, float(n[0])


def spell_bits(st, un):
    """log2 of a spelling chance for each unit kind: sign shares from odd pages, a stop after each sign with chance one half"""
    t = un.texts(st)
    sp = np.bincount(st.sign[st.odd], minlength=st.k) + 0.5
    lsp = np.log2(sp / sp.sum())
    return np.array([sum(lsp[ord(ch) - 0x4e00] for ch in t[x]) - len(t[x]) for x in range(len(un.count))])


def pair_bits(st, un, beta=5.0, gamma=2.0):
    """Test a2 (the first, language-free ranking): bits per sign on even pages when each unit is foretold from the unit before (counted on
    odd pages, leaning on the unit's own share, which leans on its spelling)."""
    ids, odd = un.id.astype(np.int64), un.page % 2 == 1
    K = len(un.count)
    prev = np.r_[-1, ids[:-1]]
    prev[np.r_[True, un.page[1:] != un.page[:-1]]] = K
    c1 = np.bincount(ids[odd], minlength=K).astype(float)
    C = c1.sum()
    ls = spell_bits(st, un)
    lp1 = np.logaddexp2(np.log2(np.maximum(c1, 1e-300)), math.log2(gamma) + ls) - math.log2(C + gamma)
    code = prev * (K + 1) + ids
    tr = np.unique(code[odd], return_counts=True)
    cv = np.bincount(prev[odd], minlength=K + 1).astype(float)
    te = ~odd
    pos = np.searchsorted(tr[0], code[te])
    pos = np.minimum(pos, len(tr[0]) - 1)
    cvu = np.where(tr[0][pos] == code[te], tr[1][pos], 0)
    p = (cvu + beta * 2.0 ** lp1[ids[te]]) / (cv[prev[te]] + beta)
    return float(-np.log2(p).sum() / max((~st.odd).sum(), 1))


UNIT_TOP = 300                  # unit kinds given a chance to be a letter; the rest share one 'rare' unit (their spelling is paid for apart)


def rare_bits(st, un, odd, top):
    """bits, on the even pages, for which rare unit stood where the pooled 'rare' unit stands: its share among the odd pages' rare units,
    leaning on a spelling from the sign shares (a stop after each sign with chance one half)."""
    t = un.texts(st)
    ids = un.id
    rare = ids >= top
    tr = np.bincount(ids[odd & rare], minlength=len(un.count)).astype(float)
    C = tr.sum()
    sp = np.bincount(st.sign[st.odd], minlength=st.k) + 0.5
    lsp = np.log2(sp / sp.sum())
    te = ids[~odd & rare]
    if not len(te):
        return 0.0
    kinds, cnt = np.unique(te, return_counts=True)
    lq = np.array([sum(lsp[ord(ch) - 0x4e00] for ch in t[x]) - len(t[x]) for x in kinds.tolist()])
    lp = np.logaddexp2(np.log2(np.maximum(tr[kinds], 1e-300)), 1.0 + lq) - math.log2(C + 2.0)
    return float(-(cnt * lp).sum())


def unit_key(st, un, seed, langs=LANGS):
    """Test e (the ranking): for each language, a key giving each unit a letter (up to 4 units a letter, the rest noise), fitted on odd pages;
    bits it needs to write the even pages, per sign. A chunker is a fixed rule of the signs, so bits per sign compare across chunkings
    (a dropped marker is told by the cut itself)."""
    seg = P(un.page, np.int32)
    odd = un.page % 2 == 1
    oc = np.bincount(un.id[odd], minlength=len(un.count))
    top = int(min(UNIT_TOP, (oc >= RUNKEY["minc"]).sum()))
    sym = P(np.minimum(un.id, top), np.int32)
    extra = rare_bits(st, un, odd, top)
    signs_even = float((~st.odd).sum())
    return {g: unit_key_table(st, un, seed ^ number(g), table(g)[1], (seg, odd, sym, top, extra, signs_even)) for g in langs}


def unit_key_table(st, un, seed, J, pre=None):
    if pre is None:
        seg = P(un.page, np.int32)
        odd = un.page % 2 == 1
        oc = np.bincount(un.id[odd], minlength=len(un.count))
        top = int(min(UNIT_TOP, (oc >= RUNKEY["minc"]).sum()))
        sym = P(np.minimum(un.id, top), np.int32)
        pre = (seg, odd, sym, top, rare_bits(st, un, odd, top), float((~st.odd).sum()))
    seg, odd, sym, top, extra, signs_even = pre
    key = runkey_fit(st, seg, odd, J, J.sum(1), seed, sym=sym, k=top + 1, maxrun=1)
    b, _n = runkey_bits(st, seg, ~odd, key)
    return (b + extra) / signs_even


def unpack(u):
    out = []
    u = int(u)
    while u > 0:
        out.append(u % 4096 - 1)
        u //= 4096
    return tuple(out[::-1])


def key_agree(k1, k2):
    """share of the first key's runs (weighted by use) that the second key gives the same letter"""
    other = dict(zip(k2["run"].tolist(), k2["letter"].tolist()))
    w = k1["count"]
    same = np.array([other.get(r, -1) == l for r, l in zip(k1["run"].tolist(), k1["letter"].tolist())])
    return float((w * same).sum() / max(w.sum(), 1e-9))


def drift_best(st, arm, use_train):
    """the best no-message yardstick on the even pages: the two-signs-back table, allowed to drift by page (best of a small grid, chosen on
    the scored pages themselves, which can only make it stronger). Returns bits per sign."""
    if arm == "kept":
        # tokens: a space token before each sign that follows a space or starts a line (line ends are word ends)
        sp = st.k
        mark = (st.spb | st.ls) & ~st.ps
        pos = np.arange(st.n) + np.cumsum(mark)
        tok = np.full(st.n + int(mark.sum()), sp, np.int32)
        tok[pos] = st.sign
        page = np.repeat(st.page, 1 + mark)
        style = np.repeat(st.style, 1 + mark)
        tr = np.repeat(use_train, 1 + mark)
        k = st.k + 1
    else:
        sp, tok, page, style, tr, k = -1, st.sign, st.page, st.style, use_train, st.k
    best = math.inf
    for w, b in DRIFT_GRID:
        n = np.zeros(1)
        x = lib().drift_bits(N(len(tok)), v(P(tok, np.int32)), v(P(page, np.int32)), v(P(style, np.int32)), v(P(tr, np.uint8)), N(st.npages), N(k), N(w),
                             ctypes.c_double(b), ctypes.c_int(sp), v(n))
        best = min(best, x / max(n[0], 1))
    return best


def runkey_all(st, seed, langs=LANGS, truth_key=None):
    """Both arms. For each language: key fitted on odd pages, bits on even pages. For the best language: the even-page key (agreement) and the
    scrambled control. Returns figures for the marks."""
    out = {}
    for arm in ("kept", "removed"):
        seg = rk_stream(st, arm)
        odd, even = st.odd, ~st.odd
        res = {}
        for g in langs:
            _l, J, p = table(g)
            key = runkey_fit(st, seg, odd, J, p, seed ^ number(g))
            b, n = runkey_bits(st, seg, even, key)
            res[g] = (b / max(n, 1), key)
        g = min(res, key=lambda x: res[x][0])
        _l, J, p = table(g)
        key = res[g][1]
        ke = runkey_fit(st, seg, even, J, p, seed ^ number(g) ^ 1)
        Js = scramble(J, p, seed ^ number(g) ^ 2)
        ks_ = runkey_fit(st, seg, odd, Js, Js.sum(1), seed ^ number(g) ^ 3)
        bs, ns = runkey_bits(st, seg, even, ks_)
        walk = drift_best(st, arm, odd)
        r = {"language": g, "bits": {x: round(res[x][0], 4) for x in res}, "walk bits": round(walk, 4), "saving": round(walk - res[g][0], 4),
             "agree": round(key_agree(key, ke), 4), "over scrambled": round(bs / max(ns, 1) - res[g][0], 4), "runs": int(len(key["run"]))}
        if truth_key is not None:
            r["true runs found"] = true_runs_found(st, key, truth_key, g)
        out[arm] = r
    return out


def true_runs_found(st, key, truth, lang):
    """truth: {run as a tuple of sign names: letter}, with use counts. Share of true runs used 20 times or more that the key gives their
    true letter; and the same weighted by use."""
    letters = table(lang)[0]
    found = {tuple(st.names[s] for s in unpack(r)): letters[l] for r, l in zip(key["run"].tolist(), key["letter"].tolist())}
    norm = lambda c: {"j": "i", "v": "u"}.get(c, c)  # noqa: E731
    items = [(r, c, n) for r, (c, n) in truth.items() if n >= 20]
    if not items:
        return None
    ok = [norm(found.get(r, "?")) == norm(c) for r, c, _n in items]
    w = np.array([n for _r, _c, n in items], float)
    return [round(float(np.mean(ok)), 3), round(float((w * ok).sum() / w.sum()), 3)]


# ---------------------------------------------------------------- twins
def twin(book, st, seed):
    """No message: a walk on the book's own table of the next sign (or space) from the two before, drifting by page and style as the book's
    own table does (pages within 2 of the page, same style). Same pages, lines and tokens per line; gap widths drawn from the book's own."""
    sp = st.k
    mark = st.spb
    pos = np.arange(st.n) + np.cumsum(mark)
    tok = np.full(st.n + int(mark.sum()), sp, np.int32)
    tok[pos] = st.sign
    rep = 1 + mark.astype(int)
    page, style, line = np.repeat(st.page, rep), np.repeat(st.style, rep), np.repeat(st.line, rep)
    out = np.zeros(len(tok), np.int32)
    w, b = DRIFT_TWIN
    lib().walk_twin(N(len(tok)), v(tok), v(P(page, np.int32)), v(P(style, np.int32)), v(P(line, np.int32)), N(st.npages), N(st.k + 1), N(w), ctypes.c_double(b),
                    ctypes.c_uint64(seed), v(out))
    rng = random.Random(seed)
    widths = st.gap[np.isfinite(st.gap)].tolist()
    pages, gaps = [[] for _ in range(st.npages)], ([[] for _ in range(st.npages)] if widths else None)
    i = 0
    nline = np.bincount(line)
    lp = {int(L): int(p) for L, p in zip(line, page)}
    for L in range(len(nline)):
        seq = out[i:i + nline[L]].tolist()
        i += nline[L]
        words, cur = [], []
        for x in seq:
            if x == sp:
                if cur:
                    words.append(cur); cur = []
            else:
                cur.append(st.names[x])
        if cur:
            words.append(cur)
        if L in lp:
            pages[lp[L]].append(words)
            if gaps is not None:
                gaps[lp[L]].append([rng.choice(widths) for _ in words[1:]])
    d = {"pages": pages, "style": book.get("style"), "class": book.get("class")}
    if gaps is not None:
        d["gaps"] = gaps
    return d


# ---------------------------------------------------------------- the frozen key search, on a chunking's units
_TOOLS = None


def keysearch(st, un, truth_units=None):
    """search_style of round63_keysearch3 (imported, unchanged), with the units as its words, view 'word', lines left to right, both ways.
    Searched on odd pages, judged on the even (set-aside) pages. Returns its figures; with truth: share of set-aside true-run units read right."""
    global _TOOLS
    import round63_keysearch3 as k3
    if _TOOLS is None:
        _TOOLS = k3.Tools()
    t = un.texts(st)
    rows, cur, last = [], [], None
    for x, p in zip(un.id.tolist(), un.page.tolist()):
        if p != last and cur:
            rows.append((last, cur)); cur = []
        cur.append(t[x]); last = p
    if cur:
        rows.append((last, cur))
    aside = {p for p, _ws in rows if p % 2 == 0}
    r, found = k3.search_style(rows, "A", aside, _TOOLS, k3.SET, views=("word",), ways=k3.WAYS, orders=("ltr",))
    out = {"answer": r["answer"], "held": r["held"], "fit": r.get("fit"), "over mark": bool(r["held"] is not None and r["held"] >= k3.MARK)}
    if truth_units is not None and found is not None:
        norm = lambda c: {"j": "i", "v": "u", "y": "i", "k": "c", "z": "s", "w": "u"}.get(c, c)  # noqa: E731
        right = tot = 0
        for p, ws in rows:
            if p % 2:
                continue
            for w in ws:
                c = truth_units.get(w)
                if c is None:
                    continue
                tot += 1
                right += found(w) == norm(c)
        out["true units read right"] = round(right / max(tot, 1), 3)
        out["true units on set-aside pages"] = tot
    return out


# ---------------------------------------------------------------- one book
def chunk_scores(book, ripple_too=True, keep=KEY_TOP, truth=None):
    """Stage A on one book: every chunking's ripple (test a) and pair bits (test a2); the book's yardstick (the drifting walk table, spaces
    removed). score = yardstick - pair bits: how much better the units foretell each other than the best no-message table foretells signs."""
    st = Stream(book)
    walk = drift_best(st, "removed", st.odd)
    res = {}
    for name, how, lines in chunk_table(st, book):
        f = cut_flags(st, how, lines)
        un = Units(st, f)
        r = {"pair bits": round(pair_bits(st, un), 4), "units": int(un.m), "kinds": int(len(un.count)), "_how": (how, lines)}
        r["score"] = round(walk - r["pair bits"], 4)
        if ripple_too:
            r["ripple"] = round(ripple_score(ripple(un))[0], 1)
        if truth is not None:
            r["agreement"] = round(agreement(st, f, truth["cuts"]), 3)
        res[name] = r
        del un, f
    _MEMO.clear()
    for k in sorted(res, key=lambda k: -res[k]["score"])[:keep]:      # only the best few are kept as units for the later tests
        how, lines = res[k]["_how"]
        res[k]["_un"] = Units(st, cut_flags(st, how, lines))
    _MEMO.clear()
    return st, walk, res


def score_book(book, seed, truth=None, shuffled_twin=None, walks=WALKS, keytop=KEY_TOP, runkey=True, wl=True):
    """Every figure of the round for one book. truth (made-up books only, looked at after scoring, for our own count): {"cuts", "lang", "key"}.
    shuffled_twin: the same cipher over shuffled plain letters (made-up books only)."""
    T, t0 = {}, time.time()
    st, walk, real = chunk_scores(book, truth=truth)
    names = list(real)
    T["A real"] = time.time() - t0
    tw, tst = [], []
    for j in range(TWINS):
        tb = twin(book, st, seed + 1 + j)
        s2, w2, r = chunk_scores(tb, keep=1)
        tw.append((w2, r)); tst.append(s2)
        guard()
    chance = {k: float(np.mean([r[k]["ripple"] for _w, r in tw if k in r])) for k in names}
    T["A twins"] = time.time() - t0 - T["A real"]
    order = sorted(names, key=lambda k: -real[k]["score"])
    out = {"chunkings": len(names), "order": order, "yardstick": round(walk, 4),
           "score": {k: real[k]["score"] for k in names}, "pair bits": {k: real[k]["pair bits"] for k in names},
           "ripple": {k: real[k]["ripple"] for k in names}, "ripple over twins": {k: round(real[k]["ripple"] - chance[k], 1) for k in names},
           "units": {k: real[k]["units"] for k in names}, "kinds": {k: real[k]["kinds"] for k in names},
           "twins best": [round(max(r[k]["score"] for k in r), 4) for _w, r in tw], "twins best chunking": [max(r, key=lambda k: r[k]["score"]) for _w, r in tw]}
    if shuffled_twin is not None:
        _s, _w, r = chunk_scores(shuffled_twin, ripple_too=False)
        out["shuffled twin best"] = round(max(x["score"] for x in r.values()), 4)
    if truth is not None:
        out["agreement"] = {k: real[k]["agreement"] for k in names}
    t1 = time.time()
    top = order[:KEY_TOP]
    if wl:
        out["wordlist"] = {k: wordlist(st, real[k]["_un"]) for k in top}
    T["b"] = time.time() - t1
    t1 = time.time()
    out["language fit"] = {k: lang_fit(real[k]["_un"], seed) for k in top}
    T["c"] = time.time() - t1
    t1 = time.time()
    out["unit key"] = {k: unit_key_all(st, real[k]["_un"], seed) for k in top}
    tk = []
    for j in range(TWINS):
        _w, r = tw[j]
        best = max(r, key=lambda k: r[k]["score"])
        tk.append(unit_key_all(tst[j], r[best]["_un"], seed + j))
    out["unit key on twins"] = tk
    del tw, tst
    T["e"] = time.time() - t1
    t1 = time.time()
    if keytop:
        out["keysearch"] = {k: keysearch(st, real[k]["_un"], truth_units=truth_unit_map(st, real[k]["_un"], truth) if truth else None) for k in order[:keytop]}
    T["d"] = time.time() - t1
    t1 = time.time()
    if runkey:
        out["runkey"] = runkey_all(st, seed, truth_key=truth.get("key") if truth else None)
        ws = []
        for j in range(walks):
            ws.append(runkey_all(Stream(twin(book, st, seed + 1 + j)), seed + 100 + j))
            guard()
        out["runkey walks"] = ws
        if truth and truth.get("label"):
            out["round 81 label"] = truth["label"]
    T["runkey"] = time.time() - t1
    out["seconds"] = {k: round(x, 1) for k, x in T.items()}
    return out


def unit_key_all(st, un, seed):
    """unit key bits per sign for each language and for its scrambled control; the language named is the one that beats its control most."""
    real = unit_key(st, un, seed)
    scr = {}
    for g in LANGS:
        _l, J, p = table(g)
        Js = scramble(J, p, seed ^ number(g) ^ 2)
        scr[g] = unit_key_table(st, un, seed ^ 3, Js)
    over = {g: round(scr[g] - real[g], 4) for g in LANGS}
    g = max(over, key=over.get)
    return {"language": g, "over scrambled": over, "bits": {x: round(y, 4) for x, y in real.items()}}


def truth_unit_map(st, un, truth):
    """unit text -> its true letter, for units that are exactly one true run (made-up books with a run key)."""
    if not truth or "key" not in truth:
        return None
    t = un.texts(st)
    out = {}
    for run, (c, _n) in truth["key"].items():
        out["".join(chr(0x4e00 + st.names.index(x)) for x in run if x in st.names)] = c
    return {w: out[w] for w in t.values() if w in out}


# ---------------------------------------------------------------- made-up books
SIGNS = "abcdefghijklmnopqrstuv"
N_WORDS, N_PAGES, LINE_SIGNS = 35000, 220, 45


def layout(words, gaps=None):
    """as round81: 220 pages, a line ends at a word end once it holds 45 signs or more. gaps: one width for the space before each word."""
    per_page = -(-len(words) // N_PAGES)
    pages, gp = [], []
    for p in range(0, len(words), per_page):
        lines, glines, cur, gcur, ln = [], [], [], [], 0
        for i in range(p, min(p + per_page, len(words))):
            w = words[i]
            if cur and gaps is not None:
                gcur.append(gaps[i])
            cur.append(w); ln += len(w)
            if ln >= LINE_SIGNS:
                lines.append(cur); glines.append(gcur); cur, gcur, ln = [], [], 0
        if cur:
            lines.append(cur); glines.append(gcur)
        pages.append(lines); gp.append(glines)
    return pages, (gp if gaps is not None else None)


def plain_letters(lang, which, setname, shuffled=False, seed=0):
    name, extra = BOOK_TEXTS[lang][which]
    words = text_words(name, SET_START[setname] + extra)[:30000]
    if lang == "short":
        words = [shorten(w) for w in words]
    s = "".join(words)
    if shuffled:
        s = list(s)
        random.Random(seed).shuffle(s)
        s = "".join(s)
    return s


def run_table(letters, rng, body=SIGNS, lengths=(1, 2, 3), marker=None):
    """each plain letter: 2 to 4 runs (commonest third 4, middle 3, rest 2), all different; runs of body signs, the marker added at the end"""
    used, table = set(), {}
    third = -(-len(letters) // 3)
    for i, L in enumerate(letters):
        m = 4 if i < third else 3 if i < 2 * third else 2
        runs = []
        while len(runs) < m:
            r = "".join(rng.choice(list(body), int(rng.choice(lengths))))
            if marker:
                r += marker
            if r not in used:
                used.add(r); runs.append(r)
        table[L] = runs
    return table


def run_book(kind, lang, which, setname, seed, shuffled=False):
    """kind: run (runs of 1 to 3 signs, spaces after 4 set signs), marker (runs of 1 to 2 body signs closed by one marker sign, spaces after
    4 set signs), gaps (as run, but a space also at every true run end; true ends wide gaps, the others narrow)."""
    rng = np.random.default_rng(seed)
    s = plain_letters(lang, which, setname)
    freq = Counter(s)
    letters = [c for c, _n in freq.most_common()]
    if kind == "marker":
        mk = SIGNS[int(rng.integers(len(SIGNS)))]
        body = "".join(c for c in SIGNS if c != mk)
        table = run_table(letters, rng, body, (1, 2), mk)
        setsigns = set(rng.choice(list(body), 4, replace=False))
    else:
        table = run_table(letters, rng)
        setsigns = set(rng.choice(list(SIGNS), 4, replace=False))
    if shuffled:
        s = plain_letters(lang, which, setname, True, seed)
    words, gaps, cur, cuts, uses = [], [], "", [], Counter()
    wide, narrow = [], 0
    for ch in s:
        runs = table[ch]
        r = runs[int(rng.integers(len(runs)))]
        uses[r] += 1
        for j, x in enumerate(r):
            if j == 0 and kind == "gaps" and cur:
                words.append(cur); wide.append(True); cur = ""
            cuts.append(j == 0)
            cur += x
            if x in setsigns:
                words.append(cur); wide.append(False); cur = ""; narrow += 1
        if narrow >= N_WORDS:                                     # the same length of book for every kind: 35,000 decoy-ended words
            break
    n_signs = sum(len(w) for w in words)
    cuts = cuts[:n_signs]
    g = None
    if kind == "gaps":
        g = [float(rng.normal(1.6, 0.35) if wide[i - 1] else rng.normal(1.0, 0.35)) if i else 0.0 for i in range(len(words))]
    pages, gp = layout(words, g)
    key = {tuple(r): (c, uses[r]) for c, rs in table.items() for r in rs}
    d = {"pages": pages, "class": sorted(setsigns)}
    if gp is not None:
        d["gaps"] = gp
    truth = {"cuts": cuts, "lang": lang, "key": key, "kind": kind}
    return d, truth


def walk_book(seed):
    import round81_wordlist as r81
    rng = np.random.default_rng(seed)
    pages, _ = layout(r81.walk(rng))
    return {"pages": pages, "class": []}


def copy_book(seed):
    import round81_wordlist as r81
    rng = np.random.default_rng(seed)
    pages, _ = layout(r81.copier(rng))
    return {"pages": pages, "class": []}


def r81_book(kind, i):
    """A Round 81 run cipher remade with its own start number (817001 + its place in the Round 81 list), with the truth kept. The draws are the
    same as round81_wordlist.run_cipher's, in the same order."""
    import round81_wordlist as r81
    jobs = r81.plan()
    idx = [j for j, (k, _l, _m) in enumerate(jobs) if k == kind][i]
    kind_, label, _make = jobs[idx]
    rng = np.random.default_rng(SEEDS["r81"] + idx)
    prep = {"R": lambda w: w, "S": lambda w: [r81.shorten(x) for x in w], "V": r81.no_vowels}[kind[0]]
    free = kind[1] in "24"
    plain = prep(r81.plain_words(label))
    freq = Counter("".join(plain))
    letters = [c for c, _ in freq.most_common()]
    table = r81.run_table(letters, rng, free)
    setsigns = set(rng.choice(list(r81.SIGNS), 4, replace=False))
    words, cur, cuts, uses = [], "", [], Counter()
    for pw in plain:
        for ch in pw:
            runs = table[ch]
            r = runs[int(rng.integers(len(runs)))] if len(runs) > 1 else runs[0]
            uses[r] += 1
            for j, s in enumerate(r):
                cuts.append(j == 0)
                cur += s
                if s in setsigns:
                    words.append(cur); cur = ""
        if len(words) >= r81.N_WORDS:
            break
    words = words[:r81.N_WORDS]
    assert words == r81.run_cipher(prep(r81.plain_words(label)), np.random.default_rng(SEEDS["r81"] + idx), free, True), "not the Round 81 book"
    lines = r81.layout(words)
    n_signs = sum(len(w) for w in words)
    pages = layout(words)[0]
    lang = "short" if kind[0] == "S" else label.split("_")[0] + (" without vowels" if kind[0] == "V" else "")
    return {"pages": pages, "class": sorted(setsigns)}, {"cuts": cuts[:n_signs], "lang": lang, "key": {tuple(r): (c, uses[r]) for c, rs in table.items() for r in rs},
                                                          "kind": f"r81 {kind}", "label": label, "lines": len(lines)}


# ---------------------------------------------------------------- the Borg cipher (a real solved Latin cipher, one sign a letter)
def borg_pages():
    """Cipher pages: running lines only, the editor's clear text in brackets and <...> lines taken out, signs = letters and digits."""
    text = (REAL / "borg_cipher.txt").read_text(encoding="utf-8")
    text = re.sub(r"\[[^\]]*\]", " ", text)
    pages, cur = [], None
    for ln in text.splitlines():
        if ln.startswith("#page"):
            cur = []
            pages.append(cur)
            continue
        if cur is None or ln.startswith("#") or ln.startswith("<"):
            continue
        ws = [re.sub(r"[^0-9A-Za-z]", "", w) for w in ln.split()]
        ws = [w for w in ws if w]
        if ws:
            cur.append(ws)
    return [p for p in pages if sum(len(l) for l in p) >= 5]


def borg_truth_key(pages):
    """sign -> letter, from the published answer: on each page the cipher words are lined up with the answer's words (same length counts as a
    match), and each sign takes the letter it most often stands for. Used only after scoring."""
    ans = (REAL / "borg_latin_answer.txt").read_text(encoding="utf-8")
    blocks = re.split(r"^#page.*$", ans, flags=re.M)[1:]
    cip = (REAL / "borg_cipher.txt").read_text(encoding="utf-8")
    cblocks = re.split(r"^#page.*$", re.sub(r"\[[^\]]*\]", " ", cip), flags=re.M)[1:]
    pair = Counter()
    for a, c in zip(blocks, cblocks):
        a = a.strip().split("\n\n")[0]
        aw = [re.sub(r"[^a-z]", "", w) for w in re.sub(r"\[[^\]]*\]", "", a.lower().replace("|", " ")).split()]
        aw = [w for w in aw if w]
        cw = [re.sub(r"[^0-9A-Za-z]", "", w) for ln in c.splitlines() if not ln.startswith(("<", "#")) for w in ln.split()]
        cw = [w for w in cw if w]
        n, m = len(cw), len(aw)
        if not n or not m or n * m > 4e6:
            continue
        S = np.zeros((n + 1, m + 1))
        S[1:, 0] = -0.5 * np.arange(1, n + 1)
        S[0, 1:] = -0.5 * np.arange(1, m + 1)
        for i in range(1, n + 1):
            for j in range(1, m + 1):
                S[i, j] = max(S[i - 1, j - 1] + (1 if len(cw[i - 1]) == len(aw[j - 1]) >= 2 else -1), S[i - 1, j] - 0.5, S[i, j - 1] - 0.5)
        i, j = n, m
        while i and j:
            if S[i, j] == S[i - 1, j - 1] + (1 if len(cw[i - 1]) == len(aw[j - 1]) >= 2 else -1):
                if len(cw[i - 1]) == len(aw[j - 1]) >= 2:
                    for x, y in zip(cw[i - 1], aw[j - 1]):
                        pair[x, y] += 1
                i, j = i - 1, j - 1
            elif S[i, j] == S[i - 1, j] - 0.5:
                i -= 1
            else:
                j -= 1
    by = {}
    for (x, y), n in pair.items():
        by.setdefault(x, Counter())[y] += n
    key = {}
    for x, c in by.items():
        y, n = c.most_common(1)[0]
        if n >= 20 and n >= 0.6 * sum(c.values()):
            key[x] = y
    return key


def borg_books():
    """(name, book, truth): as it stands; spaces removed (one long run a line); decoy spaces added after three set signs."""
    pages = borg_pages()
    key = borg_truth_key(pages)
    count = Counter(ch for p in pages for l in p for w in l for ch in w)
    tkey = {(x,): (y, count[x]) for x, y in key.items()}
    out = []
    flat = lambda pg: [[["".join(l)] for l in p] for p in pg]  # noqa: E731
    rng = random.Random(SEEDS["borg"])
    common = [c for c, _n in count.most_common(12)]
    setsigns = set(rng.sample(common, 3))

    def decoy(pg):
        res = []
        for p in pg:
            lines = []
            for l in p:
                ws, cur = [], ""
                for ch in "".join(l):
                    cur += ch
                    if ch in setsigns:
                        ws.append(cur); cur = ""
                if cur:
                    ws.append(cur)
                lines.append(ws)
            res.append(lines)
        return res
    for name, pg in (("borg as it stands", pages), ("borg spaces removed", flat(pages)), ("borg decoy spaces", decoy(pages))):
        n = sum(len(w) for p in pg for l in p for w in l)
        out.append((name, {"pages": pg, "class": []}, {"cuts": [True] * n, "lang": "latin", "key": tkey, "kind": name}))
    return out


# ---------------------------------------------------------------- sets of books
KINDS = ("run", "marker", "gaps")


def plan(which):
    """(name, maker -> (book, truth or None, shuffled twin or None))"""
    jobs = []
    base = SEEDS.get(which, 0)
    if which in ("dev", "mark", "judge"):
        per = {"dev": 1, "mark": 1, "judge": 3}[which]
        nmsg = {"dev": 2, "mark": 6, "judge": 20}[which]
        i = 0
        for kind in KINDS:
            for lang in LANGS:
                for w in range(per):
                    seed = base + 10 * i
                    jobs.append((f"{which}_{kind}_{lang}_{w}_{seed}", lambda kind=kind, lang=lang, w=w, seed=seed:
                                 (*run_book(kind, lang, w, which, seed), run_book(kind, lang, w, which, seed, shuffled=True)[0])))
                    i += 1
        for j in range(nmsg):
            seed = base + 500 + 10 * j
            if j % 2 == 0:
                jobs.append((f"{which}_walk_{seed}", lambda seed=seed: (walk_book(seed), None, None)))
            else:
                jobs.append((f"{which}_copy_{seed}", lambda seed=seed: (copy_book(seed), None, None)))
    elif which == "borg":
        for name, b, t in borg_books():
            jobs.append((name.replace(" ", "_"), lambda b=b, t=t: (b, t, None)))
    elif which == "r81":
        for kind in ("R2", "S2", "V2", "V1"):
            for i in range(6):
                jobs.append((f"r81_{kind}_{i}", lambda kind=kind, i=i: (*r81_book(kind, i), None)))
    return jobs


def run(which, only=None, walks=WALKS, keytop=KEY_TOP):
    low()
    (OUT / which).mkdir(parents=True, exist_ok=True)
    for i, (name, make) in enumerate(plan(which)):
        if only and name not in only and str(i) not in only:
            continue
        p = OUT / which / f"{name}.json.gz"
        if p.exists():
            continue
        guard()
        t = time.time()
        book, truth, shuf = make()
        seed = number(f"round 72 {name}") % 2 ** 62
        kt = keytop
        if which in ("mark", "r81"):
            kt = 0
        elif which == "judge":
            kt = 1 if (truth and truth["lang"] in ("latin", "short")) or (not truth and name.split("_")[-1] < str(SEEDS["judge"] + 560)) else 0
        r = score_book(book, seed, truth=truth, shuffled_twin=shuf, walks=0 if which == "r81" else walks, keytop=kt,
                       wl=which != "r81")
        r["book"] = name
        if truth:
            r["truth"] = {"lang": truth["lang"], "kind": truth["kind"]}
        p.write_bytes(gzip.compress(json.dumps(r).encode()))
        print(name, "seconds", round(time.time() - t), r["seconds"], flush=True)

# ---------------------------------------------------------------- the counts against RULE.txt
MARGIN = [0.0, 0.0]


def verdict(r):
    """LEAD, NOTHING or CANNOT TELL, the arm that leads, the language named, and the marks passed in each arm."""
    if not r.get("runkey walks"):
        return {"verdict": "not judged (no walks)", "arm": None, "language": r["runkey"]["removed"]["language"], "passed": {}}
    passed = {}
    for a in ("kept", "removed"):                                   # each arm against the twins' same arm
        ws = [w[a] for w in r["runkey walks"]]
        x = r["runkey"][a]
        passed[a] = {"saving": x["saving"] > max(w["saving"] for w in ws) + MARGIN[0],
                     "agree": x["agree"] >= 0.8 and x["agree"] > max(w["agree"] for w in ws),
                     "scrambled": x["over scrambled"] > max(w["over scrambled"] for w in ws) + MARGIN[1]}
    lead = [a for a in passed if all(passed[a].values())]
    if lead:
        arm = max(lead, key=lambda a: r["runkey"][a]["saving"])
        v = "LEAD"
    else:
        arm = None
        v = "NOTHING" if all(sum(passed[a].values()) <= 1 for a in passed) else "CANNOT TELL"
    lang = r["runkey"][arm or "removed"]["language"]
    return {"verdict": v, "arm": arm, "language": lang, "passed": passed}


def read(which):
    return [json.loads(gzip.open(p).read()) for p in sorted((OUT / which).glob("*.json.gz"))]


def excess(r):
    """largest excess over the twins in (1) and (3) in any arm (for the margin rule)"""
    out = [0.0, 0.0]
    for a in ("kept", "removed"):
        ws = [w[a] for w in r["runkey walks"]]
        out[0] = max(out[0], r["runkey"][a]["saving"] - max(w["saving"] for w in ws))
        out[1] = max(out[1], r["runkey"][a]["over scrambled"] - max(w["over scrambled"] for w in ws))
    return out


def show():
    lines = []
    say = lambda t="": (lines.append(t), print(t))  # noqa: E731
    mark = read("mark")
    leads = [r for r in mark if "truth" not in r and verdict(r)["verdict"] == "LEAD"]
    if leads:
        ex = [excess(r) for r in leads]
        MARGIN[0], MARGIN[1] = 1.25 * max(x[0] for x in ex), 1.25 * max(x[1] for x in ex)
    say(f"Round 72 result (rules in RULE.txt). Margin from the mark set: (1) +{MARGIN[0]:.3f}, (3) +{MARGIN[1]:.3f}"
        f" ({len(leads)} mark-set no-message books led).")
    for which in ("mark", "judge", "borg", "r81"):
        rs = read(which)
        if not rs:
            continue
        say()
        say(f"== {which}: {len(rs)} books")
        box = {}
        for r in rs:
            t = r.get("truth", {})
            kind = t.get("kind", r["book"].split("_")[1])
            v = verdict(r)
            o = r["order"][0]
            ag = r.get("agreement", {}).get(o)
            lang_ok = t.get("lang") == v["language"] if t else None
            b = box.setdefault(kind, Counter())
            b["books"] += 1
            b["LEAD"] += v["verdict"] == "LEAD"
            b["NOTHING"] += v["verdict"] == "NOTHING"
            b["CANNOT TELL"] += v["verdict"] == "CANNOT TELL"
            if t:
                b["chunking right"] += bool(ag is not None and ag >= 0.8)
                b["language right"] += bool(lang_ok and v["verdict"] == "LEAD")
            rk = r["runkey"]["removed"]
            tr = rk.get("true runs found")
            if v["arm"] and r["runkey"][v["arm"]].get("true runs found"):
                tr = r["runkey"][v["arm"]]["true runs found"]
            if tr:
                b["true runs found >= 0.8 (by use)"] += tr[1] >= 0.8
            pas = " ".join(f"{a}:{''.join('+' if v['passed'][a][k] else '-' for k in ('saving', 'agree', 'scrambled'))}" for a in v["passed"])
            ks = r.get("keysearch", {}).get(o)
            say(f"  {r['book'][:40]:40s} {v['verdict']:12s} {pas:22s} chunking {o[:22]:22s} agree {'-' if ag is None else f'{ag:.2f}'} "
                f"lang {v['language']}/{t.get('lang', '-')} true runs {tr} {'' if not ks else 'keysearch ' + json.dumps(ks)}"
                f"{' | R81 ' + r['round 81 label'] if r.get('round 81 label') else ''}")
        say(f"  {'kind':28s} " + " | ".join(("books", "LEAD", "NOTHING", "CANNOT TELL", "chunking right", "language right", "true runs found >= 0.8 (by use)")))
        for k, b in box.items():
            say(f"  {k:28s} " + " | ".join(str(b[x]) for x in ("books", "LEAD", "NOTHING", "CANNOT TELL", "chunking right", "language right", "true runs found >= 0.8 (by use)")))
    secs = [r["seconds"] for w in ("judge",) for r in read(w)]
    if secs:
        say()
        say("seconds a book (judged set, mean): " + ", ".join(f"{k} {np.mean([s.get(k, 0) for s in secs]):.0f}" for k in secs[0]))
    (OUT / "RESULT.txt").write_text(chr(10).join(lines) + chr(10), encoding="utf-8")


# ---------------------------------------------------------------- the engine (src/round72_engine.rs): build, language tables, stream format, twins
ENGINE_RS = SRC / "round72_engine.rs"
TABLE_DIR = OUT / "tables"


def engine_build():
    """build the engine binary (named by the fingerprint of its two source files); returns its path"""
    h = hashlib.sha256(ENGINE_RS.read_bytes() + RUST.read_bytes()).hexdigest()[:16]
    exe = OUT / "build" / f"engine_{h}.exe"
    if not exe.exists():
        exe.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["rustc", "+stable-x86_64-pc-windows-gnu", "--edition", "2021", "-O", "-C", "target-cpu=x86-64-v3", "-C", "panic=abort",
                        "-C", "strip=symbols", "-o", str(exe), str(ENGINE_RS)], check=True, capture_output=True)
    return exe


def engine_tables():
    """language tables for the engine (letters; letter shares; the joint letter-pair table), real and scrambled; made from the
    cipher-bank texts named in TABLE_TEXTS. Hold no book text."""
    TABLE_DIR.mkdir(parents=True, exist_ok=True)
    for g in LANGS:
        letters, J, p = table(g)
        Js = scramble(J, p, number(f"engine scrambled {g}") % 2 ** 32)
        for nm, JJ in ((g, J), (f"{g}_scrambled", Js)):
            rows = [" ".join(f"{x:.8g}" for x in r) for r in JJ]
            (TABLE_DIR / f"{nm}.txt").write_text("".join(letters) + "\n" + " ".join(f"{x:.8g}" for x in JJ.sum(1)) + "\n" + "\n".join(rows) + "\n")
    return TABLE_DIR


def to_stream(book, name, truth=None, sign_ids=None):
    """the engine's STDIN format for one book (see work/ROUND72-ENGINE.md). Signs become small integers (commonest 0) unless sign_ids is
    given. truth (made-up books only): {"cuts": true unit starts, "key": {run: (letter, uses)}} -> T and K lines."""
    words = [w for lines in book["pages"] for ws in lines for w in ws]
    if sign_ids is None:
        cnt = Counter(ch for w in words for ch in signs_of(w))
        sign_ids = {c: i for i, (c, _n) in enumerate(cnt.most_common())}
    st = book.get("style") or "A" * len(book["pages"])
    meta = book.get("meta") or [(p, 0, p // 4, 0) for p in range(len(book["pages"]))]
    kinds = book.get("kinds")
    gaps, uns = book.get("gaps"), book.get("unsure")
    out = [f"B {name}"]
    for p, lines in enumerate(book["pages"]):
        pid, _s, sheet, sec = meta[p][:4]
        mark = meta[p][4] if len(meta[p]) > 4 else 0
        out.append(f"P {pid} {ord(st[p]) - 65 if isinstance(st[p], str) else st[p]} {sheet} {sec} {mark}")
        for li, ws in enumerate(lines):
            k = kinds[p][li] if kinds else 0
            out.append(f"L {k} " + " ".join(".".join(str(sign_ids[ch]) for ch in signs_of(w)) for w in ws))
            if gaps and len(ws) > 1:
                u = uns[p][li] if uns else [0] * (len(ws) - 1)
                out.append("G " + " ".join(f"{g:.3f}:{int(x)}" for g, x in zip(gaps[p][li], u)))
            if book.get("xy"):
                out.append("X " + " ".join(f"{x:.4f}:{y:.4f}" for x, y in book["xy"][p][li]))
            if book.get("hard"):
                out.append("H " + " ".join(f"{x:.4f}" for x in book["hard"][p][li]))
    if truth is not None:
        out.append("T " + "".join("1" if x else "0" for x in truth["cuts"]))
        for run, (c, n) in (truth.get("key") or {}).items():
            if n >= 20 and all(x in sign_ids for x in run):
                out.append(f"K {c} " + ".".join(str(sign_ids[x]) for x in run))
    out.append("E")
    return "\n".join(out) + "\n"


def from_stream(text):
    """the engine format back into books (for the twin maker): [(name, book)]; signs stay the stream's integers (as strings)."""
    books, cur = [], None
    for raw in text.splitlines():
        t = raw.split()
        if not t or t[0].startswith("#"):
            continue
        if t[0] == "B":
            cur = {"name": " ".join(t[1:]), "pages": [], "meta": [], "kinds": [], "gaps": [], "unsure": [], "style": []}
        elif t[0] == "P":
            cur["pages"].append([]); cur["kinds"].append([]); cur["gaps"].append([]); cur["unsure"].append([])
            v = [int(x) for x in t[1:]] + [0, 0, 0]
            cur["meta"].append((v[0], v[1], v[2], v[3])); cur["style"].append(chr(65 + v[1]))
        elif t[0] == "L":
            ws = [w.split(".") for w in t[2:]]
            cur["pages"][-1].append(ws); cur["kinds"][-1].append(int(t[1]))
            cur["gaps"][-1].append([1.0] * max(len(ws) - 1, 0)); cur["unsure"][-1].append([0] * max(len(ws) - 1, 0))
        elif t[0] == "G":
            g = [x.split(":") for x in t[1:]]
            cur["gaps"][-1][-1] = [float(a) for a, _b in g]; cur["unsure"][-1][-1] = [int(b) for _a, b in g]
            cur["has gaps"] = True
        elif t[0] == "E":
            cur["style"] = "".join(cur["style"])
            books.append(cur); cur = None
    return books


def engine_twins(text, n, seed=0, leaner=False):
    """N no-message twins of each book in the stream text, in the same format (drifting walk on the two-signs-back table by page and
    style, with the book's own pages, lines and words per line; gap widths and unsure flags drawn from the book's own). leaner: also
    Round 82's word-leaning writer, when its module can be imported (else a hook that says so)."""
    out = []
    for b in from_stream(text):
        book = {"pages": b["pages"], "style": b["style"], "gaps": b["gaps"] if b.get("has gaps") else None}
        st = Stream(book)
        rate = float(np.mean([x for p in b["unsure"] for L in p for x in L] or [0]))
        ids = {str(i): str(i) for i in range(10000)}
        for j in range(n):
            tb = twin(book, st, seed + 1 + j)
            rng = random.Random(seed + 7 + j)
            tb["meta"], tb["kinds"] = b["meta"], b["kinds"]
            if tb.get("gaps"):
                tb["unsure"] = [[[int(rng.random() < rate) for _ in L] for L in p] for p in tb["gaps"]]
            tb["style"] = b["style"]
            out.append(to_stream(tb, f"{b['name']} walk twin {j + 1}", sign_ids=ids))
        if leaner:
            try:
                import round82_leaner as r82
                model = [[["".join(chr(0x4e00 + int(x)) for x in w) for w in L] for L in p] for p in b["pages"]]
                pages = r82.leaner(model, 1.0, np.random.default_rng(seed + 99))
                lb = {"pages": [[[[str(ord(ch) - 0x4e00) for ch in w] for w in L] for L in p] for p in pages], "style": b["style"], "meta": b["meta"], "kinds": b["kinds"]}
                out.append(to_stream(lb, f"{b['name']} leaner twin", sign_ids=ids))
            except Exception as e:                                          # the hook: say why, make nothing
                print(f"# leaner twin not made: {type(e).__name__}", file=sys.stderr)
    return "".join(out)


# ---------------------------------------------------------------- the main session's entry (not run here: this round never reads the manuscript)
def split_styles(book):
    """one book for each writing style: its pages in order (odd and even counted again inside the style), gaps kept."""
    st = book.get("style") or "A" * len(book["pages"])
    out = {}
    for s in sorted(set(st)):
        idx = [i for i, x in enumerate(st) if x == s]
        b = {k: v for k, v in book.items() if k not in ("pages", "gaps", "style")}
        b["pages"] = [book["pages"][i] for i in idx]
        if book.get("gaps"):
            b["gaps"] = [book["gaps"][i] for i in idx]
        b["style"] = s * len(idx)
        out[s] = b
    return out


def score_styles(book, seed):
    """Every test on each writing style apart, with 20 walk twins, the key search on the best 3, as the plan says. Returns {style: figures},
    each with its verdict."""
    out = {}
    for s, b in split_styles(book).items():
        r = score_book(b, seed ^ number(s), walks=WALKS, keytop=KEY_TOP)
        r["verdict"] = verdict(r)
        out[s] = r
    return out


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "engine-build":
        print(engine_build().name, engine_tables().name); sys.exit(0)
    if len(sys.argv) > 1 and sys.argv[1] == "engine-twins":               # STDIN: books in the engine format; STDOUT: the book(s) then N twins each
        text = sys.stdin.read()
        sys.stdout.write(text + engine_twins(text, int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 0, "--leaner" in sys.argv)); sys.exit(0)
    a = sys.argv[1:]
    if a[0] == "run":
        run(a[1], a[2:])
    elif a[0] == "dev":                                           # development: 5 walks, no key search
        run("dev", a[1:], walks=5, keytop=0)
    elif a[0] == "show":
        show()
