"""Generic cheap cipher checks for ANY text (step 3 of mystery-text-run-all), written for the blind benchmark run.

Nothing here names a Voynich sign or loads the Voynich file. A text is `lines`: pages -> lines -> words, each word
a string with one character per sign (as any_loader.load() gives in Line.words). Language statistics come from
the leak-reduced shelf data/shelf2/ (each comparison book's SECOND half only; see any_shelf2.py).

What is here:
- basic(): sign count, index of coincidence (as "times flat" = IoC x number of signs), h1, h2, word length.
- gap_pred(): how well the signs either side predict a word space (as M5). Near 0: spaces are not word breaks.
- anagram_ratio(): different words once letters are sorted / different words. Well below 1: the letters inside
  words were shuffled (each copy of a word spelled differently).
- period_scan(): index of coincidence of every p-th sign, p = 1..30 (a repeating key shows as a peak).
- solvers (fixed small budgets): substitution with spaces (subst_solve), substitution without spaces
  (unspaced_solve, scored by word-list segmentation), anagram solver for in-word shuffles (anagram_solve),
  repeating-key solver with unknown sign labels (vigenere_solve), line columnar untransposition scan
  (columnar_scan).
- lang_guess(): nearest shelf language from word lengths and the sorted sign-frequency profile (both survive a
  one-for-one substitution).

The pass marks are all in any_bench_run.MARK. They were set by src/any_bench_calibrate.py on the shelf texts' FIRST halves and
on controls made here (substitutions, shuffles, generated gibberish), before any verdict on a test text was read.
"""
import math
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT  # noqa: E402

SHELF2 = ROOT / "data" / "shelf2"
LANGS = ["latin_1484_travel", "italian_1350s_chronicle", "german_1464_building", "hebrew_1204_philosophy",
         "finnish_1849_verse"]
CATALOGUE = "latin_1753_catalogue"
MIN_LEN = 3

# ---- pass marks: see any_bench_run.MARK; set from results/any_bench_calib_*.json BEFORE test verdicts were read ----
# The values are filled in after the calibration run; see BENCH-RUN.md for how each was chosen.
# The pass marks actually used are all in any_bench_run.MARK (one place), set from the calibration files.
MARKS = None


# ---------------- shelf ----------------

class Lang:
    """Letter and word statistics of one shelf language, from the second half of its book only."""

    def __init__(self, name):
        self.name = name
        words = (SHELF2 / f"{name}.train.txt").read_text(encoding="utf-8").split()
        self.words = words
        self.wc = Counter(words)
        lc = Counter("".join(words))
        self.present = [c for c, _ in lc.most_common()]
        if name.startswith("hebrew"):
            self.alpha = sorted(lc)
        else:
            self.alpha = sorted(set(lc) | set("abcdefghijklmnopqrstuvwxyz"))
        self.letters = self.present + [c for c in self.alpha if c not in lc]   # frequency order, absent last
        self.m = len(self.present)
        self.idx = {c: i + 1 for i, c in enumerate(self.letters)}                # 0 = gap
        k = len(self.letters) + 1
        tri = np.zeros((k, k, k))
        ng = np.zeros((k, k, k))
        for w in words:
            s = [0, 0] + [self.idx[c] for c in w] + [0]
            for a, b, c in zip(s, s[1:], s[2:]):
                tri[a, b, c] += 1
        stream = [self.idx[c] for c in "".join(words)]
        np.add.at(ng, (np.array(stream[:-2]), np.array(stream[1:-1]), np.array(stream[2:])), 1)
        self.logp = np.log((tri + 0.1) / (tri.sum(axis=2, keepdims=True) + 0.1 * k))
        self.logp_ng = np.log((ng + 0.1) / (ng.sum(axis=2, keepdims=True) + 0.1 * k))
        uni = np.array([lc.get(c, 0) for c in self.letters], dtype=float) + 0.5
        self.logu = np.log(uni / uni.sum())                                       # by letter index - 1
        self.vocab = {w for w in self.wc if len(w) >= MIN_LEN}
        total = sum(self.wc.values())
        self.wlogp = {w: -math.log(n / total) for w, n in self.wc.items() if len(w) <= 16}
        self.anag = Counter()
        self.anag_best = {}
        for w, n in self.wc.most_common():
            key = "".join(sorted(w))
            self.anag[key] += n
            self.anag_best.setdefault(key, w)
        self.wlen = length_hist(words)
        self.profile = profile(words)
        self.top = [w for w, _ in self.wc.most_common(30)]
        self.pairs = set(zip(words, words[1:]))


