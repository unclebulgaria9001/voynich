"""PAIRS test: the made-up and real texts for the proof. Never computes the statistic on the manuscript.

What it takes from the manuscript (through src/returns_layout.py's saved files, which were made with loader.load(),
open pages only): the layout (pages in book order, words per paragraph line, folded sheet, section, Currier
language) and plain word counts (results/returns/wordcounts.json). Where a word stood is not used. The line maker
and the tie2 "picked" maker learn their own settings from the open pages through loader.load(), as in their own
proofs; they make no pair count of the manuscript.

Every maker returns a list of pages (each a list of words) with exactly the word totals of the given layout pages.

No-message makers added here (the rest come from src/returns_texts.py):
  copier(meta, seed, counts, run=0, frm="near", ...)
      A FIXED copy-and-change maker. Each word copies the word in the same place on the line above (28%) or one of
      the last 60 words; it is kept as it is or changed by one sign. A change lands, most of the time, on a real
      word form of the manuscript's word list that is one sign away (picked by how common it is), so the word
      stock cannot drift away; now and then a fresh word is drawn from the word counts. Its two settings (fresh
      share, unchanged share) are set so that its number of different words and its share of one-off words match
      the manuscript sample's (checked with numbers in results/pairs/copier_match.json).
      run > 0 makes it ADVERSARIAL: at that rate, instead of one word it copies a run of 2 to 4 neighbouring words
      from earlier in the text, each word kept (75%) or changed by one sign (25%). frm = "near" (from the last 60
      words), "far" (from anywhere at least 300 words back), "mid" (300 to 3,000 words back, about 2 to 17
      pages), or "both" (near and far, half and half). keep_in_run sets how many run words are kept unchanged.
  ts_like(meta, seed)
      An approximation, from the published settings only (data/timm_schinner/conf.properties and PROPERTIES.md;
      the authors' program code is not in this project), of Timm and Schinner's generator: sources from the same
      page (the first line of a page draws on the previous page), the same place on the line above 28% of the
      time, the last made word 10% of the time; changes by swapping a sign for a similar one (50%), adding or
      dropping a front sign (20%), or joining the front of one word to the back of another (30%); a "suggestion"
      (a common word of the needed type) with odds 0.4 when words with i, ol or dy fall under their set shares;
      no word more than 3 times in a row.
  picked(meta, seed)
      src/tie2_gen.py "chosen" texts (K = 4.62 from results/tie2_proof.json): words drawn on their own by place in
      the line, but after a word ending in y a q word is picked 4.62 times as often. They carry the sign link
      between neighbours and nothing else, so they must stay at chance.
Real-book changes:
  thin(pages, share, seed)   a share of the words, at random places, swapped for filler drawn on its own from the
                             same stretch's word counts (so the counts stay about the same, the order is lost).
Lists:
  list_text(name, sizes)     src/lists_make.py texts (real dictionary headwords with a gloss, bare headwords) and
                             the Linnaeus plant catalogue data/compare/latin_1753_catalogue.txt, poured in order.
"""
import json
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import numpy as np  # noqa: E402

import returns_texts as RT  # noqa: E402
from loader import ROOT, glyphs  # noqa: E402

COUNTS = ROOT / "results" / "returns" / "wordcounts.json"
SIGNS = list("oaeydlrskthpfqnicm") + ["ch", "sh"]


def counts_for(key):
    return json.loads(COUNTS.read_text(encoding="utf-8"))[key]


def word_stats(words):
    c = Counter(words)
    return {"words": len(words), "different words": len(c),
            "one-off share of different words": round(sum(1 for v in c.values() if v == 1) / len(c), 3),
            "one-off share of all words": round(sum(1 for v in c.values() if v == 1) / len(words), 3),
            "top word share": round(c.most_common(1)[0][1] / len(words), 4)}


