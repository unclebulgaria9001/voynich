"""Round 19, the salt loop (SALT-PLAN.md): the shared machinery. Nothing in this file loads a page; it works on
whatever book (leaf -> pages -> paragraphs -> words) and structure it is given.

THE IDEA. A "salt" is a number that changes from one unit of the book to the next (sheet, leaf, page or paragraph)
and is mixed with a fixed method, so that no single key fits the whole text. We cannot read the text, so the score
must not need a language. It uses ALIGNMENT: if the units were written with different settings of one device, then
undoing the right transformation, set by the right salt, should make the units' spelling statistics agree better.

THE SCORE (no language needed). For two units u and v, their likeness is the sheet test's sign measures
(sheet_core): 1 - Jensen-Shannon divergence between their shares of first signs of words, of last signs of words and
of all signs, each divided by its spread over the untransformed pairs of the same grain, then averaged over the three.
(The sheet test's fourth measure, words in common, is left out: it cannot be added up part by part, which the loop
needs for speed, and it carried almost none of the sheet effect: +0.001 against +0.013 to +0.021.)
"Disagreement" is minus the mean likeness over the pairs of units in the same stratum (section, Currier style,
scribe). The FALL for one combination = mean likeness after undoing T(setting of each unit) minus before.

TRANSFORMATION TYPES, each indexed by a setting k worked out from the salt s:
  T1 disc: a cyclic shift of a fixed ordered alphabet of the style's 20 commonest signs by d*k places
     (orders: freq, f57v, eva; direction d = +1 or -1); k = s mod m, or s mod 20 ("raw"). 3 x 2 x 8 = 48.
  T2 table row: row k of a fixed reciprocal table (row 0 leaves the signs alone; row r, 1 to 10, swaps the first and
     second half of the ordered alphabet with offset r - 1, each sign with one partner); k = (s mod m) mod 11, or
     s mod 11 ("raw"). 3 orders x 8 = 24.
  T3 switch: the known page-level spelling switches (src/pagetail_run.py): -ain/-aiin, one e/two e before -dy or -y,
     first k/t, first ch/sh, or all four at once, flipped in units whose k = s mod m is in the upper half
     (k >= m/2). 5 x 7 = 35.
  T4 swap: a swap of two of the style's 6 commonest signs (15 swaps), flipped in units whose k = s mod m is in the
     upper half, m in 2, 3, 4. 15 x 3 = 45.
  152 combinations for each salt source.

SALT SOURCES and the grain each is applied and scored at (fixed in advance; every value comes from data that is not
the score: position, structure, counts of drawn things, or the first sign of the unit, which is then left out of the
score as an "indicator" written in clear):
  sheet_no (leaf), depth (leaf), gathering (leaf), folio (leaf), lines (page), paragraphs (page),
  page_first (page, first word of the page left out), para_first (paragraph, first word of each paragraph left out),
  stars (page, stars pages only), drawn_flowers (page, herbal pages where two blind counters gave the same number).
  Leaf grain: whole leaves are the units; page grain: pages; paragraph grain: paragraphs of at least MIN_PARA words
  after the indicator, each compared with PARTNERS fixed partners (seeded) from other pages of its stratum.

STATISTIC. For each combination c, fall_c is worked out on the real salts and on P shuffled salts. Shuffled salts
(null a): inside each stratum, whole SHEETS swap their salts (a sheet's leaves, pages and paragraphs take the salts
of another sheet with the same number of usable leaves, leaf by leaf, page by page, paragraph by paragraph, wrapping
round if counts differ). z_c = (fall_c - m_c) / s_c, where m_c and s_c are the mean and spread of the P + 1 falls,
the REAL ONE INCLUDED. (Leaving the real one out treats it differently from the shuffles and gave 13 to 23 false
alarms in 100 in the pilot.) The loop's statistic is the max of z_c over all combinations.
p = (1 + shuffles whose max z is at or above the real max z) / (1 + P).
NAMING (only for reading a lead): among combinations whose real z reaches the 95th percentile of the shuffles' max z,
the one with the largest fall.
FALL FLOOR: a lead also needs the named combination's fall to be at least FALL_FLOOR: after undoing, the units must
agree about as well as they do as written. On made-up books with no salt every p <= 0.05 had a fall under -3.8 (the
undoing did great harm, only less than shuffled salts do). Added after the confirm stage; it can only remove leads.
FAR CHECK: the named combination's own p worked out again only on pairs of units in different gatherings (does the setting
come back far away, or only follow a slow drift?).
Null (b): the same loop on made-up books with the real structure and no salt (src/salt_plant.py). Its p values set the
pass mark: the lower of 0.05 and the p that 1 in 20 books reach, in the worst kind of no-salt book. (A bar on p, not
on z, because z depends on the number of shuffles.)
"""
import itertools