_LANG_CACHE = {}


def lang(name):
    if name not in _LANG_CACHE:
        _LANG_CACHE[name] = Lang(name)
    return _LANG_CACHE[name]


# ---------------- small helpers ----------------

def flat(lines):
    return [w for page in lines for line in page for w in line]


def by_line(lines):
    return [line for page in lines for line in page if line]


def entropy(counts):
    c = np.array([x for x in counts if x > 0], dtype=float)
    p = c / c.sum()
    return float(-(p * np.log2(p)).sum())


def mutual_info(pairs):
    pairs = list(pairs)
    if not pairs:
        return 0.0
    return entropy(Counter(a for a, _ in pairs).values()) + entropy(Counter(b for _, b in pairs).values()) - \
        entropy(Counter(pairs).values())


def length_hist(words, top=12):
    c = Counter(min(len(w), top) for w in words)
    n = sum(c.values())
    return np.array([c.get(i, 0) / n for i in range(1, top + 1)])


def profile(words, size=30):
    c = Counter("".join(words))
    n = sum(c.values())
    p = sorted((v / n for v in c.values()), reverse=True)[:size]
    return np.array(p + [0.0] * (size - len(p)))


def found_share(words, vocab):
    long = [w for w in words if len(w) >= MIN_LEN]
    return sum(w in vocab for w in long) / len(long) if long else 0.0


def type_found(words, L, k=5):
    """Share of DIFFERENT words of k+ letters found in the shelf. Letter-level gibberish makes up many long words
    that are not real; a real text's long words are mostly real."""
    t = {w for w in words if len(w) >= k}
    return sum(w in L.wc for w in t) / max(1, len(t))


def pair_gain(words, L, rng, shuffles=10):
    """Share of neighbouring word pairs that also stand side by side in the shelf, minus the same with the words in
    random order. Near 0: the words are real but their order carries nothing (word salad)."""
    def share(ws):
        return sum(p in L.pairs for p in zip(ws, ws[1:])) / max(1, len(ws) - 1)
    real = share(words)
    base = []
    for _ in range(shuffles):
        w2 = list(words)
        rng.shuffle(w2)
        base.append(share(w2))
    return real - float(np.mean(base)), real


# ---------------- cheap diagnostics ----------------

def basic(lines):
    words = flat(lines)
    counts = Counter("".join(words))
    total = sum(counts.values())
    n = len(counts)
    run, k99 = 0, 0
    for _, c in counts.most_common():
        run += c
        k99 += 1
        if run >= 0.99 * total:
            break
    arr = np.array(list(counts.values()), dtype=float)
    ioc = float((arr * (arr - 1)).sum() / (total * (total - 1)))
    seq = []
    for line in by_line(lines):
        seq.append(None)
        for w in line:
            seq.extend(w)
            seq.append(None)
    h1 = entropy(Counter(seq).values())
    h2 = entropy(Counter(zip(seq, seq[1:])).values()) - entropy(Counter(seq[:-1]).values())
    return {"words": len(words), "different words": len(set(words)), "signs": n, "signs covering 99%": k99,
            "ioc": ioc, "ioc times flat": ioc * n, "h1 (bits, gap counted)": h1, "h2 (bits, gap counted)": h2,
            "mean word length": float(np.mean([len(w) for w in words])),
            "type share (first 3000 words)": len(set(words[:3000])) / max(1, len(words[:3000]))}


