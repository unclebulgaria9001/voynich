"""WORDCODE: could a dictionary-style word code of a real language give this text? FIRST ("explore") half only.

    python -I src/wordcode_run.py B base      # measures, fixed merges (a)(b)(c), controls
    python -I src/wordcode_run.py B greedy 0  # the greedy merge search (d) on the book (1, 2: on controls)
    python -I src/wordcode_run.py A base
    python -I src/wordcode_run.py A greedy

Idea. If every distinct Voynich word stands for exactly one word of a real language (a one-to-one word code), every
statistic that only looks at WHICH words are the same, and in what order, is the same for the coded text and the
plain text. So we measure such "relabelling-proof" statistics on the book and on real texts poured into the book's
own lines, and compare. A many-to-one code (spelling variants of one dictionary word) is the same as MERGING book
words into families first, so we merge in several pre-set ways and measure again.

No word is given a meaning anywhere. Only the explore half of the open leaves is loaded (ideas_common.load_half).
Comparison texts are read from the start (as source_words does for the explore half); a second stretch right after
the first is used too, so the language range shows how much one book varies from stretch to stretch.
"""
import json
import math
import random
import sys
from collections import Counter, defaultdict, deque
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import controls as c
import ideas_common as ic
from loader import ROOT, glyphs
from make_compare_texts import read

RESULTS = ROOT / "results"
SEED = 20261226
PROSE = ["latin_1484_travel", "italian_1350s_chronicle", "german_1464_building", "hebrew_1204_philosophy",
         "finnish_1849_verse"]
LIST = "latin_1753_catalogue"
TIMM = ROOT / "data/timm_schinner/generated_text.txt"

# name, short plain label
MEASURES = [
    ("once", "share of distinct words used once"),
    ("growth", "vocabulary growth exponent"),
    ("repeat", "share of words repeating the word just before"),
    ("line_x", "same word earlier in the line (times a within-page shuffle)"),
    ("above_x", "same word in the line above (times a within-page shuffle)"),
    ("last20_x", "same word in the last 20 words (times a within-page shuffle)"),
    ("mi_in", "neighbour information inside a line (bits, shuffle-corrected)"),
    ("mi_across", "neighbour information across a line break (bits, shuffle-corrected)"),
    ("mi_ratio", "neighbour information across a line break as a share of that inside a line"),
    ("spread", "how evenly words spread over pages (1 = even, lower = bunched)"),
    ("top10", "share of text covered by the top 10 words"),
    ("top50", "share of text covered by the top 50 words"),
    ("top200", "share of text covered by the top 200 words"),
    ("slope", "rank-frequency slope"),
]
KEYS = [k for k, _ in MEASURES]
EXTRA = ["repeat_x", "repeat count", "repeat in line", "repeat if shuffled in page", "mi_in_z", "mi_across_z", "mi_in_raw", "mi_across_raw",
         "line", "above", "last20"]


# ---------- texts ----------

class Text:
    """pages -> lines -> word labels, flattened, with fixed within-page shuffles for the nulls."""

    def __init__(self, pages, shuffles, seed=SEED):
        self.pages = pages
        self.words = [w for p in pages for l in p for w in l]
        self.page_of, self.lines = [], []           # lines: (start, end, previous line index on same page or -1)
        i = 0
        for pi, p in enumerate(pages):
            first = True
            for l in p:
                prev = -1 if first else len(self.lines) - 1
                self.lines.append((i, i + len(l), prev))
                self.page_of += [pi] * len(l)
                i += len(l)
                first = False
        self.n = len(self.words)
        rng = random.Random(seed)
        self.perms = []
        for _ in range(shuffles):
            perm = []
            start = 0
            for p in pages:
                size = sum(map(len, p))
                idx = list(range(start, start + size))
                rng.shuffle(idx)
                perm += idx
                start += size
            self.perms.append(perm)
        self.pairs_in = [(i, i + 1) for s, e, _ in self.lines for i in range(s, e - 1)]
        self.pairs_across = [(self.lines[j][1] - 1, s) for s, e, j in self.lines if j >= 0]
        self.pperm_in = [rng.sample(range(len(self.pairs_in)), len(self.pairs_in)) for _ in range(shuffles)]
        self.pperm_across = [rng.sample(range(len(self.pairs_across)), len(self.pairs_across))
                             for _ in range(shuffles)]
        self.page_sizes = [sum(map(len, p)) for p in pages]


