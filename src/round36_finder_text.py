"""Round 36, the message finder: from a book to rows of numbers. Reads only the book it is given.

A book is pages -> lines -> words, plus for each page its folded sheet and for each line whether it starts a paragraph.
Two views of the words are made:
  raw      every spelling is its own word
  folded   spellings that are published look-alikes count as one (k/t/p/f, ch/sh, e/ee, ain/aiin, y/dy, a loose q, o, y or d
           in front of a tall or bench sign), marks at line and paragraph starts and an m at a line end are taken off when the
           rest is a commoner word, and a rare word one sign away from a much commoner one counts as that one.
The folding rule canon() is the one of src/round36_dress.py. The rest is worked out from the book itself: the finder has no
word list and no key.
"""
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round36_dress as D  # noqa: E402

MARKS, TALL = ("d", "s", "y"), ("k", "t", "p", "f")


def spell(w):
    """Signs of a word; a word with an unknown sign is split into single letters."""
    return D.signs(w) or tuple(w)


def load(path):
    """(page shape, pages -> lines -> words) of a made-up book on disk, by the shared page shape."""
    pages = D.layout_pages()
    rows, out = iter(Path(path).read_text(encoding="utf-8").splitlines()), []
    for p in pages:
        out.append([next(rows).split("\t")[2].split(" ") for _ in p["lines"]])
    return pages, out


def folded(pages, book):
    """The folded word for every place, pages -> lines -> tuples of signs."""
    sp = {w: spell(w) for p in book for x in p for w in x}
    can = {w: D.canon(g) if g else g for w, g in sp.items()}
    count = Counter(can[w] for p in book for x in p for w in (x[1:-1] if len(x) > 2 else x))
    out = []
    for p, body in zip(pages, book):
        pg = []
        for shape, x in zip(p["lines"], body):
            row = []
            for j, w in enumerate(x):
                g, c = sp[w], can[w]
                best = [(count[c] * 1.0, c)]
                if j == 0 and len(g) > 1:
                    if shape[2]:
                        tries = ([g[3:]] if g[:3] == ("p", "o", "l") else []) + ([g[1:]] if g[0] in TALL else [])
                    else:
                        tries = [g[1:]] if g[0] in MARKS else []
                    best += [(count[D.canon(t)] * .8, D.canon(t)) for t in tries if t]
                if j == len(x) - 1 and c[-1:] == ("m",) and len(c) > 1:
                    best += [(count[c[:-1] + e], c[:-1] + e) for e in (("i", "n"), ("r",), ("l",))]
                row.append(max(best)[1])
            pg.append(row)
        out.append(pg)
    count = Counter(g for p in out for x in p for g in x)
    V = D.WordList(count)
    to = {}
    for g, c in count.items():
        if c <= 3:
            near = max(((count[x], x) for x in V.one_away(g)), default=(0, g))
            if near[0] >= 5 * c:
                to[g] = near[1]
    return [[[to.get(g, g) for g in x] for x in p] for p in out]


class Rows:
    """Flat arrays of a book: word number, page, sheet, line, place in line, and the pieces of every word."""

    def __init__(self, pages, words):
        flat = [g for p in words for x in p for g in x]
        count = Counter(flat)
        self.names = [g for g, _c in count.most_common()]
        no = {g: i for i, g in enumerate(self.names)}
        self.word = np.array([no[g] for g in flat], dtype=np.int64)
        self.page = np.repeat(np.arange(len(words)), [sum(map(len, p)) for p in words])
        sheets = {}
        self.sheet = np.array([sheets.setdefault(p["sheet"], len(sheets)) for p in pages])[self.page]
        lines = [(len(x), bool(s[2])) for p, q in zip(pages, words) for s, x in zip(p["lines"], q)]
        n = np.array([a for a, _b in lines])
        self.line = np.repeat(np.arange(len(lines)), n)
        self.start = np.concatenate([[0], np.cumsum(n)[:-1]])
        self.length = n
        self.para = np.array([b for _a, b in lines])
        self.at = np.arange(len(flat)) - self.start[self.line]
        self.last = self.at == n[self.line] - 1

    def pieces(self, cut):
        """Numbers of the front (or back) piece of every word, by a rule from signs to a piece."""
        no, out = {}, np.empty(len(self.names), dtype=np.int64)
        for i, g in enumerate(self.names):
            out[i] = no.setdefault(cut(g), len(no))
        return out[self.word]


def front(g):
    """Up to the last tall or bench sign; without one, the whole word."""
    at = [i for i, s in enumerate(g) if s in ("k", "ckh", "ch")]
    return g[:at[-1] + 1] if at else g


def back(g):
    at = [i for i, s in enumerate(g) if s in ("k", "ckh", "ch")]
    return g[at[-1] + 1:] if at else g