def gap_pred(lines):
    """1 - H(gap | sign before, sign after) / H(gap), over every place between two signs of a line (as M5)."""
    rows = []
    for line in by_line(lines):
        chars = []
        gaps = []
        for j, w in enumerate(line):
            for t, ch in enumerate(w):
                if chars:
                    gaps.append(t == 0)
                chars.append(ch)
        for g, (a, b) in zip(gaps, zip(chars, chars[1:])):
            rows.append((a, b, g))
    if not rows:
        return 0.0
    hg = entropy(Counter(g for _, _, g in rows).values())
    hab = entropy(Counter((a, b) for a, b, _ in rows).values())
    habg = entropy(Counter(rows).values())
    return float(1 - (habg - hab) / hg) if hg > 0 else 0.0


def anagram_ratio(words):
    long = [w for w in words if len(w) >= 2]
    t = set(long)
    return len({"".join(sorted(w)) for w in t}) / max(1, len(t))


def sign_stream(lines):
    return [ch for w in flat(lines) for ch in w]


def ioc_of(seq):
    c = np.array(list(Counter(seq).values()), dtype=float)
    n = c.sum()
    return float((c * (c - 1)).sum() / (n * (n - 1))) if n > 1 else 0.0


def period_scan(stream, pmax=30):
    """Mean IoC of the p columns, over the IoC of the whole stream, p = 1..pmax."""
    base = ioc_of(stream)
    ratios = {}
    for p in range(1, pmax + 1):
        ratios[p] = float(np.mean([ioc_of(stream[i::p]) for i in range(p)]) / base) if base else 0.0
    best = max(ratios.values())
    # the smallest p that reaches 90% of the best rise (multiples of the true period also peak)
    first = min((p for p, r in ratios.items() if p > 1 and r - 1 >= 0.9 * (best - 1)), default=1)
    return {"ratios": ratios, "best ratio": best, "period": first}


def bigram_info(seqs):
    return mutual_info((a, b) for s in seqs for a, b in zip(s, s[1:]))


def word_codes(words):
    signs = [s for s, _ in Counter("".join(words)).most_common()]
    sid = {s: i for i, s in enumerate(signs)}
    return signs, sid


# ---------------- substitution solver (spaces kept) ----------------

def _climb(n, m, score, rng, restarts, steps, many, init=None):
    best_key, best = None, -math.inf
    for r in range(restarts):
        if r == 0 and init is not None:
            key = np.array(init, dtype=np.int64)
        elif many:
            key = rng.integers(0, m, n)
        else:
            key = rng.permutation(max(m, n))[:n] % m
        cur = score(key)
        for _ in range(steps):
            new = key.copy()
            i = rng.integers(n)
            if many or rng.random() < 0.3:
                t = rng.integers(m)
                if not many:
                    h = np.flatnonzero(new == t)
                    if h.size:
                        new[h[0]] = new[i]
                new[i] = t
            else:
                j = rng.integers(n)
                new[i], new[j] = new[j], new[i]
            s = score(new)
            if s >= cur:
                key, cur = new, s
        if cur > best:
            best_key, best = key, cur
    return best_key, best


def subst_solve(words, L, rng, restarts=4, steps=4000, max_words=4000):
    """Hill-climb sign -> letter with letter triples (word gaps counted). Several signs to one letter allowed when
    there are more signs than letters. Returns (decoded words, key dict, score per triple)."""
    words = words[:max_words]
    signs, sid = word_codes(words)
    n, m = len(signs), L.m
    tri = Counter()
    for w in words:
        s = [0, 0] + [sid[c] + 1 for c in w] + [0]
        tri.update(zip(s, s[1:], s[2:]))
    keys = np.array(list(tri.keys()), dtype=np.int64)
    cnt = np.array(list(tri.values()), dtype=float)
    a, b, c = keys[:, 0], keys[:, 1], keys[:, 2]
    many = n > m

    def score(key):
        kk = np.concatenate([[0], key + 1])
        return float((cnt * L.logp[kk[a], kk[b], kk[c]]).sum())

    init = [i % m for i in range(n)]
    key, best = _climb(n, m, score, rng, restarts, steps, many, init)
    kd = {s: L.letters[key[sid[s]]] for s in signs}
    return ["".join(kd[ch] for ch in w) for w in words], kd, best / cnt.sum()