def mi(xs, ys):
    n = len(xs)
    cx, cy, cxy = Counter(xs), Counter(ys), Counter(zip(xs, ys))
    return sum(v / n * math.log2(v * n / (cx[a] * cy[b])) for (a, b), v in cxy.items())


def fit(xs, ys):
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)


def local(t, tok):
    same_line = above = last20 = 0
    above_n = 0
    for s, e, j in t.lines:
        seen = set()
        prev = set(tok[t.lines[j][0]:t.lines[j][1]]) if j >= 0 else None
        for i in range(s, e):
            w = tok[i]
            if w in seen:
                same_line += 1
            seen.add(w)
            if prev is not None:
                above_n += 1
                if w in prev:
                    above += 1
    window, inwin = deque(), Counter()
    last_page = -1
    for i, w in enumerate(tok):
        if t.page_of[i] != last_page:
            window.clear()
            inwin.clear()
            last_page = t.page_of[i]
        if inwin[w]:
            last20 += 1
        window.append(w)
        inwin[w] += 1
        if len(window) > 20:
            inwin[window.popleft()] -= 1
    return same_line / t.n, above / max(above_n, 1), last20 / t.n


def measure(t, tok, shuffles=None):
    """All measures for one labelling `tok` of the text `t` (same length and order as t.words)."""
    k = len(t.perms) if shuffles is None else shuffles
    out = {}
    cnt = Counter(tok)
    types = len(cnt)
    out["types"] = types
    out["once"] = sum(1 for v in cnt.values() if v == 1) / types
    # growth curve
    checks = sorted({int(round(math.exp(math.log(200) + (math.log(t.n) - math.log(200)) * q / 19)))
                     for q in range(20)})
    seen, curve, ci = set(), [], 0
    for i, w in enumerate(tok, 1):
        seen.add(w)
        if ci < len(checks) and i == checks[ci]:
            curve.append((i, len(seen)))
            ci += 1
    out["growth"] = fit([math.log(a) for a, _ in curve], [math.log(b) for _, b in curve])
    freqs = sorted(cnt.values(), reverse=True)
    for top in (10, 50, 200):
        out[f"top{top}"] = sum(freqs[:top]) / t.n
    r = min(300, max(10, types // 2))
    out["slope"] = fit([math.log10(i) for i in range(1, r + 1)], [math.log10(f) for f in freqs[:r]])
    rep = sum(1 for i in range(1, t.n) if tok[i] == tok[i - 1] and t.page_of[i] == t.page_of[i - 1])
    out["repeat"] = rep / (t.n - len(t.pages))
    out["repeat in line"] = sum(1 for a, b in t.pairs_in if tok[a] == tok[b]) / max(len(t.pairs_in), 1)
    out["repeat if shuffled in page"] = sum(
        sum(1 for i in range(1, t.n) if tok[perm[i]] == tok[perm[i - 1]] and t.page_of[i] == t.page_of[i - 1])
        for perm in t.perms[:k]) / k / (t.n - len(t.pages))
    out["repeat_x"] = out["repeat"] / out["repeat if shuffled in page"] if out["repeat if shuffled in page"] else 0
    out["repeat count"] = rep
    obs = local(t, tok)
    nulls = [local(t, [tok[j] for j in perm]) for perm in t.perms[:k]]
    for idx, key in enumerate(("line", "above", "last20")):
        null = sum(x[idx] for x in nulls) / len(nulls)
        out[key] = obs[idx]
        out[key + "_x"] = obs[idx] / null if null else float("nan")
    for key, pairs, perms in (("mi_in", t.pairs_in, t.pperm_in), ("mi_across", t.pairs_across, t.pperm_across)):
        xs = [tok[a] for a, _ in pairs]
        ys = [tok[b] for _, b in pairs]
        raw = mi(xs, ys)
        nulls = [mi(xs, [ys[j] for j in perm]) for perm in perms[:k]]
        null = sum(nulls) / k
        sd = (sum((x - null) ** 2 for x in nulls) / max(k - 1, 1)) ** 0.5
        out[key] = raw - null
        out[key + "_z"] = (raw - null) / sd if sd else float("nan")
        out[key + "_raw"] = raw
    # spread over pages: observed pages a word is on / expected if its copies fell at random (words seen 10+ times)
    on_pages = defaultdict(set)
    for i, w in enumerate(tok):
        on_pages[w].add(t.page_of[i])
    shares = [s / t.n for s in t.page_sizes]
    ratios = []
    for w, n in cnt.items():
        if n >= 10:
            exp = sum(1 - (1 - s) ** n for s in shares)
            ratios.append(len(on_pages[w]) / exp)
    ratios.sort()
    out["mi_ratio"] = out["mi_across"] / out["mi_in"] if out["mi_in"] > 0 else float("nan")
    out["spread"] = ratios[len(ratios) // 2] if ratios else float("nan")
    return out


# ---------- sources ----------

def book(language):
    pages = ic.load_half("explore")
    return ic.book_lines(pages, language)


def poured(words, shape):
    return c.pour(words, shape)


def timm_words():
    return [w for l in TIMM.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")
            for w in l.split()]


def relabel(pages, mapping):
    return [[[mapping[w] for w in l] for l in p] for p in pages]


# ---------- merges (each maps a word to a family label) ----------

def sw_all(g):
    """The four two-way spelling choices of pagetail_run.py, each folded to one side."""
    g = list(g)
    # -ain / -aiin: aiin (not iiin) -> ain
    if g[-4:] == ["a", "i", "i", "n"] and (len(g) < 5 or g[-5] != "i"):
        g = g[:-4] + ["a", "i", "n"]
    # one e / two e before a final y or dy: two -> one
    for end in (["d", "y"], ["y"]):
        if g[-len(end):] == end:
            body = g[:-len(end)]
            k = 0
            while k < len(body) and body[-1 - k] == "e":
                k += 1
            if k == 2:
                g = body[:-1] + end
            break
    # k / t and ch / sh: the first one of the pair -> its first member
    for a, b in (("k", "t"), ("ch", "sh")):
        for i, x in enumerate(g):
            if x in (a, b):
                g[i] = a
                break
    return tuple(g)


FIRSTS = {"q", "o", "y", "d", "s", "k", "t", "p", "f"}
ENDS = [("a", "i", "i", "n"), ("a", "i", "n"), ("d", "y"), ("o", "l"), ("o", "r"), ("a", "l"), ("a", "r"), ("y",)]


def stem(g, first=True, end=True):
    g = tuple(g)
    if first and len(g) > 1 and g[0] in FIRSTS:
        g = g[1:]
    if end:
        for e in ENDS:
            if len(g) >= len(e) and g[-len(e):] == e:
                g = g[:-len(e)]
                break
    return g if g else ("(empty)",)


def one_apart_edges(forms):
    """Pairs of distinct word forms (tuples of signs) one sign apart: one sign changed, added or dropped."""
    index = defaultdict(list)
    fs = set(forms)
    edges = set()
    for f in fs:
        for i in range(len(f)):
            index[(f[:i] + ("*",) + f[i + 1:])].append(f)
            d = f[:i] + f[i + 1:]
            if d in fs:
                edges.add(tuple(sorted((f, d))))
    for group in index.values():
        for a in range(len(group)):
            for b in range(a + 1, len(group)):
                edges.add(tuple(sorted((group[a], group[b]))))
    return edges


def components(nodes, edges):
    parent = {x: x for x in nodes}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for a, b in edges:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb
    return {x: find(x) for x in nodes}


def splitter(eva):
    return (lambda w: tuple(glyphs(w))) if eva else (lambda w: tuple(w))


def fixed_merges(words, eva, often=5):
    """name -> {word: family}. Voynich-specific ones (a, c) only for EVA texts."""
    sp = splitter(eva)
    cnt = Counter(words)
    forms = {w: sp(w) for w in cnt}
    out = {}
    if eva:
        out["(a) four spelling choices"] = {w: sw_all(f) for w, f in forms.items()}
    edges = one_apart_edges(forms.values())
    comp = components(set(forms.values()), edges)
    out["(b) one sign apart, all words"] = {w: comp[f] for w, f in forms.items()}
    freq_form = Counter()
    for w, n in cnt.items():
        freq_form[forms[w]] += n
    strict = {(a, b) for a, b in edges if freq_form[a] >= often and freq_form[b] >= often}
    comp2 = components(set(forms.values()), strict)
    out[f"(b) one sign apart, both seen {often}+ times"] = {w: comp2[f] for w, f in forms.items()}
    if eva:
        out["(c) strip first sign"] = {w: stem(f, True, False) for w, f in forms.items()}
        out["(c) strip ending"] = {w: stem(f, False, True) for w, f in forms.items()}
        out["(c) strip first sign and ending"] = {w: stem(f, True, True) for w, f in forms.items()}
        out["(a)+(c) choices folded, then both stripped"] = {w: stem(sw_all(f), True, True)
                                                             for w, f in forms.items()}
    return out


# ---------- language range and scoring ----------

def lang_range(rows):
    rng = {}
    for k in KEYS:
        vals = [r[k] for r in rows]
        rng[k] = (min(vals), max(vals))
    return rng


def inside(value, rng):
    return {k: rng[k][0] <= value[k] <= rng[k][1] for k in KEYS}


def badness(value, rng):
    total = 0.0
    for k in KEYS:
        lo, hi = rng[k]
        width = max(hi - lo, 1e-9)
        v = value[k]
        if v != v:
            total += 5
        elif v < lo:
            total += (lo - v) / width
        elif v > hi:
            total += (v - hi) / width
    return total


def summarise(value, rng):
    ins = inside(value, rng)
    row = {k: value[k] for k in ["types"] + KEYS + EXTRA}
    row["inside"] = sum(ins.values())
    row["outside"] = [k for k in KEYS if not ins[k]]
    row["badness"] = badness(value, rng)
    return row


# ---------- the runs ----------

def setup(language, shuffles):
    b = book(language)
    shape = c.shape_of(b)
    size = sum(map(sum, shape))
    texts = {}
    for name in PROSE + [LIST]:
        words = read(name)
        for part in (0, 1):
            chunk = words[part * size:(part + 1) * size]
            if len(chunk) == size:
                texts[f"{name} #{part + 1}"] = poured(chunk, shape)
    return b, shape, size, texts


def base(language):
    shuffles = 20
    b, shape, size, texts = setup(language, shuffles)
    rows = {}
    for name, pages in texts.items():
        t = Text(pages, shuffles)
        rows[name] = measure(t, t.words)
        print(f"  {name:32} types {rows[name]['types']}", flush=True)
    rng = lang_range([v for k, v in rows.items() if not k.startswith(LIST)])
    rng_all = lang_range(list(rows.values()))
    out = {"pages": language, "words": size, "lines": sum(map(len, shape)), "page count": len(shape),
           "measures": dict(MEASURES), "language range (5 prose texts, 2 stretches each)": rng,
           "range including the catalogue": rng_all,
           "texts": {k: summarise(v, rng) for k, v in rows.items()}}
    tb = Text(b, shuffles)
    vb = measure(tb, tb.words)
    out["book"] = summarise(vb, rng)
    out["book inside, per measure"] = inside(vb, rng)
    out["book inside range incl. catalogue"] = sum(inside(vb, rng_all).values())
    print("book", out["book"]["inside"], "of", len(KEYS), "inside; outside:", out["book"]["outside"], flush=True)
    # fixed merges on the book
    out["merges on the book"] = {}
    for mname, mp in fixed_merges(tb.words, True).items():
        v = measure(tb, [mp[w] for w in tb.words])
        row = summarise(v, rng)
        row["moved inside"] = [k for k in KEYS if k in out["book"]["outside"] and k not in row["outside"]]
        row["moved outside"] = [k for k in KEYS if k not in out["book"]["outside"] and k in row["outside"]]
        out["merges on the book"][mname] = row
        print(f"  {mname:44} types {row['types']:5} inside {row['inside']} badness {row['badness']:.1f}",
              flush=True)
    # controls
    rnd = random.Random(SEED)
    latin = texts["latin_1484_travel #1"]
    tl = Text(latin, shuffles)
    vl = measure(tl, tl.words)
    ctrl = {"Latin as it is": summarise(vl, rng)}
    # (i) one-to-one made-up words
    made, used = {}, set()
    for w in sorted(set(tl.words)):
        while True:
            x = c.invent_word(rnd) + str(rnd.randrange(10 ** 6))
            if x not in used:
                used.add(x)
                made[w] = x
                break
    vi = measure(tl, [made[w] for w in tl.words])
    ctrl["(i) Latin, each word swapped one-to-one for a made-up word"] = summarise(vi, rng)
    ctrl["(i) largest change in any measure"] = max(abs(vi[k] - vl[k]) for k in KEYS + ["types"])
    # (ii) 2 to 5 spelling variants a word: the word itself plus one-letter changes, never clashing
    letters = sorted({ch for w in tl.words for ch in w})
    vocab = set(tl.words)
    variants, back = {}, {}
    for w in sorted(vocab):
        vs = [w]
        k = rnd.randint(2, 5)
        tries = 0
        while len(vs) < k and tries < 200:
            tries += 1
            at = rnd.randrange(len(w) + 1)
            if rnd.random() < 0.5 and at < len(w):
                x = w[:at] + rnd.choice(letters) + w[at + 1:]
            else:
                x = w[:at] + rnd.choice(letters) + w[at:]
            if x not in vocab and x not in back and x not in vs:
                vs.append(x)
        variants[w] = vs
        for x in vs:
            back[x] = w
    spelt = [rnd.choice(variants[w]) for w in tl.words]
    vii = measure(tl, spelt)
    ctrl["(ii) Latin with 2-5 spelling variants a word"] = summarise(vii, rng)
    ctrl["(ii) ... merged back with the true key"] = summarise(measure(tl, [back[x] for x in spelt]), rng)
    for mname, mp in fixed_merges(spelt, False).items():
        ctrl[f"(ii) ... merged blind: {mname}"] = summarise(measure(tl, [mp[x] for x in spelt]), rng)
    for mname, mp in fixed_merges(tl.words, False).items():
        ctrl[f"Latin as it is, merged blind: {mname}"] = summarise(measure(tl, [mp[x] for x in tl.words]), rng)
    # (iii) no-message texts
    tw = timm_words()
    if len(tw) >= size:
        tt = Text(poured(tw[:size], shape), shuffles)
        ctrl["(iii) Timm-Schinner copy-and-change sample"] = summarise(measure(tt, tt.words), rng)
        for mname, mp in fixed_merges(tt.words, True).items():
            ctrl[f"(iii) Timm-Schinner, merged: {mname}"] = summarise(measure(tt, [mp[x] for x in tt.words]), rng)
    ts = Text(c.shuffle_all(latin, SEED), shuffles)
    ctrl["(iii) Latin with every word shuffled"] = summarise(measure(ts, ts.words), rng)
    out["controls"] = ctrl
    for k, v in ctrl.items():
        if isinstance(v, dict):
            print(f"  {k:70} types {v['types']:5} inside {v['inside']} badness {v['badness']:.1f}", flush=True)
    path = RESULTS / f"wordcode_explore_{language}.json"
    ic.save_json(path, out)
    print("saved", path)


# ---------- (d) greedy merge search ----------

def ops_for(signs, eva):
    ops = []
    for i, a in enumerate(signs):
        for b2 in signs[i + 1:]:
            ops.append((f"{b2} -> {a} everywhere", lambda g, a=a, b2=b2: tuple(a if x == b2 else x for x in g)))
    for a in signs:
        ops.append((f"drop {a} everywhere", lambda g, a=a: tuple(x for x in g if x != a) or ("(empty)",)))
        ops.append((f"drop a first {a}", lambda g, a=a: g[1:] if len(g) > 1 and g[0] == a else g))
        ops.append((f"drop a last {a}", lambda g, a=a: g[:-1] if len(g) > 1 and g[-1] == a else g))
    if eva:
        ops.append(("fold the four spelling choices", sw_all))
        ops.append(("strip first sign (short list)", lambda g: stem(g, True, False)))
        ops.append(("strip ending (short list)", lambda g: stem(g, False, True)))
    return ops


TOL = 0.5      # a step is taken if the total distance stays within half a range-width of where it started


def greedy(t, eva, rng, budget, shuffles, closest=False):
    sp = splitter(eva)
    types = sorted(set(t.words))
    form = {w: sp(w) for w in types}
    sign_count = Counter()
    for w in t.words:
        sign_count.update(form[w])
    signs = [s for s, n in sign_count.most_common() if n >= 50][:22]
    ops = ops_for(signs, eva)

    def score(fm):
        v = measure(t, [fm[w] for w in t.words], shuffles)
        return badness(v, rng), v
    current = dict(form)
    b0, v0 = score(current)
    steps = [{"step": 0, "op": "none", "types": v0["types"], "badness": b0, "inside": sum(inside(v0, rng).values())}]
    print(f"    start types {v0['types']} badness {b0:.2f}", flush=True)
    low = None
    for step in range(1, budget + 1):
        best = None
        for name, op in ops:
            new = {w: op(f) for w, f in current.items()}
            if len(set(new.values())) == len(set(current.values())):
                continue
            bb, vv = score(new)
            if step == 1 and (low is None or bb < low[0]):
                low = (bb, name, vv["types"], sum(inside(vv, rng).values()))
            if closest:
                if bb < steps[-1]["badness"] - 1e-6 and (best is None or bb < best[0]):
                    best = (bb, name, new, vv)
                continue
            if bb > b0 + TOL:
                continue
            if best is None or (vv["types"], bb) < (best[3]["types"], best[0]):
                best = (bb, name, new, vv)
        if best is None:
            print("    every merge rule now moves it further from language than the tolerance; stop", flush=True)
            break
        bb, name, current, vv = best
        steps.append({"step": step, "op": name, "types": vv["types"], "badness": bb,
                      "inside": sum(inside(vv, rng).values())})
        print(f"    {step:2} {name:34} types {vv['types']:5} badness {bb:.2f} inside {steps[-1]['inside']}",
              flush=True)
    final = measure(t, [current[w] for w in t.words], len(t.perms))
    return {"steps": steps, "final (full shuffles)": summarise(final, rng),
            "rule": "each step takes the merge rule that brings it closest to the language range; it stops when "
                    "none brings it closer" if closest else f"each step takes, among the merge rules that keep the total distance from the language range "
                    f"within {TOL} of the starting distance, the one leaving the fewest distinct words",
            "lowest distance any single first rule reached": low}


def ruled(pages):
    """Control (ii) for the search: each word, each time it is written, flips three two-way spelling choices at
    random (every u to U, every i to I, every e to E: new signs, so no clash with real words)."""
    rnd = random.Random(SEED + 7)

    def spell(w):
        for a, b in (("u", "U"), ("i", "I"), ("e", "E")):
            if a in w and rnd.random() < 0.5:
                w = w.replace(a, b)
        return w
    return [[[spell(w) for w in l] for l in p] for p in pages]


def run_greedy(language, only):
    budget, quick = 20, 2
    path = RESULTS / f"wordcode_explore_{language}.json"
    out = json.loads(path.read_text(encoding="utf-8"))
    rng = {k: tuple(v) for k, v in out["language range (5 prose texts, 2 stretches each)"].items()}
    b, shape, size, texts = setup(language, 20)
    res = {"budget (merge rules)": budget, "shuffles while searching": quick}
    jobs = [("the book", b, True)]
    if language == "B":
        jobs.append(("(iii) Timm-Schinner sample", poured(timm_words()[:size], shape), True))
        latin = texts["latin_1484_travel #1"]
        jobs.append(("(iii) Latin with every word shuffled", c.shuffle_all(latin, SEED), False))
        jobs.append(("(ii) Latin with rule-like spelling variants (search for the closest)", ruled(latin), False))
    res = out.get("greedy", res)
    for name, pages, eva in jobs[only:only + 1]:
        print(name, flush=True)
        t = Text(pages, 20)
        res[name] = greedy(t, eva, rng, budget, quick, closest=name.startswith("(ii)"))
        out["greedy"] = res
        ic.save_json(path, out)
    print("saved", path)


if __name__ == "__main__":
    lang, what = sys.argv[1], sys.argv[2]
    if what == "base":
        base(lang)
    else:
        run_greedy(lang, int(sys.argv[3]) if len(sys.argv) > 3 else 0)
