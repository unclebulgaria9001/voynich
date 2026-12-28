"""RETURNS test: made-up and real texts laid on the manuscript's layout. Never computes the statistic.

Every maker returns a list of pages (each a list of words) with exactly the word totals of the given layout pages.

Texts WITH a message (real books from data/compare/, credited by file name in RETURNS-PLAN.draft.md):
  book(name, n, cut)          the book's words, from a fixed start (cut 0 after the first 5%, cut 1 from the middle),
                              poured onto the layout in order
  substitute(pages, seed)     the same, each letter swapped for another sign, always the same one (keeps words)
  homophonic(pages, seed)     each letter written as one of up to three sign groups, picked at random each time with
                              odds 0.7 / 0.2 / 0.1 (the random-group style of src/attacks/group_dict_hard_maker.py);
                              the same word is then spelled many ways
Texts with NO message:
  selfcopy(seed)              copy-and-change after Timm and Schinner (controls.self_copy, the project's version)
  timm()                      the published copy-and-change sample, data/timm_schinner/generated_text.txt (only
                              10,900 words: used for the smaller sub-samples only)
  linemaker(seed)             the project's line maker, version 5 full (line5_make.py), word stock and page settings
                              learned from the open Currier B pages; it has no message
  outside(kind, cut)          data/outside/karolrybak_voynichese/corpus/voynich-like-markov.txt or -volvelle.txt,
                              a different stretch of 200,000 words for each cut
  freqmatch(seed)             each word drawn on its own from the manuscript's word counts (no order at all)
  drift(seed)                 the same counts, but each word's rate wanders slowly along the book (a random walk on
                              the log scale, total spread SIGMA_DRIFT), no topics
Spelling habits, planted sheet by sheet:
  plant_eva(pages, sheets, strength, seed)    the manuscript's four choices (-ain/-aiin, e/ee, k/t, ch/sh) set word by
                              word with a rate that belongs to the folded sheet (two leaves of a sheet share it), drifts
                              slowly from sheet to sheet, and has a little page-to-page wobble. Strength 1 = the page
                              spread reported in results/pagetail.json for Currier B, after taking off what chance gives.
  plant_generic(...)          the same idea for other alphabets: four common letters, each written in a variant form
                              (its capital) at the sheet's rate. The merge is "capital back to small letter".
Planted returns:
  plant_returns(pages, sheets, share, seed)   a share of the uncommon words have all their uses moved (by swapping
                              places with other words) into two clumps on different sheets, far apart.
"""
import json
import random
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import numpy as np  # noqa: E402

from loader import ROOT, glyphs  # noqa: E402

LAYOUT = ROOT / "results" / "returns" / "layout.json"
COUNTS = ROOT / "results" / "returns" / "wordcounts.json"
SIGMA_DRIFT = 1.0

# Currier B, results/pagetail.json: (overall share of second form, page sd, sd expected from chance)
HABIT = {"-ain / -aiin": (0.628, 0.203, 0.079), "one e / two e": (0.36, 0.120, 0.077),
         "k / t": (0.332, 0.103, 0.060), "ch / sh": (0.32, 0.123, 0.060)}


def layout():
    d = json.loads(LAYOUT.read_text(encoding="utf-8"))
    return d["pages"], d["sheets"]


def sizes(pages_meta):
    return [sum(p["line_lengths"]) for p in pages_meta]


def pour(words, page_sizes):
    out, at = [], 0
    for s in page_sizes:
        out.append(list(words[at:at + s]))
        at += s
    if at > len(words):
        raise ValueError("text too short for the layout")
    return out


# ------------------------------------------------------------------------------------------ real books
def book_words(name):
    raw = (ROOT / "data/compare" / name).read_text(encoding="utf-8").lower()
    raw = unicodedata.normalize("NFC", raw)
    return re.findall(r"[^\W\d_]+", raw)


def book(name, page_sizes, cut=0):
    w = book_words(name)
    n = sum(page_sizes)
    if cut == 0:
        start = int(0.05 * len(w)) if len(w) - int(0.05 * len(w)) >= n else max(0, len(w) - n)
    else:
        start = len(w) // 2
        if len(w) - start < n:
            raise ValueError("book too short for a second cut")
    return pour(w[start:start + n], page_sizes)