import numpy as np

K = 20
ORDERS = ["freq", "f57v", "eva"]
MODULI = [2, 3, 4, 5, 6, 8, 12]
T1_MOD = MODULI + ["raw"]
T2_MOD = MODULI + ["raw"]
T3_MOD = MODULI
T4_MOD = [2, 3, 4]
T4_TOP = 6
N_ROWS = 11
SWITCHES = ["-ain/-aiin", "one e/two e", "k/t", "ch/sh", "all four"]
TYPES = ["T1 disc", "T2 table row", "T3 switch", "T4 swap"]
SOURCES = [("sheet_no", "leaf"), ("depth", "leaf"), ("gathering", "leaf"), ("folio", "leaf"),
           ("lines", "page"), ("paragraphs", "page"), ("page_first", "page_noind"), ("para_first", "para_noind"),
           ("stars", "page"),
           ("drawn_flowers", "page")]
SOURCE_NAMES = [s for s, _ in SOURCES]
GRAIN = dict(SOURCES)
DRAWN = ["drawn_flowers"]
COUNT_SOURCES = ["lines", "paragraphs", "stars"] + DRAWN
GRAINS = ["leaf", "page", "page_noind", "para_noind"]
MIN_PARA = 8
PARTNERS = 8
PAIR_SEED = 19019
ALPHA = 0.05
POWER_GATE = 0.6
FALL_FLOOR = -1.0


def combos_for(t):
    """The fixed combinations of one transformation type (for one salt source)."""
    if t == "T1 disc":
        return [{"order": o, "dir": d, "m": m} for o in ORDERS for d in (1, -1) for m in T1_MOD]
    if t == "T2 table row":
        return [{"order": o, "m": m} for o in ORDERS for m in T2_MOD]
    if t == "T3 switch":
        return [{"switch": j, "m": m} for j in range(len(SWITCHES)) for m in T3_MOD]
    return [{"swap": w, "m": m} for w in itertools.combinations(range(T4_TOP), 2) for m in T4_MOD]


def loop_size(sources=SOURCE_NAMES, types=TYPES):
    return len(sources) * sum(len(combos_for(t)) for t in types)


# ------------------------------------------------------------------------------------------- word transformations
def flip_tail(w):
    if w[-3:] == ("a", "i", "n") and (len(w) < 4 or w[-4] != "i"):
        return w[:-3] + ("a", "i", "i", "n")
    if w[-4:] == ("a", "i", "i", "n") and (len(w) < 5 or w[-5] != "i"):
        return w[:-4] + ("a", "i", "n")
    return w


def flip_e(w):
    for end in (("d", "y"), ("y",)):
        n = len(end)
        if w[-n:] == end:
            body = w[:-n]
            k = 0
            while k < len(body) and body[-1 - k] == "e":
                k += 1
            if k == 1:
                return body + ("e",) + end
            if k == 2:
                return body[:-1] + end
            return w
    return w


def _flip_first(a, b):
    def f(w):
        for i, x in enumerate(w):
            if x == a:
                return w[:i] + (b,) + w[i + 1:]
            if x == b:
                return w[:i] + (a,) + w[i + 1:]
        return w
    return f


FLIPS = [flip_tail, flip_e, _flip_first("k", "t"), _flip_first("ch", "sh")]


def flip_switch(w, j):
    if j < 4:
        return FLIPS[j](w)
    for f in FLIPS:
        w = f(w)
    return w


