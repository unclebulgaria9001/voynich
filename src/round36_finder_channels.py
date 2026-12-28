"""Round 36, the message finder: hidden channels. A FIXED bank of places where a message could hide, written down before scoring.

    python -I src/round36_finder_channels.py bank      writes the bank to results/round36_finder/channel_bank.json

Three kinds of stream:
  words   some of the words, read alone or in another order. Each word may stand for a word, a letter or a part of a word
  signs   one sign from each place (first sign of each line ...). Each sign may stand for a letter
  bits    a yes or no at each place (long or short, k or t ...). Every five, one, two, three or four places apart, make a letter
Each stream is asked if it carries order like language, after the known habits are taken out:
  page spelling and line places  the comparison texts keep page and place in the line
  neighbour link                 one sign of every word, and words of one length or type: pairs of next-door words are left out;
                                 the comparison for first signs also keeps the last sign of the word before. Bits: the comparison streams
                                 are made anew with the same link to the word before and to the two bits before
  avoiding the sign above        pairs of the same sign are left out, and the rest is scaled to fit
  copied words                   learned on three quarters of the sheets, tested on the last quarter
"""
import json
import sys
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round36_dress as D  # noqa: E402
import round36_finder_order as O  # noqa: E402
import round36_finder_text as T  # noqa: E402

LINE_WORDS = {"first word of each line": 0, "second word of each line": 1, "third word of each line": 2, "last word of each line": -1,
              "last word but one of each line": -2}
TYPES = {"words that start with a tall sign": lambda g: g[0] in D.TALL, "words that start with ch or sh": lambda g: g[0] in ("ch", "sh"),
         "words that start with o or q": lambda g: g[0] in ("o", "q"), "words with no tall or bench sign": lambda g: not any(s in D.TALL or s in ("ch", "sh") for s in g)}
SIGNS = ("first sign of each line", "second sign of each line", "last sign of each line", "first sign of each word", "last sign of each word",
         "first sign of each paragraph", "first sign of the second word of each line")
CHOICES = ("k or t", "ch or sh", "e or ee", "ain or aiin", "y or dy")
YES_NO = {"word length odd or even": lambda g: len(g) % 2, "word long or short (5 signs or more)": lambda g: len(g) >= 5,
          "word with or without a tall sign": lambda g: any(s in D.TALL for s in g), "word starts with o or q, or not": lambda g: g[0] in ("o", "q"),
          "word ends in y or not": lambda g: g[-1] == "y"}
BANK = {**{k: "words" for k in LINE_WORDS},
        **{f"every {k} words, from word {p + 1}": "words" for k in range(2, 11) for p in range(k)},
        **{f"words of {k} signs": "words" for k in (2, 3, 4, 5, 6, 7)}, **{k: "words" for k in TYPES},
        "lines read there and back": "words", "down the columns": "words", "bottom up, over the line ends": "words",
        **{k: "signs" for k in SIGNS},
        **{f"{k}, every {s}": "bits" for k in CHOICES for s in (1, 2, 3, 4)}, **{f"{k}, every {s}": "bits" for k in YES_NO for s in (1, 2)},
        "first word of each line odd or even": "bits", "number of words in the line odd or even": "bits"}
NOTE = ("Whole text right to left, bottom up line by line, or every other line keeps neighbours inside the lines together, so the "
        "running-text score sees it. It has no channel of its own.")


