"""Round 47: do the first signs of the lines, read down the page, hold a message or only a writing habit? Nothing here reads a page.

The habit reaches one line down and stops at each paragraph (LINESTARTS.md). A message spelt down the line starts would do more:
  TWO     the sign two lines up still tells something once the sign right above is known
  THREE   the same for the sign three lines up, on its own
  OVER    the last line of a paragraph and the first free line of the next are linked, although the habit stops there
  PAIR    if two lines make one letter, odd and even places in the stream are linked unequally
  PAIR+   the same, with the first lines of paragraphs counted as places (the message may run through them, under the tall sign)
A paragraph's own first line is left out: it nearly always starts with a tall sign. The message is taken to run on past it.

The comparison is a writer who has only the habit: each line start is drawn anew from (the sign really above, the page's own
rates), fitted to the same stream. The figure of each measure is how far it stands above 200 such writers, in spreads.
"""
import numpy as np

SIGNS = ("a", "o", "e", "y", "d", "l", "r", "s", "i", "n", "m", "q", "k", "t", "p", "f", "ch", "sh", "ckh", "cth", "cph", "cfh")
K = len(SIGNS)
WRITERS, SMOOTH, PAGE = 200, 4.0, 2.0
MEASURES = ("TWO", "THREE", "OVER")          # these add up to ALL; PAIR and PAIR+ stand by themselves


class Stream:
    """x: number of the first sign of every line. page, start (does the line start a paragraph), style: one value a line."""

    def __init__(self, x, page, start, style):
        self.x, self.start = np.asarray(x), np.asarray(start, dtype=bool)
        self.page, self.style = (np.unique(v, return_inverse=True)[1] for v in (page, style))
        self.free = np.flatnonzero(~self.start)                           # the lines read
        f = self.free
        self.over = np.flatnonzero(np.diff(f) > 1)                        # places in f after which a paragraph start was skipped
        t = f[1:][np.diff(f) == 1]                                          # lines with a free line right above
        self.odd, self.even = (t[t % 2 == k] for k in (1, 0))
        self.same = {k: self.style[f[:-k]] == self.style[f[k:]] for k in (1, 2, 3)}


def habit(s):
    """P(sign | sign above, page), fitted: a table for each style, tilted to the page's own rates. -> [page, above, sign]"""
    f = s.free[s.free > 0]
    P = s.page.max() + 1
    style = np.zeros(P, dtype=int)
    style[s.page] = s.style
    n = np.zeros((s.style.max() + 1, K, K))
    np.add.at(n, (s.style[f], s.x[f - 1], s.x[f]), 1)
    rate = n.sum(1) + .05
    rate /= rate.sum(1, keepdims=True)
    table = n + SMOOTH * rate[:, None, :]
    table /= table.sum(2, keepdims=True)
    here = np.zeros((P, K))
    np.add.at(here, (s.page[f], s.x[f]), 1)
    # what the table alone would give on this page
    due = np.zeros((P, K))
    np.add.at(due, s.page[f], table[s.style[f], s.x[f - 1]])
    out = table[style] * ((here + PAGE * rate[style]) / (due + PAGE * rate[style]))[:, None, :]
    return out / out.sum(2, keepdims=True)


def writers(s, rng, n=WRITERS):
    """n streams by a writer with only the habit. Paragraph starts stay as they are. -> [n, lines]"""
    c = habit(s).cumsum(2)
    X = np.tile(s.x, (n, 1))
    u = rng.random((n, len(s.x)))
    for i in s.free:
        above = X[:, i - 1] if i else X[:, i]
        X[:, i] = np.minimum((u[:, i, None] > c[s.page[i], above]).sum(1), K - 1)
    return X


PAIRS = ("PAIR", "PAIR+")


def link(a, b, given=None):
    """How much a tells about b (inside each value of `given`), in bits, for many streams at once. a, b: [streams, pairs]"""
    m, g = len(a), 1 if given is None else K
    code = a * K + b if given is None else (given * K + a) * K + b
    size = g * K * K
    n = np.bincount((code + np.arange(m)[:, None] * size).ravel(), minlength=m * size).reshape(m, g, K, K).astype(float)

    def h(v, axes):
        v = v.sum(axes) if axes else v
        return -(v * np.log2(np.maximum(v, 1))).reshape(m, -1).sum(1)
    return (h(n, (3,)) + h(n, (2,)) - h(n, ()) - h(n, (2, 3))) / a.shape[1]


def measure(s, X):
    y = X[:, s.free]
    two, three = np.flatnonzero(s.same[2]), np.flatnonzero(s.same[3])
    o = s.over[s.same[1][s.over]]
    m = min(len(s.odd), len(s.even))
    plus = abs(link(X[:, s.odd[:m] - 1], X[:, s.odd[:m]]) - link(X[:, s.even[:m] - 1], X[:, s.even[:m]]))
    return {"PAIR+": plus, "TWO": link(y[:, two], y[:, two + 2], y[:, two + 1]), "THREE": link(y[:, three], y[:, three + 3]), "OVER": link(y[:, o], y[:, o + 1]),
            "PAIR": abs(link(y[:, 0:-1:2][:, :len(s.free) // 2 - 1], y[:, 1::2][:, :len(s.free) // 2 - 1])
                        - link(y[:, 1:-1:2][:, :len(s.free) // 2 - 1], y[:, 2::2][:, :len(s.free) // 2 - 1]))}


def look(s, rng):
    """{measure: spreads above writers with only the habit}, and all three together"""
    got = measure(s, np.concatenate([s.x[None], writers(s, rng)]))
    out = {k: float((v[0] - v[1:].mean()) / v[1:].std()) for k, v in got.items()}
    out["ALL"] = sum(out[k] for k in MEASURES) / 3 ** .5
    return out


def verdict(got, marks):
    """lead      the paragraphs are linked over the gap AND all three together stand high; or the lines go in pairs
    nothing   all of these stay under the low marks, which nearly every message of a covered kind passes
    cannot tell   anything else"""
    if (got["OVER"] >= marks["lead"]["OVER"] and got["ALL"] >= marks["lead"]["ALL"]) or any(got[k] >= marks["lead"][k] for k in PAIRS):
        return "lead"
    if all(got[k] < marks["low"][k] for k in ("OVER", "ALL", *PAIRS)):
        return "nothing"
    return "cannot tell"