def shuffled_signs(words, rng):
    allsigns = list("".join(words))
    rng.shuffle(allsigns)
    out, at = [], 0
    for w in words:
        out.append("".join(allsigns[at:at + len(w)]))
        at += len(w)
    return out


def subst_test(words, L, rng, **kw):
    """Solver and its shuffled-sign null. Returns a dict."""
    plain, key, per = subst_solve(words, L, rng, **kw)
    nplain, _, nper = subst_solve(shuffled_signs(words[:kw.get("max_words", 4000)], rng), L, rng, **kw)
    return {"found": found_share(plain, L.vocab), "null found": found_share(nplain, L.vocab),
            "score": per, "null score": nper, "plain": plain, "key": key}


# ---------------- substitution without spaces, scored by segmentation ----------------

def coverage(text, L, maxlen=14, unk=16.0, long_from=MIN_LEN):
    """Best split of a letter string into shelf words (unigram costs; an unknown letter costs `unk`).
    Returns (share of letters inside known words of `long_from`+ letters, the split words)."""
    n = len(text)
    best = [0.0] + [math.inf] * n
    back = [0] * (n + 1)
    known = [False] * (n + 1)
    wl = L.wlogp
    for i in range(1, n + 1):
        c, b, k = best[i - 1] + unk, i - 1, False
        for ln in range(1, min(maxlen, i) + 1):
            lp = wl.get(text[i - ln:i])
            if lp is not None and best[i - ln] + lp < c:
                c, b, k = best[i - ln] + lp, i - ln, True
        best[i], back[i], known[i] = c, b, k
    out, inside, i = [], 0, n
    while i > 0:
        j = back[i]
        out.append(text[j:i])
        if known[i] and i - j >= long_from:
            inside += i - j
        i = j
    return inside / max(1, n), out[::-1]


def unspaced_solve(stream, L, rng, restarts=4, steps=4000, max_signs=20000):
    """Substitution on the sign stream with spaces removed, letter triples without gaps."""
    stream = stream[:max_signs]
    signs = [s for s, _ in Counter(stream).most_common()]
    sid = {s: i for i, s in enumerate(signs)}
    ids = np.array([sid[s] + 1 for s in stream])
    tri = Counter(zip(ids[:-2], ids[1:-1], ids[2:]))
    keys = np.array(list(tri.keys()), dtype=np.int64)
    cnt = np.array(list(tri.values()), dtype=float)
    a, b, c = keys[:, 0], keys[:, 1], keys[:, 2]
    n, m = len(signs), L.m
    many = n > m

    def score(key):
        kk = np.concatenate([[0], key + 1])
        return float((cnt * L.logp_ng[kk[a], kk[b], kk[c]]).sum())

    key, best = _climb(n, m, score, rng, restarts, steps, many, [i % m for i in range(n)])
    text = "".join(L.letters[key[i - 1]] for i in ids)
    return text, best / cnt.sum()


def unspaced_test(stream, L, rng, sample=6000, **kw):
    text, per = unspaced_solve(stream, L, rng, **kw)
    sh = list(stream[:kw.get("max_signs", 20000)])
    rng.shuffle(sh)
    ntext, nper = unspaced_solve(sh, L, rng, **kw)
    cov, split = coverage(text[:sample], L)
    ncov, _ = coverage(ntext[:sample], L)
    cov6, _ = coverage(text[:sample], L, long_from=6)
    ncov6, _ = coverage(ntext[:sample], L, long_from=6)
    return {"cover": cov, "null cover": ncov, "cover6": cov6, "null cover6": ncov6, "score": per, "null score": nper,
            "text": text, "split": split}