# ------------------------------------------------------------------------------------------ fixed copier
class Lexicon:
    def __init__(self, counts):
        self.words = list(counts)
        self.p = np.array([counts[w] for w in self.words], dtype=float)
        self.p /= self.p.sum()
        self.cum = np.cumsum(self.p)
        keys = defaultdict(set)
        for i, w in enumerate(self.words):
            g = glyphs(w) or [w]
            keys[w].add(i)
            for k in range(len(g)):
                keys["".join(g[:k] + g[k + 1:]) + "|"].add(i)
            keys["".join(g) + "|"].add(i)
        self.nb = defaultdict(list)
        for ids in keys.values():
            if len(ids) < 2:
                continue
            for i in ids:
                self.nb[i].extend(j for j in ids if j != i)
        self.index = {w: i for i, w in enumerate(self.words)}

    def draw(self, rng):
        return self.words[int(np.searchsorted(self.cum, rng.random() * 0.999999999))]

    def change(self, w, rng, mut):
        i = self.index.get(w)
        if i is not None and self.nb.get(i) and rng.random() >= mut:
            cand = self.nb[i]
            wts = [self.p[j] for j in cand]
            return self.words[rng.choices(cand, wts)[0]]
        g = glyphs(w) or list(w)
        at = rng.randrange(len(g))
        kind = rng.choice(("swap", "swap", "add", "drop"))
        if kind == "drop" and len(g) > 2:
            g = g[:at] + g[at + 1:]
        elif kind == "add" and len(g) < 9:
            g = g[:at] + [rng.choice(SIGNS)] + g[at:]
        else:
            g = g[:at] + [rng.choice(SIGNS)] + g[at + 1:]
        return "".join(g)


_LEX = {}


def lexicon(key):
    if key not in _LEX:
        _LEX[key] = Lexicon(counts_for(key))
    return _LEX[key]


def copier(meta, seed, key="all", new=0.08, exact=0.35, mut=0.3, above=0.28, reach=60,
             run=0.0, frm="near", far_min=300, keep_in_run=0.75):
    rng = random.Random(seed)
    lex = lexicon(key)
    text = [lex.draw(rng) for _ in range(40)]          # warm-up words, not output
    out = []
    for pm in meta:
        page_lines = []
        for length in pm["line_lengths"]:
            line = []
            while len(line) < length:
                if run and len(line) < length - 1 and rng.random() < run:
                    L = min(rng.choice((2, 2, 3, 4)), length - len(line))
                    f = frm if frm != "both" else rng.choice(("near", "far"))
                    if f == "far" and len(text) > far_min + L + 1:
                        start = rng.randrange(0, len(text) - far_min - L)
                    elif f == "mid" and len(text) > far_min + L + 1:
                        start = rng.randrange(max(0, len(text) - 3000), len(text) - far_min - L)
                    else:
                        start = len(text) - L - rng.randint(0, min(reach, len(text) - L))
                    for w in text[start:start + L]:
                        w = w if rng.random() < keep_in_run else lex.change(w, rng, mut)
                        line.append(w)
                        text.append(w)
                    continue
                if rng.random() < new:
                    w = lex.draw(rng)
                else:
                    if page_lines and rng.random() < above:
                        prev = page_lines[-1]
                        w = prev[min(len(line), len(prev) - 1)]
                    else:
                        w = text[-rng.randint(1, min(reach, len(text)))]
                    if rng.random() >= exact:
                        w = lex.change(w, rng, mut)
                line.append(w)
                text.append(w)
            page_lines.append(line)
        out.append([w for l in page_lines for w in l])
    return out


# ------------------------------------------------------------------------------------------ Timm-Schinner-like
SIMILAR = [{"o", "a", "y"}, {"d", "l", "s"}, {"n", "r", "l", "m"}, {"r", "s"}, {"k", "t", "p", "f"}, {"o", "e"},
           {"m", "g"}, {"ch", "sh", "e"}, {"ch", "ckh", "cth", "cph", "cfh"}]
FRONT = ["q", "o", "y", "d", "s", "l", "ch", "sh"]


def _similar(sign, rng):
    sets = [s for s in SIMILAR if sign in s]
    if not sets:
        return sign
    s = rng.choice(sets)
    return rng.choice(sorted(s - {sign})) if len(s) > 1 else sign