class Alphabet:
    """One Currier style's canonical sign index (frequency order, 0..19; 20 = any other sign) and its maps."""

    def __init__(self, orders, ranking):
        self.top = orders["freq"]
        self.ci = {g: i for i, g in enumerate(self.top)}
        self.ordc = {o: [self.ci[g] for g in orders[o]] for o in ORDERS}
        self.orders = orders
        self.rank = {g: i for i, g in enumerate(ranking)}
        self.nrank = len(ranking)

    def idx(self, g):
        return self.ci.get(g, K)

    # source-index arrays (new[x] = old[src[x]]) on the 21 canonical places
    def src_shift(self, o, delta):
        oc = self.ordc[o]
        src = np.arange(K + 1)
        for i in range(K):
            src[oc[(i + delta) % K]] = oc[i]
        return src

    def src_row(self, o, r):
        src = np.arange(K + 1)
        if r == 0:
            return src
        oc = self.ordc[o]
        h = K // 2
        for i in range(h):
            a, b = oc[i], oc[h + (i + r - 1) % h]
            src[a], src[b] = b, a
        return src

    @staticmethod
    def src_swap(w):
        src = np.arange(K + 1)
        src[w[0]], src[w[1]] = w[1], w[0]
        return src

    # sign maps on words (forward transformation, used to plant)
    def word_map(self, src):
        """Sign -> sign map that moves the count at canonical place src[x] to place x (feature map new = old[src])."""
        inv = {}
        for x in range(K):
            inv[self.top[src[x]]] = self.top[x]
        return inv

    def first_rank(self, w):
        return self.rank.get(w[0], self.nrank) if w else -1


def map_words(words, mp):
    return [tuple(mp.get(g, g) for g in w) for w in words]


# ----------------------------------------------------------------------------------------------------- structure
class Skeleton:
    """The book's structure (data/salt/salt_structure.json): leaves, pages, paragraphs, strata, sheets, units, pairs."""

    def __init__(self, struct):
        self.struct = struct
        self.leaves = struct["leaves"]
        self.alpha = {s: Alphabet(struct["orders"][s], struct["ranking"][s]) for s in struct["orders"]}
        self.paras = []                       # flat: (leaf i, page j, para q)
        self.page_list = []                   # (leaf i, page j)
        self.first_para_of_page = {}
        self.first_para_of_leaf = {}
        for i, l in enumerate(self.leaves):
            for j, p in enumerate(l["pages"]):
                self.page_list.append((i, j))
                for q, n in enumerate(p["paragraph_words"]):
                    if q == 0:
                        self.first_para_of_page[(i, j)] = len(self.paras)
                        if j == 0:
                            self.first_para_of_leaf[i] = len(self.paras)
                    self.paras.append((i, j, q))
        self.para_id = {t: k for k, t in enumerate(self.paras)}
        self.n_para = len(self.paras)
        # sheets inside strata
        self.strata = sorted({l["stratum"] for l in self.leaves})
        self.sheets = {}                      # stratum -> list of sheets, each a list of leaf indices by position
        for s in self.strata:
            by = {}
            for i, l in enumerate(self.leaves):
                if l["stratum"] == s:
                    by.setdefault(l["sheet"], []).append(i)
            self.sheets[s] = [sorted(v, key=lambda i: self.leaves[i]["position_in_quire"]) for _, v in sorted(by.items())]
        self._units()
        self._pairs()

    def _units(self):
        """Per grain: units as (paragraph ids summed, paragraph ids whose first word is taken away, anchor para id)."""
        L = self.leaves
        self.units = {}
        u = []
        for i, l in enumerate(L):
            ids = [k for k, t in enumerate(self.paras) if t[0] == i]
            u.append({"plus": ids, "minus": [], "anchor": self.first_para_of_leaf[i], "leaf": i,
                      "stratum": l["stratum"]})
        self.units["leaf"] = u
        for g in ("page", "page_noind"):
            u = []
            for (i, j) in self.page_list:
                ids = [k for k, t in enumerate(self.paras) if t[0] == i and t[1] == j]
                first = self.first_para_of_page[(i, j)]
                u.append({"plus": ids, "minus": [first] if g == "page_noind" else [], "anchor": first,
                          "leaf": i, "page": j, "stratum": L[i]["stratum"]})
            self.units[g] = u
        u = []
        for k, (i, j, q) in enumerate(self.paras):
            if L[i]["pages"][j]["paragraph_words"][q] - 1 >= MIN_PARA:
                u.append({"plus": [k], "minus": [k], "anchor": k, "leaf": i, "page": j, "stratum": L[i]["stratum"]})
        self.units["para_noind"] = u

    def _pairs(self):
        rng = np.random.default_rng(PAIR_SEED)
        self.pairs = {}
        for g, us in self.units.items():
            pr = set()
            for a in range(len(us)):
                for b in range(a + 1, len(us)):
                    if us[a]["stratum"] != us[b]["stratum"]:
                        continue
                    if g != "para_noind":
                        pr.add((a, b))
            if g == "para_noind":
                for a in range(len(us)):
                    cand = [b for b in range(len(us)) if b != a and us[b]["stratum"] == us[a]["stratum"]
                            and (us[b]["leaf"], us[b]["page"]) != (us[a]["leaf"], us[a]["page"])]
                    if not cand:
                        continue
                    for b in rng.choice(cand, size=min(PARTNERS, len(cand)), replace=False):
                        pr.add((min(a, int(b)), max(a, int(b))))
            pr = sorted(pr)
            self.pairs[g] = (np.array([p[0] for p in pr]), np.array([p[1] for p in pr]))

    def style_of_unit(self, g):
        return [self.leaves[u["leaf"]]["style"] for u in self.units[g]]

    def summary(self):
        return {"leaves": len(self.leaves), "pages": len(self.page_list), "paragraphs": self.n_para,
                "units": {g: len(v) for g, v in self.units.items()},
                "pairs": {g: int(len(v[0])) for g, v in self.pairs.items()},
                "sheets per stratum": {s: len(v) for s, v in self.sheets.items()}}

    # ------------------------------------------------------------------------------------------- shuffled salts
    def perm_anchors(self, P, rng):
        """(P+1) x units arrays of flat paragraph ids whose salt each unit takes; row 0 = its own (the real salts)."""
        out = {g: np.zeros((P + 1, len(us)), dtype=int) for g, us in self.units.items()}
        for g, us in self.units.items():
            out[g][0] = [u["anchor"] for u in us]
        L = self.leaves
        for q in range(1, P + 1):
            mapping = {}                                      # leaf i -> leaf it takes salts from
            for s, sheets in self.sheets.items():
                groups = {}
                for sh in sheets:
                    groups.setdefault(len(sh), []).append(sh)
                for n, shs in groups.items():
                    order = rng.permutation(len(shs))
                    for a, b in zip(shs, [shs[x] for x in order]):
                        for j, i in enumerate(a):
                            mapping[i] = b[j % len(b)]
            for g, us in self.units.items():
                row = out[g][q]
                for x, u in enumerate(us):
                    i2 = mapping[u["leaf"]]
                    if g == "leaf":
                        row[x] = self.first_para_of_leaf[i2]
                        continue
                    np2 = len(L[i2]["pages"])
                    j2 = u["page"] % np2
                    if g in ("page", "page_noind"):
                        row[x] = self.first_para_of_page[(i2, j2)]
                    else:
                        qq = self.paras[u["anchor"]][2] % len(L[i2]["pages"][j2]["paragraph_words"])
                        row[x] = self.para_id[(i2, j2, qq)]
        return out


