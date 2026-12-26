"""NEIGHREP: which kinds of text give both the book's neighbour-repeat ratio and its raw rate?
FIRST ("explore") HALF ONLY, Currier B layout. The plan is NEIGHREP-PLAN.md and results/neighrep_plan.json.

The measures are copied from src/favourites_run.py (order_measures, B1_repeat_prev and F2_near_adjacent) and use its
Text class, so words, line adjacency and one-sign look-alikes are found exactly as in FAVOURITES.md. The shuffle is
favourites_run.within_page: each page's words put in random order on the same page's places.

Only favourites_run.book_pages("B") is used for the book, which calls numbers_run.load_half("explore") and so
loader.load() (held-back leaves left out). The second half is never touched. Nothing is decoded.
"""
import json
import random
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import controls as c
import favourites_run as fr
from loader import ROOT, glyphs
from make_compare_texts import read

RESULTS = ROOT / "results"
SEED = 20261226
SHUFFLES = 200                  # per comparison sample, as FAVOURITES.md used for its comparison texts
LANGS = ["latin_1484_travel", "italian_1350s_chronicle", "german_1464_building", "hebrew_1204_philosophy"]
VOWELS = set("aeiouyàèéìòùäöüáíóúâêîôû")


# ---------------------------------------------------------------- measures (copied from favourites_run)

def measures(t, tok):
    """B1 (exact repeat of the word just before, inside a line) and F2 (one sign apart), as in order_measures."""
    rep = (tok[1:] == tok[:-1]) & t.adj
    code = tok[:-1] * t.V + tok[1:]
    near = np.isin(code, t.near_codes) & t.adj
    a = t.adj.sum()
    return rep.sum() / a, near.sum() / a, rep, near


def score(t, n_shuffles, seed):
    """Observed rates and their within-page-shuffle means; ratios as in favourites_run.stat (obs / null mean)."""
    rng = np.random.default_rng(seed)
    r, f, rep, near = measures(t, t.tok)
    sr, sf = np.zeros(n_shuffles), np.zeros(n_shuffles)
    for d in range(n_shuffles):
        sr[d], sf[d], _, _ = measures(t, fr.within_page(t, rng))
    return {"raw_rate": float(r), "shuffle_rate": float(sr.mean()), "ratio": float(r / sr.mean()) if sr.mean() else None,
            "near_rate": float(f), "near_shuffle_rate": float(sf.mean()),
            "near_ratio": float(f / sf.mean()) if sf.mean() else None,
            "repeats": int(rep.sum()), "pairs": int(t.adj.sum()), "distinct_words": int(t.V)}


# ---------------------------------------------------------------- book layout

def book_meta():
    return fr.book_pages("B")


def shape_of(meta):
    return [[len(l) for l in m["lines"]] for m in meta]


def to_text(pages, meta, signs=list):
    return fr.Text(fr.inherit(pages, meta), signs)


def pour_tokens(tokens, meta):
    shape = shape_of(meta)
    size = sum(map(sum, shape))
    if len(tokens) < size:
        raise ValueError(f"only {len(tokens)} tokens for {size} places")
    return c.pour(tokens[:size], shape)


# ---------------------------------------------------------------- sources

def chunk(words, size, source, i):
    start = random.Random(f"neighrep|{SEED}|{source}|{i}").randrange(0, len(words) - size + 1)
    return words[start:start + size]


def syllables(w):
    """Simple vowel rule: one nucleus per run of vowels; one consonant between nuclei goes right, two or more split
    after the first. A word with no vowel is one syllable."""
    nuc = [k for k, ch in enumerate(w) if ch in VOWELS]
    if not nuc:
        return [w]
    runs = []
    for k in nuc:
        if runs and k == runs[-1][1] + 1:
            runs[-1][1] = k
        else:
            runs.append([k, k])
    cuts = []
    for (a0, a1), (b0, b1) in zip(runs, runs[1:]):
        gap = b0 - a1 - 1
        cuts.append(a1 + 1 if gap <= 1 else a1 + 2)
    out, prev = [], 0
    for k in cuts:
        out.append(w[prev:k]); prev = k
    out.append(w[prev:])
    return [s for s in out if s]


def verbose_tokens(words, cut, rng):
    """Each plaintext letter becomes a fixed group of 1 to 3 signs (controls.verbose_key). Word breaks: every `cut`
    plaintext letters, running across plaintext word breaks, or at plaintext syllables (cut == 'syl')."""
    letters = sorted(set("".join(words)))
    key = c.verbose_key(letters, rng)
    enc = lambda s: "".join(key[ch][0] for ch in s)
    if cut == "syl":
        return [enc(s) for w in words for s in syllables(w)]
    stream = "".join(words)
    return [enc(stream[j:j + cut]) for j in range(0, len(stream) - cut + 1, cut)]


