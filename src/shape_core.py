"""Word-shape sheet test (SHAPE-PLAN.md): the shared machinery. Nothing in this file loads any page.

THE QUESTION (no meaning read into any word): the sheet test (SHEET-RESULT.md) found the two leaves of one folded
sheet more alike in spelling habits than leaves on different sheets. Is that likeness still there in features of a
word that NO sign-for-sign swap can change?

SWAP-PROOF FEATURES of a word (signs as loader.glyphs: ch, sh, cth, ckh, cph, cfh one sign each):
  shape   the pattern of repeated signs: each sign is replaced by the order in which it first appears, so
          d-a-i-i-n -> 1-2-3-3-4 and o-k-o-l -> 1-2-1-3. The shape carries the word's length.
  len     the number of signs (1 to 9, longer counted as 9)
  rep     the kind of repeat, without the length: (number of signs that repeat an earlier one: 0, 1, 2 or more;
          whether two neighbouring signs are the same)
RANKED SHARES (also swap-proof): the shares of first signs, of last signs and of all signs, each sorted from the
largest share to the smallest, so that WHICH sign has which share is thrown away:
  rstart, rend, rsigns
Trading any signs one for one (a "swap", k for t everywhere, or a whole mixed alphabet) leaves all six unchanged.

MEASURES. As in the sheet test (src/sheet_core.py), each leaf gives R = 20 random samples of n words (n = the smallest
leaf of its section, style and scribe, capped at 400), drawn once from a fixed seed; sample r of one leaf is compared
with sample r of the other by 1 minus the Jensen-Shannon divergence between the two sets of shares, and the pair's
value is the mean over the 20. Each measure is turned into a standard score over all pairs of leaves that share a
block, and a VALUE is the mean of the standard scores of its measures:
  sign value    start, end, signs, vocab   (the sheet test's own primary value; a swap changes all four)
  shape value   the frozen swap-proof measures, SHAPE_MEASURES below
The statistic is the sheet test's C1 for a value: for every sheet with both leaves in a block of 3 or more leaves, the
pair's value minus the mean value of the block's pairs that are not on one sheet; then the mean over sheets. The
chance test is the sheet test's own: the leaves of each block are shuffled among the block's places.

THE ONE COUNTED TEST: C1 on the shape value, one-sided, p = (1 + shuffles at or above) / (1 + shuffles).
READING RULE (marks fixed from made-up books, see SHAPE-PLAN.md):
  p <= P_HIGH            -> "more than a swap"
  p >= P_LOW             -> "no shape effect"
  otherwise              -> "cannot tell"
"""
import numpy as np

import sheet_core as sc

R = sc.R
LEN_CAP = 9
SIGN_MEASURES = ["start", "end", "signs", "vocab"]
ATOMS = ["len", "shape", "rep", "mlen", "dbl", "anyrep", "rstart", "rend", "rsigns"]
# candidate shape values tried on made-up books (choose stage); the frozen one is SHAPE_VALUE
CANDIDATES = {"len": ["len"], "shape": ["shape"], "rep": ["rep"], "len+rep": ["len", "rep"],
              "len+shape+rep": ["len", "shape", "rep"], "scalars": ["mlen", "dbl", "anyrep"],
              "all": ["len", "shape", "rep", "mlen", "dbl", "anyrep"],
              "ranked": ["rstart", "rend", "rsigns"], "rsigns": ["rsigns"], "rstart+rend": ["rstart", "rend"],
              "shape+ranked": ["len", "shape", "rep", "rstart", "rend", "rsigns"],
              "shape+rsigns": ["shape", "rsigns"]}
SHAPE_VALUE = "shape+ranked"         # frozen after the choose stage (made-up books only)
SHAPE_MEASURES = CANDIDATES[SHAPE_VALUE]
P_HIGH = 0.03
P_LOW = 0.35


def shape_of(w):
    d = {}
    return tuple(d.setdefault(g, len(d)) for g in w)


def rep_class(w):
    extra = min(len(w) - len(set(w)), 2)
    adj = any(a == b for a, b in zip(w, w[1:]))
    return extra * 2 + int(adj)


def read_rule(p):
    if p <= P_HIGH:
        return "more than a swap"
    if p >= P_LOW:
        return "no shape effect"
    return "cannot tell"


