"""The mild salt (MILD-PLAN.md): made-up books only.

A made-up book copies the real structure (data/salt/salt_structure.json: 55 leaves, 35 sheets, 4 groups, words per leaf).
Every word is drawn from its writing style's pooled word list (sheet_plant.word_lists), so no real leaf's own words or
leans enter. Real pages are never scored here.

A leaf's word shares: f(w) * exp(sigma * own random word habit(w) + sum over choices of x[leaf, choice] * (+1/2 or -1/2)).
x is the leaf's planned lean, in log-odds: x = SIZE[style, choice] * size * (sqrt(share) * sheet part +
sqrt(1 - share) * leaf part). SIZE is worked out from published spreads only (results/pagetail.json). The leaf part is
always a bell curve. The sheet part has average 0 and spread 1 in every kind of book except 'none':
  none      no sheet part (the leaf part takes all the spread)
  smooth    bell curve
  drift5, drift20   half the sheet part slides along the book, alike as exp(-folios apart / 5 or 20); half bell curve
  even      flat spread: every value between two ends equally likely, no clumps
  linked    bell curve whose four choices are linked to each other exactly as K settings would link them (added after the
            first limit run: settings also link the choices, and a link alone is not a salt)
  tails     bell curve with more extreme sheets (Student t, 5 degrees of freedom)
  settings  K fixed settings, each a list of four on/off choices, dealt to sheets in near-equal numbers at random over the
            book. With half = True only half of each group's sheets carry one, the rest are smooth
own = variance of the leaf part; by default 1 - share. If the rest of the variation belongs to single pages and not to
leaves, a leaf averages two pages and own is half that (the kinder case, added after the first limit run).
copied = share of words written without regard to the lean.

    python -I src/mild_plant.py --calibrate
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mild_core as mc
import pagetail_run as pt
import sheet_plant as sp

ROOT = Path(__file__).resolve().parent.parent
SIGMA = 0.45
SMOOTH = ["none", "smooth", "drift5", "drift20", "even", "tails", "linked"]
FN = [pt.SWITCHES[c] for c in mc.CHOICES]


class Maker:
    def __init__(self):
        self.skel = mc.skeleton(json.loads((ROOT / "data/salt/salt_structure.json").read_text(encoding="utf-8")))
        self.lists = sp.word_lists()
        self.fields = {s: sp.FieldMaker(self.lists[s][0]) for s in self.lists}
        self.half, self.stem, self.slope = {}, {}, np.zeros((2, 4))
        pub = json.loads((ROOT / "results/pagetail.json").read_text(encoding="utf-8"))["switches"]
        self.excess = np.zeros((2, 4))
        for r in pub:
            self.excess["AB".index(r["language"]), mc.CHOICES.index(r["switch"])] = np.sqrt(
                r["spread of page rates (sd)"] ** 2 - r["spread expected from stem mix and chance (sd)"] ** 2)
        for si, s in enumerate("AB"):
            words, f = self.lists[s]
            H = np.zeros((len(words), 4))
            self.stem[s] = []
            for j, fn in enumerate(FN):
                ids = {}
                st = np.full(len(words), -1)
                for i, w in enumerate(words):
                    r = fn(w)
                    if r:
                        st[i] = ids.setdefault(r[0], len(ids))
                        H[i, j] = r[1] - 0.5
                self.stem[s].append((st, len(ids)))
                m = np.zeros((len(ids), 2))
                k = st >= 0
                np.add.at(m, (st[k], (H[k, j] > 0).astype(int)), f[k])
                n = m.sum(1)
                self.slope[si, j] = (m[:, 0] * m[:, 1] / n).sum() / n.sum()
            self.half[s] = H
        self.size = self.excess / self.slope                   # log-odds spread, first guess
        # made-up smooth books then came out at about 80 to 95% of the published spread, so the size is raised to match it
        rng = np.random.default_rng(27)
        got = np.sqrt(np.mean([leaf_spread(self.counts(self.sheet_part("smooth", rng)[0], "smooth", 1.0, 0.4, 0.1, rng),
                                           self) ** 2 for _ in range(60)], 0))
        self.size = self.size * np.clip(self.excess / got, 1.0, 1.6)

    def settings(self, K, rng):
        while True:
            c = rng.integers(0, 2, size=(K, 4)).astype(float)
            if len({tuple(x) for x in c}) == K and (c.std(0) > 0).all():
                return (c - c.mean(0)) / c.std(0)

    def sheet_part(self, kind, rng, K=3, half=False, centres=None):
        S = self.skel["S"]
        z = rng.standard_normal((S, 4))
        if kind == "none":
            return np.zeros((S, 4)), None
        if kind == "even":
            z = rng.uniform(-np.sqrt(3), np.sqrt(3), size=(S, 4))
        if kind == "tails":
            z = rng.standard_t(5, size=(S, 4)) / np.sqrt(5 / 3)
        if kind == "linked":
            c = self.settings(K, rng) if centres is None else centres
            z = rng.standard_normal((S, K)) @ c / np.sqrt(K)
        if kind.startswith("drift"):
            d = np.abs(self.skel["folio"][:, None] - self.skel["folio"][None])
            R = np.exp(-d / float(kind[5:])) + 1e-9 * np.eye(S)
            z = np.sqrt(0.5) * z + np.sqrt(0.5) * np.linalg.cholesky(R) @ rng.standard_normal((S, 4))
        which = None
        if kind == "settings":
            which = rng.permutation(np.arange(S) % K)
            c = self.settings(K, rng) if centres is None else centres
            x = c[which]
            if half:
                keep = np.zeros(S, bool)
                g = self.skel["G"].argmax(1)
                for h in range(g.max() + 1):
                    i = np.where(g == h)[0]
                    keep[rng.choice(i, size=int(round(len(i) / 2)), replace=False)] = True
                x = np.where(keep[:, None], x, z)
            z = x
        return z, which

    def counts(self, sheet, kind, size, share, copied, rng, own=None):
        """Sheet part -> counts of the two forms per leaf and stem."""
        sk = self.skel
        a = 0.0 if kind == "none" else share
        x = np.sqrt(a) * sheet[sk["leaf_sheet"]] + np.sqrt((1 - a) if own is None else own)             * rng.standard_normal((sk["L"], 4))
        x = x * self.size[sk["leaf_style"]] * size
        out = {}
        for s, idx in sk["style_idx"].items():
            f = self.lists[s][1]
            fm = self.fields[s]
            base = np.log(f) + SIGMA * fm.to_words(rng.standard_normal((len(idx), fm.dims())))
            p0 = np.exp(base)
            p1 = np.exp(base + x[idx] @ self.half[s].T)
            p = (1 - copied) * p1 / p1.sum(1, keepdims=True) + copied * p0 / p0.sum(1, keepdims=True)
            N = np.array([rng.multinomial(sk["words"][i], q / q.sum()) for i, q in zip(idx, p)])
            out[s] = []
            for j in range(4):
                st, n = self.stem[s][j]
                c = np.zeros((len(idx), n, 2))
                k = np.where(st >= 0)[0]
                np.add.at(c.transpose(1, 2, 0), (st[k], (self.half[s][k, j] > 0).astype(int)), N[:, k].T)
                out[s].append(c)
        return out

    def book(self, kind, rng, K=3, half=False, size=1.0, share=0.4, copied=0.1, centres=None, own=None):
        z, which = self.sheet_part(kind, rng, K, half, centres)
        y, I = mc.leans(self.counts(z, kind, size, share, copied, rng, own), self.stem, self.skel)
        return y, I, z


def leaf_spread(cnt, mk):
    """Leaf-rate spread beyond stem mix and chance, on made-up counts, in the published measure's units."""
    out = np.zeros((2, 4))
    y, I = mc.leans(cnt, mk.stem, mk.skel)
    for si, s in enumerate("AB"):
        idx = mk.skel["style_idx"][s]
        for j in range(4):
            v = np.average((y[idx, j] - np.average(y[idx, j], weights=I[idx, j])) ** 2, weights=I[idx, j]) \
                - np.mean(1 / I[idx, j].mean())
            out[si, j] = np.sqrt(max(v, 0)) * mk.slope[si, j]
    return out


def main():
    global SIGMA
    mk = Maker()
    np.set_printoptions(precision=3, suppress=True)
    print("choices", mc.CHOICES, "rows A, B")
    print("published spread beyond luck\n", mk.excess, "\nlog-odds spread\n", mk.size)
    rng = np.random.default_rng(1)
    for SIGMA in (0.0, 0.45, 0.9):
        for size in (0.0, 1.0):
            r = [leaf_spread(mk.counts(mk.sheet_part("smooth", rng)[0], "smooth", size, 0.4, 0.1, rng), mk) ** 2
                 for _ in range(12)]
            print("word habit", SIGMA, "size", size, "\n", np.sqrt(np.mean(r, 0)))
    y, I, _ = mk.book("smooth", rng)
    sz = mk.size[mk.skel["leaf_style"]]
    for si in (0, 1):
        k = mk.skel["leaf_style"] == si
        print("AB"[si], "counting noise spread of a leaf / published spread", np.sqrt(np.median(1 / I[k] / sz[k] ** 2, 0)))
    print("far pairs", len(mk.skel["far"]), "two-leaf sheets", len(mk.skel["pairs"]), "sheets", mk.skel["S"])


if __name__ == "__main__":
    main()