# --------------------------------------------------------------------------------------------------------- salts
def salts(book, skel, drawn=None):
    """Salt value of every flat paragraph, for every source (-1 = no value). book: leaf name -> pages -> paras -> words.
    drawn: optional {source: {page name: value}} for the drawn-count slots."""
    L = skel.leaves
    out = {s: np.full(skel.n_para, -1, dtype=int) for s in SOURCE_NAMES}
    for k, (i, j, q) in enumerate(skel.paras):
        l = L[i]
        p = l["pages"][j]
        a = skel.alpha[l["style"]]
        out["sheet_no"][k] = l["sheet_no"]
        out["depth"][k] = l["depth"]
        out["gathering"][k] = l["quire"]
        out["folio"][k] = l["folio"]
        out["lines"][k] = p["lines"]
        out["paragraphs"][k] = len(p["paragraph_words"])
        out["page_first"][k] = a.first_rank(book[l["leaf"]][j][0][0])
        out["para_first"][k] = a.first_rank(book[l["leaf"]][j][q][0])
        if p.get("stars") is not None:
            out["stars"][k] = p["stars"]
        for s in DRAWN:
            if drawn and s in drawn and p["page"] in drawn[s]:
                out[s][k] = drawn[s][p["page"]]
    return out


# ------------------------------------------------------------------------------------------------------ features
def _feat(words, a):
    v = np.zeros(3 * (K + 1))
    for w in words:
        if not w:
            continue
        v[a.idx(w[0])] += 1
        v[K + 1 + a.idx(w[-1])] += 1
        for g in w:
            v[2 * (K + 1) + a.idx(g)] += 1
    return v