class Channels:
    def __init__(self, book):
        """book: a round36_finder_order.Book."""
        self.b, self.R = book, book.R
        self.sp = [T.spell(w) for p in book.book for x in p for w in x]
        R = self.R
        self.para_word = np.zeros(len(self.sp), dtype=bool)
        self.para_word[R.start[R.para]] = True
        self.place = np.where(self.para_word, 3, np.where(R.at == 0, 2, np.where(R.last, 1, 0)))
        no = {s: i for i, s in enumerate(D.SIGNS)}
        self.head = np.array([no.get(g[0], 30) for g in self.sp])
        self.tail = np.array([no.get(g[-1], 30) for g in self.sp])
        self.length = np.array([len(g) for g in self.sp])
        self._choice = None

    def rng(self, name):
        return np.random.default_rng(zlib.crc32(name.encode()))

    # ---- words
    def pairs(self, name):
        """(places of the first words, places of the next words) in the reading."""
        R, n = self.R, len(self.sp)

        def chain(s):
            return s[:-1], s[1:]
        if name in LINE_WORDS:
            k = LINE_WORDS[name]
            ok = R.length > (k if k >= 0 else -k - 1)
            return chain((R.start + (k if k >= 0 else R.length + k))[ok])
        if name.startswith("every "):
            _e, k, _w, _f, _w2, p = name.replace(",", "").split()
            return chain(np.arange(int(p) - 1, n, int(k)))
        if name.startswith("words of "):
            return chain(np.flatnonzero(self.length == int(name.split()[2])))
        if name in TYPES:
            return chain(np.flatnonzero([TYPES[name](g) for g in self.sp]))
        if name == "bottom up, over the line ends":
            i = R.start[1:][~R.para[1:]]                                          # a line's first word follows the last of the line below
            line = R.line[i]
            return R.start[line] + R.length[line] - 1, R.start[line - 1]
        if name == "down the columns":
            i = np.flatnonzero((R.line + 1 < len(R.length)) & (R.at > 0))
            below = R.line[i] + 1
            ok = (R.length[below] > R.at[i]) & ~R.para[below]
            return i[ok], R.start[below[ok]] + R.at[i[ok]]
        if name == "lines read there and back":
            i = np.flatnonzero(self.b.inner[:-2] & self.b.inner[2:] & (R.line[:-2] == R.line[2:]))
            i = np.concatenate([np.stack([i, i + 1], 1), np.stack([i + 1, i + 2], 1)])
            i = np.unique(i, axis=0)
            first = np.maximum.accumulate(np.where(R.para, np.arange(len(R.para)), 0))
            odd = ((np.arange(len(R.para)) - first) % 2 == 1)[R.line[i[:, 0]]]
            return np.where(odd, i[:, 1], i[:, 0]), np.where(odd, i[:, 0], i[:, 1])
        raise ValueError(name)

    def words(self, name):
        i, j = self.pairs(name)
        w = self.R.word
        ok = w[i] != w[j]
        if name.startswith("words "):                                            # words of one length or type: next-door pairs are
            ok &= (j > i + 1) | (self.R.line[i] != self.R.line[j])               # left out, as a writer may fit each word to the last
        i, j = i[ok], j[ok]
        if len(i) < 300:
            return 0.0
        here = np.bincount(np.concatenate([w[i], w[j]]), minlength=len(self.R.names))
        o = np.argsort(-here, kind="stable")[:600 if len(i) < 15000 else O.KEEP]
        no = np.full(len(here), -1)
        no[o[here[o] > 0]] = np.arange((here[o] > 0).sum())
        x = no[w]
        self.b.rng = self.rng(name)
        return self.b.before(x, x, i, j)[0]

    # ---- signs
    def sign_stream(self, name):
        """(sign at each place, the word it is in, the group inside which signs may change places)"""
        R = self.R
        S = R.start
        if name in ("first sign of each word", "last sign of each word"):
            at = np.flatnonzero(self.b.inner)
            x = (self.head if name.startswith("first") else self.tail)[at]
            keep = self.tail[at - 1] if name.startswith("first") else self.head[at]
            return x, at, R.page[at] * 100 + keep
        if name == "first sign of each paragraph":
            at = S[R.para]
            return self.head[at], at, R.page[at] // 5
        if name == "first sign of each line":
            return self.head[S], S, R.page[S] * 2 + R.para
        if name == "second sign of each line":
            at = S[self.length[S] > 1]
            no = {s: i for i, s in enumerate(D.SIGNS)}
            return np.array([no.get(self.sp[a][1], 30) for a in at]), at, R.page[at] * 100 + self.head[at]
        if name == "last sign of each line":
            at = S + R.length - 1
            return self.tail[at], at, R.page[at]
        if name == "first sign of the second word of each line":
            at = S[R.length > 1] + 1
            return self.head[at], at, R.page[at] * 100 + self.tail[at - 1]
        raise ValueError(name)

    def signs(self, name, draws=5):
        x, at, group = self.sign_stream(name)
        gap = 2 if name.endswith("of each word") else 1                          # next-door words are left out here too
        i = np.arange(len(x) - gap)
        if gap == 2:
            i = i[at[i + 2] == at[i] + 2]
        i = i[self.b.fold[at[i]] == self.b.fold[at[i + gap]]]
        j = i + gap
        if len(i) < 200:
            return 0.0
        rng = self.rng(name)
        order = np.argsort(group, kind="stable")
        k = group[order]
        first = np.searchsorted(k, group, "left")
        size = np.searchsorted(k, group, "right") - first
        other = [x[order[first[j] + (rng.random(len(j)) * size[j]).astype(np.int64)]] for _ in range(draws)]
        a, b, fold, N = x[i], x[j], self.b.fold[at[i]], 32
        d = []
        for f in range(O.FOLDS):
            learn, test = fold != f, fold == f

            def count(c):
                ok = learn & (a != c)
                return np.bincount(a[ok] * N + c[ok], minlength=N * N).reshape(N, N).astype(float)
            C, E = count(b), sum(count(c) for c in other) / draws
            E *= C.sum(1, keepdims=True) / np.maximum(E.sum(1, keepdims=True), 1)
            worth = np.log((C + 3) / (E + 3))
            ok = test & (a != b)
            null = np.stack([np.where(c == a, np.nan, worth[a, c]) for c in other])[:, ok]
            has = ~np.isnan(null)
            mean = np.where(has, null, 0).sum(0) / np.maximum(has.sum(0), 1)
            d.append(np.where(has.any(0), worth[a, b][ok] - mean, 0))
        return O.z(np.concatenate(d))

    # ---- bits
    def bit_stream(self, name):
        """(0 or 1 at each place, the word it is in)"""
        R = self.R
        if name in CHOICES:
            if self._choice is None:
                self._choice = self.b.streams(places=True)
            return self._choice[name]
        if name in YES_NO:
            return np.array([int(YES_NO[name](g)) for g in self.sp]), np.arange(len(self.sp))
        if name == "first word of each line odd or even":
            return self.length[R.start] % 2, R.start
        if name == "number of words in the line odd or even":
            return R.length % 2, R.start
        raise ValueError(name)

    def rows(self, name, shuffles=3):
        """(the stream and its comparison streams, the rate at each place), or None if it is too short"""
        b, at = self.bit_stream(name)
        if len(b) < 400:
            return None
        P, pg = len(self.b.pages), self.R.page[at]
        n = np.bincount(pg, minlength=P)
        b = b ^ (np.bincount(pg, b, P) > n / 2)[pg]
        base = (np.bincount(pg, b, P) + .5) / (n + 1)
        off = np.log(base / (1 - base))[pg]
        # page rate, place in the line; then also the two bits before and the last sign of the word before
        place = np.eye(4)[self.place[at]]
        w = fit(place, b, off)
        rate = 1 / (1 + np.exp(-(off + place @ w)))
        tail = np.eye(31)[self.tail[at - 1]] * (self.R.at[at] > 0)[:, None]
        prev = np.stack([np.concatenate([np.zeros(k, dtype=np.int64), b[:-k]]) for k in (1, 2)], 1)
        v = fit(np.c_[place, tail, prev, prev[:, 0] * prev[:, 1]], b, off)
        fixed, rng = off + place @ v[:4] + tail @ v[4:-3], self.rng(name)
        u, rows = rng.random((shuffles, len(b))), np.empty((shuffles, len(b)), dtype=np.int64)
        # the outcome of each draw for each of the four pasts (bit before, bit before that)
        past = [u < 1 / (1 + np.exp(-(fixed + v[-3] * a + v[-2] * c + v[-1] * a * c))) for a, c in ((0, 0), (0, 1), (1, 0), (1, 1))]
        for s in range(shuffles):
            a = c = 0
            row = []
            for four in zip(*(x[s].tolist() for x in past)):
                a, c = int(four[2 * a + c]), a
                row.append(a)
            rows[s] = row
        return np.concatenate([b[None], rows]), np.round(rate, 2).clip(.01, .99)

    def bits(self, names, unit=6.5):
        """Scores of bit channels. Those with the same step are worked out together, which is much faster."""
        if isinstance(names, str):
            return self.bits([names])[names]
        out, steps, made = {n: 0.0 for n in names}, {}, {}
        for n in names:
            stream, step = n.rsplit(", every ", 1) if ", every " in n else (n, 1)
            if stream not in made:
                made[stream] = self.rows(stream)
            if made[stream] is not None and (made[stream][0].shape[1] // (5 * int(step))) > 60:
                steps.setdefault(int(step), []).append((n, made[stream]))
        for step, got in steps.items():
            for (n, _x), g in zip(got, O.letters([x for _n, x in got], step)):
                out[n] = float(g[0] - g[1:].mean()) / unit
        return out

    def score(self, name):
        return getattr(self, BANK[name])(name)

    def scores(self):
        out = {k: self.score(k) for k in BANK if BANK[k] != "bits"} | self.bits([k for k in BANK if BANK[k] == "bits"])
        return {k: out[k] for k in BANK}


def fit(X, y, off, ridge=1.0):
    """Logistic regression on top of a fixed part `off`."""
    w = np.zeros(X.shape[1])
    for _ in range(8):
        p = 1 / (1 + np.exp(-np.clip(off + X @ w, -30, 30)))
        w += np.linalg.solve((X * (p * (1 - p))[:, None]).T @ X + ridge * np.eye(len(w)), X.T @ (y - p) - ridge * w)
    return w


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "results/round36_finder/channel_bank.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists():
        raise SystemExit("the bank is already written down")
    out.write_text(json.dumps({"what": "The fixed bank of hidden channels, written down before any of them was scored", "channels": len(BANK),
                               "note": NOTE, "bank": BANK}, indent=1) + "\n", encoding="utf-8", newline="\n")