def substitute(pages, seed):
    rng = random.Random(seed)
    letters = sorted({c for p in pages for w in p for c in w})
    signs = [chr(0x4E00 + i) for i in range(len(letters))]
    rng.shuffle(signs)
    key = dict(zip(letters, signs))
    return [["".join(key[c] for c in w) for w in p] for p in pages]


def homophonic(pages, seed):
    rng = random.Random(seed)
    letters = sorted({c for p in pages for w in p for c in w})
    pool = [chr(0x3040 + i) for i in range(40)]
    key, used = {}, set()
    for c in letters:
        groups = []
        for _ in range(3):
            while True:
                g = "".join(rng.choice(pool) for _ in range(rng.choice((1, 2, 2, 3))))
                if g not in used:
                    used.add(g)
                    groups.append(g)
                    break
        key[c] = groups
    return [["".join(rng.choices(key[c], (0.7, 0.2, 0.1))[0] for c in w) for w in p] for p in pages]


# ------------------------------------------------------------------------------------------ no message
def shape_of(pages_meta):
    return [p["line_lengths"] for p in pages_meta]


def selfcopy(pages_meta, seed):
    import controls
    made = controls.self_copy(shape_of(pages_meta), seed)
    return [[w for line in page for w in line] for page in made]


def timm(page_sizes):
    text = (ROOT / "data/timm_schinner/generated_text.txt").read_text(encoding="utf-8")
    words = [w for l in text.splitlines() if l.strip() and not l.startswith("#") for w in l.split()]
    return pour(words, page_sizes)


_LM = {}


def linemaker(pages_meta, seed):
    import line5_make as v5
    from loader import load
    if "L" not in _LM:
        real = [p for p in load() if p.language == "B" and any(l.kind[0] == "P" and l.words for l in p.lines)]
        counts = json.loads((ROOT / "results" / "line5_counts_B_explore.json").read_text(encoding="utf-8"))
        _LM["L"] = v5.learn(real, counts)
    shape = [[(i == 0, n) for i, n in enumerate(p["line_lengths"])] for p in pages_meta]
    made = v5.make(v5.VARIANTS["v5_full"], _LM["L"], shape, seed=seed)
    out = []
    for page in made:
        ws = []
        for line in page:
            items = line[1] if isinstance(line, tuple) else line
            for w in items:
                ws.append("".join(w) if isinstance(w, tuple) else w)
        out.append(ws)
    return out


def outside(kind, page_sizes, cut):
    name = {"markov": "voynich-like-markov.txt", "volvelle": "voynich-like-volvelle.txt"}[kind]
    path = ROOT / "data/outside/karolrybak_voynichese/corpus" / name
    words = path.read_text(encoding="utf-8").split()
    n = sum(page_sizes)
    start = cut * n
    return pour(words[start:start + n], page_sizes)


def _vocab():
    c = json.loads(COUNTS.read_text(encoding="utf-8"))["all"]
    words = list(c)
    p = np.array([c[w] for w in words], dtype=float)
    return words, p / p.sum()


def freqmatch(page_sizes, seed):
    words, p = _vocab()
    rng = np.random.default_rng(seed)
    draw = rng.choice(len(words), size=sum(page_sizes), p=p)
    return pour([words[i] for i in draw], page_sizes)


def drift(page_sizes, seed, sigma=SIGMA_DRIFT, knots=40):
    words, p = _vocab()
    rng = np.random.default_rng(seed)
    V = len(words)
    steps = rng.normal(0, sigma / np.sqrt(knots), size=(knots, V))
    walk = np.cumsum(steps, axis=0)
    walk -= walk.mean(axis=0)
    out = []
    P = len(page_sizes)
    for i, s in enumerate(page_sizes):
        k = min(knots - 1, int(i / P * knots))
        q = p * np.exp(walk[k])
        q /= q.sum()
        out.append([words[j] for j in rng.choice(V, size=s, p=q)])
    return out


# ---------------------------------------------------------------------------------- spelling habits
def _sheet_rates(sheets_order, page_sheets, strength, rng, base, sd, rho=0.5, page_wobble=0.3):
    """Rate per page: sheet value (AR(1) along sheet order) plus a small page wobble."""
    S = len(sheets_order)
    z = np.zeros(S)
    z[0] = rng.normal()
    for s in range(1, S):
        z[s] = rho * z[s - 1] + np.sqrt(1 - rho ** 2) * rng.normal()
    idx = {s: k for k, s in enumerate(sheets_order)}
    rates = []
    for sh in page_sheets:
        r = base + strength * sd * (z[idx[sh]] + page_wobble * rng.normal())
        rates.append(min(0.97, max(0.03, r)))
    return rates