def para_features(book, skel):
    """Per variant (0 = as written, 1..5 = switch j-1 flipped): features of each paragraph and of its first word."""
    nv = 1 + len(SWITCHES)
    F = np.zeros((nv, skel.n_para, 3 * (K + 1)))
    G = np.zeros((nv, skel.n_para, 3 * (K + 1)))
    memo = {}
    for k, (i, j, q) in enumerate(skel.paras):
        l = skel.leaves[i]
        a = skel.alpha[l["style"]]
        ws = book[l["leaf"]][j][q]
        for v in range(nv):
            if v == 0:
                tw = ws
            else:
                tw = []
                for w in ws:
                    key = (w, v)
                    if key not in memo:
                        memo[key] = flip_switch(w, v - 1)
                    tw.append(memo[key])
            F[v, k] = _feat(tw, a)
            G[v, k] = _feat(tw[:1], a)
    return F, G


def unit_features(F, G, skel, g):
    us = skel.units[g]
    X = np.zeros((F.shape[0], len(us), F.shape[2]))
    for x, u in enumerate(us):
        X[:, x] = F[:, u["plus"]].sum(1) - (G[:, u["minus"]].sum(1) if u["minus"] else 0.0)
    return X


def _norm(X):
    out = np.empty_like(X, dtype=float)
    for b in range(3):
        sl = slice(b * (K + 1), (b + 1) * (K + 1))
        s = X[..., sl].sum(-1, keepdims=True)
        out[..., sl] = X[..., sl] / np.maximum(s, 1e-12)
    return out


def _jsd_blocks(P, Q):
    """1 - JSD (base 2) on each of the three blocks; P, Q (..., 63) normalised blockwise. -> (..., 3)."""
    M = 0.5 * (P + Q)
    with np.errstate(divide="ignore", invalid="ignore"):
        a = np.where(P > 0, P * np.log2(P / M), 0.0)
        b = np.where(Q > 0, Q * np.log2(Q / M), 0.0)
    t = a + b
    return np.stack([1.0 - 0.5 * t[..., k * (K + 1):(k + 1) * (K + 1)].sum(-1) for k in range(3)], -1)


def _gather(X, styles, srcs):
    """Apply per-style 21-place source arrays to (units, 63) rows."""
    Y = np.empty_like(X)
    for s, src in srcs.items():
        rows = [i for i, t in enumerate(styles) if t == s]
        if rows:
            idx = np.concatenate([src, src + K + 1, src + 2 * (K + 1)])
            Y[rows] = X[rows][:, idx]
    return Y