def code_words(n, rng):
    alpha = "abcdefghijklmnop"
    out = set()
    while len(out) < n:
        out.add("".join(rng.choice(alpha) for _ in range(rng.randint(4, 6))))
    out = sorted(out)
    rng.shuffle(out)
    return out


def codebook_tokens(words, variant, rng):
    from collections import Counter
    freq = Counter(words)
    order = sorted(freq, key=lambda w: (-freq[w], w))
    if variant == "one_to_one_top300":
        top = order[:300]
        cw = code_words(len(top), rng)
        m = dict(zip(top, cw))
    elif variant == "many_to_one_top100_to_10":
        top = order[:100]
        rng.shuffle(top)
        cw = code_words(10, rng)
        m = {w: cw[j % 10] for j, w in enumerate(top)}
    else:
        raise ValueError(variant)
    return [m.get(w, w) for w in words]


LATIN_ENDINGS = sorted(["ibus", "orum", "arum", "ium", "ius", "ent", "unt", "ant", "is", "us", "um", "am", "em",
                        "os", "as", "es", "ae", "a", "e", "i", "o"], key=len, reverse=True)


def cut_ending(w):
    for e in LATIN_ENDINGS:
        if w.endswith(e) and len(w) - len(e) >= 3:
            return w[:-len(e)]
    return w


def substitution_tokens(words, rng):
    letters = sorted(set("".join(words)))
    perm = letters[:]
    rng.shuffle(perm)
    m = dict(zip(letters, perm))
    return ["".join(m[ch] for ch in w) for w in words]


def doubled_tokens(words, rate, rng):
    out = []
    for w in words:
        out.append(w)
        if rng.random() < rate:
            out.append(w)
    return out


class Chain:
    """Letter chain of a given order, spaces included, trained on the training part of a text."""

    def __init__(self, words, order):
        text = " " + " ".join(words) + " "
        self.k = order
        nxt = {}
        for j in range(len(text) - order):
            nxt.setdefault(text[j:j + order], []).append(text[j + order])
        self.nxt = {k: "".join(v) for k, v in nxt.items()}
        self.text = text

    def words(self, n, rng):
        j = rng.randrange(len(self.text) - self.k)
        while self.text[j] != " ":
            j += 1
        ctx = self.text[j:j + self.k]
        out, cur = [], []
        while len(out) < n:
            choices = self.nxt.get(ctx)
            if not choices:
                ctx = " " + rng.choice(list(self.nxt))[1:]
                continue
            ch = rng.choice(choices)
            if ch == " ":
                if cur:
                    out.append("".join(cur)); cur = []
            else:
                cur.append(ch)
            ctx = ctx[1:] + ch
        return out


def chants():
    """Latin words of each GregoBase chant (gabc text with the music in brackets removed), with its office part.
    Duplicate texts are kept once."""
    out, seen = [], set()
    for f in sorted((ROOT / "data/music/gregobase/raw/gabc").glob("*.gabc")):
        raw = f.read_text(encoding="utf-8", errors="replace")
        head, _, body = raw.partition("%%")
        m = re.search(r"office-part:([^;]*);", head)
        part = m.group(1).strip() if m else ""
        body = re.sub(r"\([^)]*\)", "", body)
        body = re.sub(r"<i>.*?</i>|<sp>.*?</sp>", " ", body)
        body = re.sub(r"<[^>]*>", "", body)
        body = unicodedata.normalize("NFD", body.lower())
        body = "".join(ch for ch in body if not unicodedata.combining(ch))
        body = body.replace("æ", "ae").replace("œ", "oe")
        words = re.findall(r"[a-z]+", body)
        key = " ".join(words)
        if len(words) < 2 or key in seen:
            continue
        seen.add(key)
        out.append((part, words))
    return out


def chant_tokens(pool, size, rng):
    order = list(range(len(pool)))
    rng.shuffle(order)
    out, k = [], 0
    while len(out) < size:
        if k == len(order):                       # pool smaller than the page size: start a new random order
            rng.shuffle(order); k = 0
        out.extend(pool[order[k]]); k += 1
    return out


def syllable_chant_tokens(stock_size, size, rng):
    cons, vows = "bdgklmnprstv", "aeiou"
    stock = rng.sample([a + b for a in cons for b in vows], stock_size)
    weights = [1 / (r + 1) for r in range(stock_size)]        # Zipf law over the stock
    out = []
    for _ in range(size):
        n = rng.choices([1, 2, 3], [0.3, 0.45, 0.25])[0]
        out.append("".join(rng.choices(stock, weights, k=n)))
    return out


def save(path, obj):
    path.write_text(json.dumps(obj, indent=1) + "\n", encoding="utf-8", newline="\n")