def plant_eva(pages, page_sheets, strength, seed):
    if strength == 0:
        return pages
    import pagetail_run as pt
    from line_make import set_switch
    rng = np.random.default_rng(seed)
    order = list(dict.fromkeys(sorted(set(page_sheets), key=lambda s: (int(s[1:3]), int(s[4:])))))
    rates = {}
    for name, (base, sd, chance) in HABIT.items():
        rates[name] = _sheet_rates(order, page_sheets, strength, rng, base, np.sqrt(sd ** 2 - chance ** 2))
    out = []
    for pi, page in enumerate(pages):
        new = []
        for w in page:
            g = tuple(glyphs(w))
            for name, fn in pt.SWITCHES.items():
                if fn(g) is not None:
                    g = set_switch(name, g, int(rng.random() < rates[name][pi]))
            new.append("".join(g))
        out.append(new)
    return out


def generic_letters(pages):
    c = Counter(ch for p in pages for w in p for ch in w)
    ranked = [ch for ch, _ in c.most_common() if ch.upper() != ch]
    return [ranked[k] for k in (1, 3, 5, 7) if k < len(ranked)]


def plant_generic(pages, page_sheets, strength, seed):
    """Returns (pages, merge map)."""
    letters = generic_letters(pages)
    merge = {ch.upper(): ch for ch in letters}
    if strength == 0:
        return pages, merge
    rng = np.random.default_rng(seed)
    order = list(dict.fromkeys(sorted(set(page_sheets), key=lambda s: (int(s[1:3]), int(s[4:])))))
    sds = [np.sqrt(sd ** 2 - ch ** 2) for _, sd, ch in HABIT.values()]
    rates = {ch: _sheet_rates(order, page_sheets, strength, rng, 0.35, sds[k]) for k, ch in enumerate(letters)}
    out = []
    for pi, page in enumerate(pages):
        new = []
        for w in page:
            for ch in letters:
                at = w.find(ch)
                if at >= 0 and rng.random() < rates[ch][pi]:
                    w = w[:at] + ch.upper() + w[at + 1:]
            new.append(w)
        out.append(new)
    return out, merge


# ---------------------------------------------------------------------------------- planted returns
def plant_returns(pages, page_sheets, share, seed, G=10, width=2, low=5, high=30):
    """Move a share of uncommon words into two far-apart clumps on different sheets. Word counts are kept."""
    rng = random.Random(seed)
    flat = [(p, k) for p, page in enumerate(pages) for k in range(len(page))]
    pages = [list(p) for p in pages]
    c = Counter(w for p in pages for w in p)
    unc = [w for w, n in c.items() if low <= n <= high]
    chosen = set(rng.sample(unc, int(round(share * len(unc))))) if unc else set()
    P = len(pages)
    slots_by_page = [[(p, k) for k in range(len(pages[p]))] for p in range(P)]
    taken = set()
    for w in sorted(chosen):
        locs = [(p, k) for (p, k) in flat if pages[p][k] == w]
        for _try in range(50):
            h1 = rng.randrange(P)
            h2 = rng.randrange(P)
            if abs(h1 - h2) < G + 2 * width + 2:
                continue
            s1 = {page_sheets[q] for q in range(max(0, h1 - width), min(P, h1 + width + 1))}
            s2 = {page_sheets[q] for q in range(max(0, h2 - width), min(P, h2 + width + 1))}
            if s1 & s2:
                continue
            break
        else:
            continue
        n = len(locs)
        n1 = (n + 1) // 2
        targets = []
        for h, m in ((h1, n1), (h2, n - n1)):
            pool = [s for q in range(max(0, h - width), min(P, h + width + 1)) for s in slots_by_page[q]
                    if s not in taken and pages[s[0]][s[1]] not in chosen]
            rng.shuffle(pool)
            targets += pool[:m]
        if len(targets) < n:
            continue
        for (p, k), (tp, tk) in zip(locs, targets):
            pages[p][k], pages[tp][tk] = pages[tp][tk], pages[p][k]
            taken.add((tp, tk))
    return pages