# --------------------------------------------------------------------------------------------------------- tables
class Tables:
    """Likeness of every pair of units under every pair of unit states, per grain (cheap look-ups for the loop).

    1 - JSD(P, Q) = 1 - H((P + Q) / 2) + (H(P) + H(Q)) / 2 on each block, and a sign-for-sign change does not change a
    unit's own entropy H, so only the entropy of the mixture is worked out for each state pair."""

    def __init__(self, book, skel, types=TYPES):
        self.skel = skel
        F, G = para_features(book, skel)
        self.t = {}
        for g in GRAINS:
            pu, pv = skel.pairs[g]
            if len(pu) == 0:
                continue
            Xall = _norm(unit_features(F, G, skel, g))
            Hall = _entropy(Xall)
            X, H = Xall[0], Hall[0]
            styles = skel.style_of_unit(g)
            Xu = X[pu]

            def raw(A, HA, B, HB):
                return 1.0 - _entropy(0.5 * (A + B)) + 0.5 * (HA + HB)

            raw0 = raw(Xu, H[pu], X[pv], H[pv])
            sd = raw0.std(0)
            sd[sd <= 0] = 1.0

            def sim(A, HA, B, HB):
                return (raw(A, HA, B, HB) / sd).mean(-1)

            base = sim(Xu, H[pu], X[pv], H[pv])
            T1 = {}
            for o in (ORDERS if TYPES[0] in types else []):
                arr = np.zeros((len(pu), K))
                for d in range(K):
                    Y = _gather(X, styles, {s: a.src_shift(o, d) for s, a in skel.alpha.items()})
                    arr[:, d] = sim(Xu, H[pu], Y[pv], H[pv])
                T1[o] = arr
            T2 = {}
            for o in (ORDERS if TYPES[1] in types else []):
                rows = {s: [a.src_row(o, r) for r in range(N_ROWS)] for s, a in skel.alpha.items()}
                arr = np.zeros((len(pu), N_ROWS, N_ROWS))
                done = {}
                for r in range(N_ROWS):
                    for r2 in range(N_ROWS):
                        # undo u by row r and v by row r2 = compare u with (row r after row r2) applied to v
                        srcs = {s: rows[s][r2][rows[s][r]] for s in rows}
                        key = tuple(np.concatenate([srcs[s] for s in sorted(srcs)]))
                        if key not in done:
                            Y = _gather(X, styles, srcs)
                            done[key] = sim(Xu, H[pu], Y[pv], H[pv])
                        arr[:, r, r2] = done[key]
                T2[o] = arr
            T3 = []
            for j in range(len(SWITCHES)):
                Xf, Hf = Xall[1 + j], Hall[1 + j]
                arr = np.zeros((len(pu), 2, 2))
                for fa, A, HA in ((0, X, H), (1, Xf, Hf)):
                    for fb, B, HB in ((0, X, H), (1, Xf, Hf)):
                        arr[:, fa, fb] = sim(A[pu], HA[pu], B[pv], HB[pv])
                T3.append(arr)
            T4 = {}
            for w in itertools.combinations(range(T4_TOP), 2):
                Xs = _gather(X, styles, {s: Alphabet.src_swap(w) for s in skel.alpha})
                arr = np.zeros((len(pu), 2, 2))
                arr[:, 0, 0] = base
                arr[:, 1, 1] = base
                arr[:, 0, 1] = sim(Xu, H[pu], Xs[pv], H[pv])
                arr[:, 1, 0] = sim(Xs[pu], H[pu], X[pv], H[pv])
                T4[w] = arr
            self.t[g] = {"base": base, "T1": T1, "T2": T2, "T3": T3, "T4": T4, "pu": pu, "pv": pv}


def _entropy(X):
    """Entropy (base 2) of each of the three blocks of normalised rows. (..., 63) -> (..., 3)."""
    Lg = np.zeros_like(X)
    np.log2(X, out=Lg, where=X > 0)
    t = -(X * Lg)
    return t.reshape(t.shape[:-1] + (3, K + 1)).sum(-1)


# ----------------------------------------------------------------------------------------------------------- loop
def _k(s, m, raw_mod):
    mm = raw_mod if m == "raw" else m
    return np.where(s >= 0, s % mm, -1)


def combo_falls(tab, t, c, S):
    """S: (P+1, units) salts (-1 none). -> (P+1,) falls of this combination."""
    pu, pv = tab["pu"], tab["pv"]
    pidx = np.arange(len(pu))[None, :]
    base = tab["base"].mean()
    if t == "T1 disc":
        k = _k(S, c["m"], K)
        a = np.where(k >= 0, (c["dir"] * k) % K, 0)
        d = (a[:, pu] - a[:, pv]) % K
        v = tab["T1"][c["order"]][pidx, d]
    elif t == "T2 table row":
        k = _k(S, c["m"], N_ROWS)
        r = np.where(k >= 0, k % N_ROWS, 0)
        v = tab["T2"][c["order"]][pidx, r[:, pu], r[:, pv]]
    else:
        m = c["m"]
        k = _k(S, m, m)
        f = (k >= m / 2.0).astype(int)
        arr = tab["T3"][c["switch"]] if t == "T3 switch" else tab["T4"][tuple(c["swap"])]
        v = arr[pidx, f[:, pu], f[:, pv]]
    return v.mean(1) - base


def _z(f):
    sd = f.std()
    return (f - f.mean()) / sd if sd > 1e-12 else np.zeros_like(f)


def far_table(tab, skel, g):
    """The same look-up tables cut down to pairs of units in different gatherings."""
    q = np.array([skel.leaves[u["leaf"]]["quire"] for u in skel.units[g]])
    keep = q[tab["pu"]] != q[tab["pv"]]
    cut = lambda v: {k: x[keep] for k, x in v.items()} if isinstance(v, dict) else (
        [x[keep] for x in v] if isinstance(v, list) else v[keep])
    return {k: cut(v) for k, v in tab.items()}


