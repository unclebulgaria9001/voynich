"""TIE3: made-up texts where the tie "ends in y, then starts with q" has a known cause AND every space has a width.

What is taken from the manuscript (layout only, open pages only, through loader.load()):
  - the Currier B paragraph lines: their lengths, in order, and which spaces are sure, unsure or drawings;
  - word counts by place in the line (first, middle, last), exactly as tie2_gen.shape();
  - for each sure space, its measured width from results/gaps_table.csv when the gap map has one, else nothing.
No pair of neighbouring manuscript words is counted, and no real width is put next to a real word: the made-up
words at a place have nothing to do with the real words that stand there.

Widths in a made-up text: each sure space gets the real width measured at the SAME page, line and place, so the
distribution of widths, and how width depends on page, line and place in the line, is the real one. Where the map
has no width (about one word in six is missing from it), a width is drawn from the same page's measured sure spaces
of the same place class (last space of a line, or not). The REDUCED size uses only the spaces that really have a
measured width; the FULL size uses all sure spaces.

The causes (after a word ending in y, across a sure space of width w):
  R   rule, as "changed":   an o word gets q put in front with chance RATE, whatever w (words underneath un-q'd by m)
  P   picking, as "chosen": q words are picked K times as often, whatever w
  Hc  pen habit, "chosen":  q words picked with pull exp(max(0, A - B*(w - 1.6))): strong when close, fades with w
  Hx  pen habit, "changed": an o word gets q put in front with chance clip(A - B*(w - 1.6), 0, 1)
  rev reverse cause:        words made as R or P, then the space before a q word that follows a y word is made
                            DELTA narrower (the width is caused by the word, not the word by the width)
Background habits (every kind): after n, o words x1.4**bg; after n, l or r, q words x0.6**bg (TIE.md sizes).
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import numpy as np

from loader import ROOT, glyphs, load
from tie2_gen import ENDS, Maker

GAPS = ROOT / "results/gaps_table.csv"
W0 = 1.6                      # middle sure-space width (GAPS.md), the centre of the habit's fade


def layout():
    """Real Currier B paragraph lines: words by place (for word counts only), gap kinds, measured widths."""
    table = {}
    with open(GAPS, encoding="utf-8") as fh:
        rows = [r for r in fh if not r.startswith("#")]
    for r in csv.DictReader(rows):
        if r["kind"] == "sure space" and r["width"] not in ("", None):
            table[(r["word_a"], r["word_b"])] = float(r["width"])
    lines, pages, kinds, widths = [], [], [], []
    for p in load(commas="split"):                       # open pages only
        if p.language != "B":
            continue
        for l in p.lines:
            if l.kind[0] != "P" or not l.words:
                continue
            j, w = 0, []                                 # j: joined-word index (unsure spaces joined), from 0
            for k, g in enumerate(l.gaps):
                if g == ".":
                    w.append(table.get((f"{p.name}.{l.number}.w{j + 1}", f"{p.name}.{l.number}.w{j + 2}"),
                                       np.nan))
                else:
                    w.append(np.nan)
                if g != ",":
                    j += 1
            lines.append([tuple(glyphs(x)) for x in l.words])
            pages.append(p.name)
            kinds.append(list(l.gaps))
            widths.append(w)
    return lines, pages, kinds, widths


class Layout:
    """The shape every made-up text copies. Holds NO pair of real words."""

    def __init__(self):
        lines, pages, kinds, widths = layout()
        from collections import Counter
        first, mid, last = Counter(), Counter(), Counter()
        for l in lines:
            first[l[0]] += 1
            if len(l) > 1:
                last[l[-1]] += 1
                mid.update(l[1:-1])
        self.word_counts = (first, mid, last)
        self.lengths = [len(l) for l in lines]
        del lines                                         # the real words are not kept
        self.pages = pages
        self.kinds = kinds
        self.measured = [np.array(w, dtype=float) for w in widths]
        self.sure = [np.array([g == "." for g in k], dtype=bool) for k in kinds]
        # pools for filling missing widths: same page, same place class (last space or not)
        pool = defaultdict(list)
        for pg, w, s in zip(pages, self.measured, self.sure):
            for k in range(len(w)):
                if s[k] and not np.isnan(w[k]):
                    pool[(pg, k == len(w) - 1)].append(w[k])
                    pool[("*", k == len(w) - 1)].append(w[k])
        self.pool = {k: np.array(v) for k, v in pool.items()}

    def fill(self, rng):
        """Full widths: measured where there is one, else drawn from the same page and place class."""
        out = []
        for pg, w, s in zip(self.pages, self.measured, self.sure):
            w = w.copy()
            for k in np.flatnonzero(s & np.isnan(w)):
                key = (pg, k == len(w) - 1)
                src = self.pool[key] if key in self.pool and len(self.pool[key]) >= 5 else self.pool[("*", key[1])]
                w[k] = src[rng.integers(len(src))]
            out.append(w)
        return out

    def counts(self):
        sure = sum(int(s.sum()) for s in self.sure)
        meas = sum(int((s & ~np.isnan(w)).sum()) for s, w in zip(self.sure, self.measured))
        return {"lines": len(self.lengths), "words": int(sum(self.lengths)), "sure spaces": sure,
                "sure spaces with a measured width": meas, "pages": len(set(self.pages))}


def habit(w, A, B):
    """Pull strength of the habit at width w. Widths are clipped to 0.3 to 3.5 first: a few map widths are wild
    (one is -18.8, where the map puts two words on top of each other), and a hand cannot respond to those."""
    return np.maximum(0.0, A - B * (np.clip(w, 0.3, 3.5) - W0))


class Maker3(Maker):
    def __init__(self, lay):
        super().__init__(lay.lengths, *lay.word_counts)
        self.lay = lay

    def pulls_bg(self, bg):
        g = np.ones((5, len(self.vocab)))
        g[1, self.is_o] *= 1.4 ** bg
        for e in (1, 2, 3):
            g[e, self.is_q] *= 0.6 ** bg
        return g

    def make(self, rng, K=1.0, rate=0.0, m=0.0, hc=None, hx=None, delta=0.0, bg=1.0, sigma=0.0):
        """One text. Returns (lines of sign tuples, full widths per line (nan where not a sure space)).

        K, rate: width-free picking pull and change chance after y. hc=(A, B, scale): habit pull exp(scale*habit(w)).
        hx=(A, B, scale): habit change chance clip(scale*(A - B(w-1.6)), 0, 1). delta: reverse-cause narrowing."""
        lay = self.lay
        widths = lay.fill(rng)
        counts = self.unq(m) if m else self.base
        g = self.pulls_bg(bg)
        cq, cn, sq, sn = {}, {}, {}, {}
        for place in ("mid", "last"):
            p = counts[place][None, :] * g                 # (5 endings, vocab)
            pq = np.where(self.is_q[None, :], p, 0.0)
            pn = np.where(self.is_q[None, :], 0.0, p)
            sq[place], sn[place] = pq.sum(1), pn.sum(1)
            cq[place] = np.cumsum(pq / sq[place][:, None], axis=1)
            cn[place] = np.cumsum(pn / sn[place][:, None], axis=1)
        p0 = counts["first"] / counts["first"].sum()
        L = self.lengths
        nl = len(L)
        Wfull = np.full((nl, L.max()), np.nan)
        Sure = np.zeros((nl, L.max()), dtype=bool)
        for i in range(nl):
            Wfull[i, 1:L[i]] = widths[i]
            Sure[i, 1:L[i]] = lay.sure[i]
        words = np.full((nl, L.max()), -1)
        words[:, 0] = np.searchsorted(np.cumsum(p0), rng.random(nl) * 0.999999999)
        for k in range(1, L.max()):
            rows = np.flatnonzero(L > k)
            prev_end = self.end_class[words[rows, k - 1]]
            w = Wfull[rows, k]
            linked = Sure[rows, k] & (prev_end == 0)
            pull = np.ones(len(rows))
            pull[linked] *= K
            if hc is not None:
                pull[linked] *= np.exp(hc[2] * habit(w[linked], hc[0], hc[1]))
            place_last = L[rows] == k + 1
            u1 = rng.random(len(rows))
            u2 = rng.random(len(rows)) * 0.999999999
            out = np.empty(len(rows), dtype=int)
            for place, sel in (("last", place_last), ("mid", ~place_last)):
                if not sel.any():
                    continue
                e = prev_end[sel]
                a = sq[place][e] * pull[sel]
                pq = a / (a + sn[place][e])
                isq = u1[sel] < pq
                idx = np.empty(sel.sum(), dtype=int)
                for ee in range(5):
                    r = e == ee
                    if r.any():
                        rq, rn = r & isq, r & ~isq
                        idx[rq] = np.searchsorted(cq[place][ee], u2[sel][rq])
                        idx[rn] = np.searchsorted(cn[place][ee], u2[sel][rn])
                out[sel] = idx
            words[rows, k] = out
        lines, wout = [], []
        for i, n in enumerate(L):
            line = [self.vocab[j] for j in words[i, :n]]
            w = widths[i].copy()
            for k in range(1, n):
                if not lay.sure[i][k - 1] or line[k - 1][-1] != "y" or line[k][0] != "o":
                    continue
                r = rate
                if hx is not None:
                    r = r + float(np.clip(hx[2] * (hx[0] - hx[1] * (np.clip(w[k - 1], 0.3, 3.5) - W0)), 0.0, 1.0))
                if r > 0 and rng.random() < r:
                    line[k] = ("q",) + line[k]
            if delta:
                for k in range(1, n):
                    if lay.sure[i][k - 1] and line[k - 1][-1] == "y" and line[k][0] == "q":
                        w[k - 1] = max(0.2, w[k - 1] - delta)
            lines.append(line)
            wout.append(np.where(lay.sure[i], w, np.nan))
        return lines, wout