# ---------------- letters shuffled inside words: anagram solver ----------------

def anagram_solve(words, L, rng, restarts=2, steps=2500, max_words=4000):
    words = words[:max_words]
    signs, sid = word_codes(words)
    types = Counter(tuple(sorted(sid[c] for c in w)) for w in words)
    tlist = list(types.items())
    n, m = len(signs), L.m
    many = n > m
    letters = L.letters
    anag = L.anag

    def score(key):
        tot = 0.0
        for t, c in tlist:
            tot += c * math.log1p(anag.get("".join(sorted(letters[key[i]] for i in t)), 0))
        return tot

    key, best = _climb(n, m, score, rng, restarts, steps, many, [i % m for i in range(n)])
    kd = {s: letters[key[sid[s]]] for s in signs}
    sorted_plain = ["".join(sorted(kd[c] for c in w)) for w in words]
    read = [L.anag_best.get(s, s) for s in sorted_plain]
    found = sum(s in anag for s, w in zip(sorted_plain, words) if len(w) >= MIN_LEN) / \
        max(1, sum(len(w) >= MIN_LEN for w in words))
    return read, found


def anagram_test(words, L, rng, **kw):
    read, found = anagram_solve(words, L, rng, **kw)
    _, nfound = anagram_solve(shuffled_signs(words[:kw.get("max_words", 4000)], rng), L, rng, **kw)
    return {"found": found, "null found": nfound, "plain": read}


# ---------------- repeating key (Vigenere) with unknown sign labels ----------------

def vigenere_solve(lines, period, L, rng, restarts=8, steps=3000, max_signs=12000, spaces_count=False, temp=0.5,
                   init=None, stage1_steps=40000):
    """Plain letter = (S[sign] - k[column]) mod m over the language's alphabet in its usual order. S (the unknown
    sign labels) is searched in two stages: (1) simulated annealing on the single-letter fit of every column, each
    column taking its best shift; (2) a short climb on letter triples (gaps counted). For any S the best shift of
    each column is found from single-letter counts. Returns (decoded words, score per triple)."""
    alpha = L.alpha
    m = len(alpha)
    words = flat(lines)
    signs, sid = word_codes(words)
    n = len(signs)
    if n > m:
        return None, -math.inf
    seq, col, pos = [], [], 0
    used = 0
    for w in words:
        if used > max_signs:
            break
        seq.append(-1)
        col.append(0)
        if spaces_count:
            pos += 1
        for ch in w:
            seq.append(sid[ch])
            col.append(pos % period)
            pos += 1
            used += 1
    seq.append(-1)
    col.append(0)
    seq, col = np.array(seq), np.array(col)
    isl = seq >= 0
    lidx = np.array([L.idx[c] for c in alpha])               # alphabet position -> letter index (1..)
    logu_a = L.logu[lidx - 1]                                 # by alphabet position
    cc = np.zeros((period, n))
    np.add.at(cc, (col[isl], seq[isl]), 1)
    shifts = np.arange(m)

    def decode(S):
        # best shift per column by single letters
        pa = (S[None, :, None] - shifts[None, None, :]) % m              # (1, n, m)
        ll = (cc[:, :, None] * logu_a[pa]).sum(axis=1)                    # (period, m)
        k = ll.argmax(axis=1)
        plain = np.zeros(len(seq), dtype=np.int64)
        plain[isl] = lidx[(S[seq[isl]] - k[col[isl]]) % m]
        return plain, k

    def score(S):
        p, _ = decode(S)
        return float(L.logp[p[:-2], p[1:-1], p[2:]].sum())

    # stage 1: single-letter fit of every column (cheap), simulated annealing from random labels
    def uni(S):
        pa = (S[:, None] - shifts[None, :]) % m
        return float((cc @ logu_a[pa]).max(axis=1).sum())

    starts = []
    for r in range(restarts):
        S = np.array(init) if (r == 0 and init is not None) else rng.permutation(m)[:n]
        cur = uni(S)
        for step in range(stage1_steps):
            T = 200.0 * (1 - step / stage1_steps)
            new = S.copy()
            i = rng.integers(n)
            t = rng.integers(m)
            h = np.flatnonzero(new == t)
            if h.size:
                new[h[0]] = new[i]
            new[i] = t
            s = uni(new)
            if s >= cur or (T > 0 and rng.random() < math.exp((s - cur) / T)):
                S, cur = new, s
        starts.append(S.copy())
    # stage 2: letter triples, a short low-temperature climb from EACH stage-1 result; the best is kept
    best_S, best = None, -math.inf
    t0 = temp * len(seq) / 1000.0
    for S in starts:
        cur = score(S)
        if cur > best:
            best_S, best = S.copy(), cur
        for step in range(steps):
            T = t0 * (1 - step / steps)
            new = S.copy()
            i = rng.integers(n)
            t = rng.integers(m)
            h = np.flatnonzero(new == t)
            if h.size:
                new[h[0]] = new[i]
            new[i] = t
            s = score(new)
            if s >= cur or (T > 0 and rng.random() < math.exp((s - cur) / T)):
                S, cur = new, s
            if cur > best:
                best_S, best = S.copy(), cur
    plain, _ = decode(best_S)
    out, cur = [], ""
    for v in plain[1:]:
        if v == 0:
            out.append(cur)
            cur = ""
        else:
            cur += L.letters[v - 1]
    return [w for w in out if w], best / len(seq)