def _plain(c):
    return {k: (list(v) if isinstance(v, tuple) else v) for k, v in c.items()}


def run_loop(tables, skel, salt, anchors, sources=SOURCE_NAMES, types=TYPES, planted=None):
    """The whole loop on one book. -> max z, p, the named combination, its far-pairs z, and (if planted is given)
    whether the named one is the planted type and source, or an exactly equal combination."""
    P1 = next(iter(anchors.values())).shape[0]
    top = np.full(P1, -np.inf)
    rec = []
    for s in sources:
        g = GRAIN[s]
        S = salt[s][anchors[g]]
        for t in types:
            for c in combos_for(t):
                fall = combo_falls(tables.t[g], t, c, S)
                z = _z(fall)
                top = np.maximum(top, z)
                rec.append((float(z[0]), float(fall[0]), t, s, _plain(c)))
    p = float((1 + np.sum(top[1:] >= top[0] - 1e-9)) / P1)
    crit = float(np.percentile(top[1:], 95))
    ok = [r for r in rec if r[0] >= crit] or [max(rec, key=lambda r: r[0])]
    z, fall, t, s, c = max(ok, key=lambda r: r[1])
    far = _z(combo_falls(far_table(tables.t[GRAIN[s]], skel, GRAIN[s]), t, c, salt[s][anchors[GRAIN[s]]]))
    out = {"max_z": float(top[0]), "p": p, "named": {"type": t, "source": s, "combo": c, "z": z, "fall": fall},
           "far_p": float((1 + np.sum(far[1:] >= far[0] - 1e-9)) / P1)}
    if planted is not None:
        pr = [r for r in rec if r[2] == planted["type"] and r[3] == planted["source"] and r[4] == planted["combo"]]
        out["planted_z"], out["planted_fall"] = (pr[0][0], pr[0][1]) if pr else (None, None)
        equal = bool(pr) and pr[0][0] >= crit and pr[0][1] >= fall - 1e-9
        out["right_source"] = bool(s == planted["source"] or equal)
        out["right"] = bool((s == planted["source"] and t == planted["type"]) or equal)
    return out


def is_lead(p, fall, p_mark):
    return p <= p_mark + 1e-9 and fall >= FALL_FLOOR


def verdict(p, fall, far_p, p_mark, power):
    """Fixed reading rule. far_p only adds a warning; it never turns a nothing into a lead."""
    if power < POWER_GATE:
        return "cannot tell"
    if not is_lead(p, fall, p_mark):
        return "nothing"
    return "lead" if far_p <= ALPHA else "lead, but slow drift is not ruled out"


# --------------------------------------------------------------------------------------------------------- plant
def forward_book(book, skel, salt, t, c, source, salted_leaves):
    """Apply T(salt) of the planted combination to the words of salted leaves (indicator words left alone)."""
    out = {l: [[list(p) for p in pg] for pg in pages] for l, pages in book.items()}
    for k, (i, j, q) in enumerate(skel.paras):
        if i not in salted_leaves:
            continue
        s = salt[source][k]
        if s < 0:
            continue
        l = skel.leaves[i]
        a = skel.alpha[l["style"]]
        ws = out[l["leaf"]][j][q]
        keep = 0
        if source == "para_first" or (source == "page_first" and q == 0):
            keep = 1
        if t == "T1 disc":
            kk = s % (K if c["m"] == "raw" else c["m"])
            mp = a.word_map(a.src_shift(c["order"], (c["dir"] * kk) % K))
            new = map_words(ws[keep:], mp)
        elif t == "T2 table row":
            kk = (s % (N_ROWS if c["m"] == "raw" else c["m"])) % N_ROWS
            mp = a.word_map(a.src_row(c["order"], kk))
            new = map_words(ws[keep:], mp)
        else:
            m = c["m"]
            if (s % m) < m / 2.0:
                continue
            if t == "T3 switch":
                new = [flip_switch(w, c["switch"]) for w in ws[keep:]]
            else:
                mp = a.word_map(Alphabet.src_swap(tuple(c["swap"])))
                new = map_words(ws[keep:], mp)
        out[l["leaf"]][j][q] = ws[:keep] + new
    return out