def _morph(g, other, rng):
    r = rng.random()
    if r < 0.5:                                                  # replace one sign by a similar one
        at = rng.randrange(len(g))
        return g[:at] + [_similar(g[at], rng)] + g[at + 1:]
    if r < 0.7:                                                  # add or remove a front sign
        if len(g) > 2 and g[0] in FRONT and rng.random() < 0.5:
            return g[1:]
        return [rng.choice(FRONT)] + g
    a = rng.randint(1, max(1, len(g) - 1))                       # combine the front of one with the back of another
    b = rng.randint(0, max(0, len(other) - 1))
    new = g[:a] + other[b:]
    return new if 2 <= len(new) <= 10 else g


def ts_like(meta, seed, key="all"):
    rng = random.Random(seed)
    c = counts_for(key)
    tops = {t: [w for w in sorted(c, key=lambda w: -c[w]) if t in w][:5] for t in ("i", "ol", "dy")}
    mins = {"i": 0.20, "ol": 0.25, "dy": 0.25}
    have = Counter()
    made = 0
    last = glyphs("okaiin")
    seed_line = [glyphs(w) for w in "pchal shal shorchdy okeor okain shedy pchedy qotchedy qotar ol lkar".split()]
    prev_page_lines = [seed_line]
    out = []
    for pm in meta:
        lines = []
        for length in pm["line_lengths"]:
            line = []
            pool_lines = lines if lines else prev_page_lines[-3:]
            pool = [w for l in pool_lines for w in l]
            while len(line) < length:
                if lines and rng.random() < 0.28:
                    above = lines[-1]
                    src = above[min(len(line), len(above) - 1)]
                elif rng.random() < 0.10:
                    src = last
                else:
                    src = rng.choice(pool)
                w = _morph(list(src), rng.choice(pool), rng)
                if made > 50 and rng.random() < 0.4:
                    low = [t for t in mins if have[t] / made < mins[t]]
                    if low:
                        w = glyphs(rng.choice(tops[rng.choice(low)]))
                if len(line) >= 3 and all(x == w for x in line[-3:]):
                    w = _morph(w, rng.choice(pool), rng)
                s = "".join(w)
                for t in mins:
                    have[t] += t in s
                made += 1
                last = w
                line.append(w)
            lines.append(line)
        prev_page_lines = lines
        out.append(["".join(w) for l in lines for w in l])
    return out


# ------------------------------------------------------------------------------------------ tie2 picked
_PK = {}


def picked(meta, seed, kind="chosen"):
    import tie2_gen as tg
    if "M" not in _PK:
        _PK["M"] = tg.Maker(*tg.shape())
        _PK["S"] = json.loads((ROOT / "results" / "tie2_proof.json").read_text(encoding="utf-8"))["settings"]
    M = _PK["M"]
    need = sum(RT.sizes(meta))
    words, k = [], 0
    while len(words) < need:
        rng = np.random.default_rng(1000 * seed + k)
        for line in M.make(rng, **_PK["S"][kind]):
            words.extend("".join(w) for w in line)
        k += 1
    return RT.pour(words, RT.sizes(meta))


# ------------------------------------------------------------------------------------------ thinning, lists
def thin(pages, share, seed):
    rng = np.random.default_rng(seed)
    flat = [w for p in pages for w in p]
    c = Counter(flat)
    vocab = list(c)
    p = np.array([c[w] for w in vocab], dtype=float)
    p /= p.sum()
    out = []
    for page in pages:
        page = list(page)
        for i in range(len(page)):
            if rng.random() < share:
                page[i] = vocab[int(rng.choice(len(vocab), p=p))]
        out.append(page)
    return out


def list_text(name, sizes):
    if name == "catalogue":
        return RT.book("latin_1753_catalogue.txt", sizes)
    import lists_make
    words = [w for e in lists_make.list_entries(name) for w in e]
    if len(words) < sum(sizes):
        raise ValueError("list too short")
    return RT.pour(words, sizes)


if __name__ == "__main__":
    meta, _ = RT.layout()
    print("manuscript (all):", json.dumps(word_stats([w for w, n in counts_for("all").items() for _ in range(n)])))
    for s in (1, 2):
        print("copier", s, json.dumps(word_stats([w for p in copier(meta, s) for w in p])))
        print("ts_like", s, json.dumps(word_stats([w for p in ts_like(meta, s) for w in p])))