# ---------------- columnar transposition inside each line ----------------

def untranspose(line_signs, w, by_rows=False):
    L_ = len(line_signs)
    if by_rows:                      # w is the number of rows
        w = max(1, math.ceil(L_ / w))
    rows = math.ceil(L_ / w)
    order = [r * w + j for j in range(w) for r in range(rows) if r * w + j < L_]
    plain = [None] * L_
    for k, i in enumerate(order):
        plain[i] = line_signs[k]
    return plain


def columnar_scan(lines, wmax=12):
    seqs = [[ch for w in line for ch in w] for line in by_line(lines)]
    base = bigram_info(seqs)
    out = {}
    for by_rows in (False, True):
        for w in range(2, wmax + 1):
            out[f"{'rows' if by_rows else 'width'} {w}"] = bigram_info([untranspose(s, w, by_rows) for s in seqs]) - base
    best = max(out, key=out.get)
    return {"base bigram info": base, "gains": out, "best": best, "best gain": out[best]}


def apply_columnar(lines, name):
    kind, w = name.split()
    return [[["".join(untranspose([ch for wd in line for ch in wd], int(w), kind == "rows"))] for line in page]
            for page in lines]


# ---------------- language guess ----------------

def lang_guess(words, spaces_meaningful=True, profile_vec=None):
    """Distance from each shelf language: word-length histogram (if spaces are word breaks) plus the sorted
    sign-frequency profile. Both survive a one-for-one substitution. Smaller is nearer."""
    prof = profile(words) if profile_vec is None else profile_vec
    wl = length_hist(words)
    out = {}
    for name in LANGS:
        L = lang(name)
        d = float(np.abs(prof - L.profile).sum())
        if spaces_meaningful:
            d += float(np.abs(wl - L.wlen).sum())
        out[name] = d
    ranked = sorted(out, key=out.get)
    return {"distances": out, "best": ranked[0], "gap to second": out[ranked[1]] - out[ranked[0]]}


def column_profile(lines, period):
    stream = sign_stream(lines)
    profs = [profile(["".join(stream[i::period])]) for i in range(period)]
    return np.mean(profs, axis=0)