class Book:
    """All measures for one book: leaf name -> list of words (sign tuples)."""

    def __init__(self, leaf_words, design, seed, want_sign=True):
        rng = np.random.default_rng(seed)
        names = design["usable leaves"]
        vocab = sorted({w for n in names for w in leaf_words[n]})
        wid = {w: i for i, w in enumerate(vocab)}
        V = len(vocab)
        signs = sorted({g for w in vocab for g in w})
        si = {g: i for i, g in enumerate(signs)}
        K = len(signs)
        first = np.array([si[w[0]] for w in vocab])
        last = np.array([si[w[-1]] for w in vocab])
        length = np.array([min(len(w), LEN_CAP) for w in vocab])
        shapes = {}
        shp = np.array([shapes.setdefault(shape_of(w), len(shapes)) for w in vocab])
        rep = np.array([rep_class(w) for w in vocab])
        dbl = (rep % 2).astype(float)
        anyrep = (rep >= 2).astype(float)
        rawlen = np.array([len(w) for w in vocab], dtype=float)
        SC = None
        if want_sign:
            SC = np.zeros((V, K), dtype=np.float32)
            for i, w in enumerate(vocab):
                for g in w:
                    SC[i, si[g]] += 1

        def shares(idx, size):
            out = np.zeros((R, size))
            for r in range(R):
                out[r] = np.bincount(idx[r], minlength=size)
            return out / out.sum(1, keepdims=True)

        self.prof, self.pres, self.scal = {}, {}, {}
        for name in names:
            ids = np.array([wid[w] for w in leaf_words[name]])
            n = design["n per type"][design["type of leaf"][name]]
            S = ids[np.argsort(rng.random((R, len(ids))), axis=1)[:, :n]]
            p = {"len": shares(length[S], LEN_CAP + 1), "shape": shares(shp[S], len(shapes)),
                 "rep": shares(rep[S], 6)}
            if want_sign:
                p["start"] = shares(first[S], K)
                p["end"] = shares(last[S], K)
                al = SC[S].sum(1).astype(float)
                p["signs"] = al / al.sum(1, keepdims=True)
                for m in ("start", "end", "signs"):
                    p["r" + m] = -np.sort(-p[m], axis=1)
                pr = np.zeros((R, V), dtype=bool)
                for r in range(R):
                    pr[r, S[r]] = True
                self.pres[name] = pr
            self.prof[name] = p
            self.scal[name] = np.array([rawlen[ids].mean(), dbl[ids].mean(), anyrep[ids].mean()])
        self.want_sign = want_sign
        self.design = design

    def matrices(self, values):
        """values: name -> list of measures. Returns name -> leaf x leaf matrix of the value (nan off-block)."""
        d = self.design
        names = d["usable leaves"]
        ix = {n: i for i, n in enumerate(names)}
        pairs = d["within-block pairs"]
        need = sorted({m for ms in values.values() for m in ms})
        raw = {m: np.zeros(len(pairs)) for m in need}
        for k, (a, b) in enumerate(pairs):
            for m in need:
                if m in ("mlen", "dbl", "anyrep"):
                    j = ("mlen", "dbl", "anyrep").index(m)
                    raw[m][k] = -abs(self.scal[a][j] - self.scal[b][j])
                elif m == "vocab":
                    A, B = self.pres[a], self.pres[b]
                    raw[m][k] = np.mean((A & B).sum(1) / (A | B).sum(1))
                else:
                    raw[m][k] = sc.jsd_sim(self.prof[a][m], self.prof[b][m]).mean()
        z = {}
        for m in need:
            sd = raw[m].std()
            z[m] = (raw[m] - raw[m].mean()) / sd if sd > 0 else np.zeros(len(pairs))
        out = {}
        for v, ms in values.items():
            x = sum(z[m] for m in ms) / len(ms)
            M = np.full((len(names), len(names)), np.nan)
            for (a, b), val in zip(pairs, x):
                M[ix[a], ix[b]] = M[ix[b], ix[a]] = val
            out[v] = M
        return out, raw


def c1_tests(tester, mats, n_shuf, seed):
    """C1 for every value in mats, all on the same shuffles. name -> observed, null mean and spread, p."""
    P = tester.perms(n_shuf, np.random.default_rng(seed))
    out = {}
    for v, M in mats.items():
        s = sc.Tester._stat(M, P, tester.c1)
        obs, null = s[0], s[1:]
        out[v] = {"observed": float(obs), "null_mean": float(null.mean()), "null_sd": float(null.std()),
                  "p": float((1 + np.sum(null >= obs - 1e-12)) / (1 + n_shuf)), "pairs": len(tester.c1)}
    return out
