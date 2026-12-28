"""Approach C: search for the cut and the letters together.

A mixed-length verbose cipher writes each letter as a group of 1 to 3 signs, with no marks between groups. This
tool keeps a table group -> letter and alternates two steps:

  Step 1 (cut):     given the table and a 3-letter model of the language, find the best way to cut the sign
                    stream into groups of 1 to 3 signs by dynamic programming (Viterbi). A group not in the table
                    costs a fixed penalty per sign. Each letter read earns a fixed bonus, so that cutting into
                    fewer, longer groups is not rewarded just for producing fewer letters.
  Step 2 (letters): given the cut, improve the table with a hill-climb (numpy) on a 4-letter model.

It repeats from several random starts and keeps the start with the best cut score per sign (this does not use
the answer).

segment(seq, lang, ...) -> list of units (tuples of signs).
segment_with_table(...) also returns the table, so a second half can be cut with the table frozen:
cut_frozen(seq, table, model) -> list of units.
"""
import collections, math, random
import numpy as np

UNK = 26           # index for "group not in the table" and for "start of text"


class Model:
    """3-letter (for the cut) and 4-letter (for the letters) log10 tables built from lang.train."""

    def __init__(self, lang, pen=-1.3, pen_group=-1.0, bonus=0.0, lam=1.0):
        tr = np.frombuffer(lang.train.encode("ascii"), dtype=np.uint8) - 97
        tr = np.minimum(tr, 25).astype(np.int64)
        c1 = np.bincount(tr, minlength=26).astype(float)
        c2 = np.bincount(tr[:-1] * 26 + tr[1:], minlength=26 ** 2).reshape(26, 26).astype(float)
        c3 = np.bincount((tr[:-2] * 26 + tr[1:-1]) * 26 + tr[2:], minlength=26 ** 3).reshape(26, 26, 26).astype(float)
        c4 = np.bincount(((tr[:-3] * 26 + tr[1:-2]) * 26 + tr[2:-1]) * 26 + tr[3:],
                         minlength=26 ** 4).reshape(26, 26, 26, 26).astype(float)
        # Interpolated model: an unseen context falls back on the shorter model, not on "any letter alike".
        # (With plain add-0.1 smoothing an unseen context gives every letter 1/26, and the search learns to
        # send groups to rare letters to reach those cheap unseen contexts.)
        k = 2.0
        p1 = (c1 + 0.5) / (c1.sum() + 13.0)
        p2 = (c2 + k * p1[None, :]) / (c2.sum(1, keepdims=True) + k)
        p3 = (c3 + k * p2[None, :, :]) / (c3.sum(2, keepdims=True) + k)
        p4 = (c4 + k * p3[None, :, :, :]) / (c4.sum(3, keepdims=True) + k)
        uni, bi, tri, self.q4 = np.log10(p1), np.log10(p2), np.log10(p3), np.log10(p4)
        # T3[a, b, c] with index 26 = unknown / start; unknown context backs off to a shorter model
        T = np.zeros((27, 27, 27))
        T[:26, :26, :26] = tri
        T[UNK, :26, :26] = bi[None, :, :][0]
        T[:, UNK, :26] = uni[None, :]
        T[:, :, UNK] = 0.0                     # the penalty for unknown groups is added per sign in the cut
        self.T3 = T
        held = lang.held[:3000]
        h = np.minimum(np.frombuffer(held.encode("ascii"), dtype=np.uint8) - 97, 25).astype(np.int64)
        avg = tri[h[:-2], h[1:-1], h[2:]].mean()
        self.avg_tri = avg
        self.bonus = bonus             # extra score per letter read (0 = plain likelihood)
        self.pen = pen                 # score per sign of a group not in the table
        self.pen_group = pen_group     # extra score per group not in the table
        self.lam = lam                 # weight of the homophone-choice term (log P(group | letter))
        self.uni_w = c1 / c1.sum()


def viterbi(seq, table, model, return_score=False, emit=None):
    """Best cut of seq into groups of 1..3 signs.
    table: dict group(tuple) -> letter index 0..25. emit: dict group -> log10 P(group | its letter)."""
    emit = emit or {}
    n = len(seq)
    T3, bonus, pen = model.T3, model.bonus, model.pen
    NEG = -1e18
    S = [None] * (n + 1)
    S[0] = np.full((27, 27), NEG); S[0][UNK, UNK] = 0.0
    bpL = np.zeros((n + 1, 27, 27), dtype=np.int8)
    bpA = np.zeros((n + 1, 27, 27), dtype=np.int8)
    for i in range(1, n + 1):
        cur = np.full((27, 27), NEG)
        for L in (1, 2, 3):
            j = i - L
            if j < 0: break
            prev = S[j]
            g = tuple(seq[j:i])
            c = table.get(g, UNK)
            gain = (bonus + model.lam * emit.get(g, 0.0)) if c != UNK else pen * L + model.pen_group
            m = prev + T3[:, :, c]                       # (a, b)
            a_best = m.argmax(0)                         # for each b
            val = m[a_best, np.arange(27)] + gain
            better = val > cur[:, c]
            if better.any():
                cur[better, c] = val[better]
                bpL[i, better, c] = L
                bpA[i, better, c] = a_best[better]
        S[i] = cur
    b, c = np.unravel_index(S[n].argmax(), S[n].shape)
    best = S[n][b, c]
    lens = []; i = n
    while i > 0:
        L = int(bpL[i, b, c]); a = int(bpA[i, b, c])
        lens.append(L); i -= L; b, c = a, b
    lens.reverse()
    units = []; p = 0
    for L in lens:
        units.append(tuple(seq[p:p + L])); p += L
    return (units, best) if return_score else units


def _g(x):
    x = np.asarray(x, dtype=float)
    return np.where(x > 0, x * np.log10(np.maximum(x, 1e-300)), 0.0)


class Climber:
    """Hill-climb a unit-type -> letter map on a fixed list of units.

    Objective = 4-letter log10 score of the read text + lam * sum over groups of n_g * log10(n_g / N_letter).
    The second part is the chance of choosing each group for its letter; it is what stops the climb from sending
    many groups to the same few common letters (it equals lam * N * letter entropy, plus a constant)."""

    def __init__(self, units, model, minc=2):
        self.model = model
        cnt = collections.Counter(units)
        self.types = [u for u, k in cnt.items() if k >= minc]
        idx = {u: i for i, u in enumerate(self.types)}
        ids = np.array([idx.get(u, -1) for u in units])
        rows = np.stack([ids[:-3], ids[1:-2], ids[2:-1], ids[3:]], 1)
        rows = rows[(rows >= 0).all(1)]
        self.A, self.w = np.unique(rows, axis=0, return_counts=True)
        self.w = self.w.astype(float)
        self.rows_of = [np.nonzero((self.A == t).any(1))[0] for t in range(len(self.types))]
        self.counts = np.array([cnt[u] for u in self.types], dtype=float)

    def score(self, L):
        A = self.A
        lm = float((self.model.q4[L[A[:, 0]], L[A[:, 1]], L[A[:, 2]], L[A[:, 3]]] * self.w).sum())
        N = np.bincount(L, weights=self.counts, minlength=26)
        return lm - self.model.lam * float(_g(N).sum())

    def climb(self, L, rng, sweeps=40, kicks=6):
        q4 = self.model.q4; lam = self.model.lam
        nT = len(self.types)
        if nT == 0 or len(self.A) == 0: return L, 0.0
        best_L = L.copy(); best = self.score(L)
        ar = np.arange(26)
        for k in range(kicks + 1):
            cur_L = best_L.copy()
            if k > 0:                              # kick: re-draw a few letters at random, then climb again
                for t in rng.sample(range(nT), max(1, nT // 8)):
                    cur_L[t] = rng.choices(range(26), self.model.uni_w)[0]
            N = np.bincount(cur_L, weights=self.counts, minlength=26)
            for _ in range(sweeps):
                changed = False
                for t in rng.sample(range(nT), nT):
                    R = self.rows_of[t]
                    old = cur_L[t]; n = self.counts[t]
                    if len(R):
                        sub = self.A[R]; w = self.w[R]
                        M = cur_L[sub]
                        mask = sub == t
                        cand = np.where(mask[None], ar[:, None, None], M[None])
                        s = (q4[cand[..., 0], cand[..., 1], cand[..., 2], cand[..., 3]] * w).sum(1)
                    else:
                        s = np.zeros(26)
                    # entropy part: change in -sum g(N) when n moves from old to each c
                    N0 = N.copy(); N0[old] -= n
                    d = -(_g(N0 + n) - _g(N0))           # gain of putting n on letter c, with N0 the rest
                    s = s + lam * d
                    c = int(s.argmax())
                    if c != old and s[c] > s[old] + 1e-9:
                        cur_L[t] = c; N = N0; N[c] += n; changed = True
                if not changed: break
            sc = self.score(cur_L)
            if sc > best:
                best, best_L = sc, cur_L.copy()
        return best_L, best


    def anneal(self, L, rng, sweeps=200, T0=3.0, T1=0.05):
        """Gibbs sampling with a falling temperature (scores are log10; T in the same units)."""
        q4 = self.model.q4; lam = self.model.lam
        nT = len(self.types)
        if nT == 0 or len(self.A) == 0: return L, 0.0
        nprng = np.random.default_rng(rng.randrange(1 << 30))
        ar = np.arange(26)
        cur_L = L.copy()
        N = np.bincount(cur_L, weights=self.counts, minlength=26)
        best_L = cur_L.copy(); best = self.score(cur_L)
        for sw in range(sweeps):
            T = T0 * (T1 / T0) ** (sw / max(1, sweeps - 1))
            for t in nprng.permutation(nT):
                R = self.rows_of[t]
                old = cur_L[t]; n = self.counts[t]
                if len(R):
                    sub = self.A[R]; w = self.w[R]
                    M = cur_L[sub]
                    cand = np.where((sub == t)[None], ar[:, None, None], M[None])
                    s = (q4[cand[..., 0], cand[..., 1], cand[..., 2], cand[..., 3]] * w).sum(1)
                else:
                    s = np.zeros(26)
                N0 = N.copy(); N0[old] -= n
                s = s - lam * (_g(N0 + n) - _g(N0))
                p = np.exp((s - s.max()) / T); p /= p.sum()
                c = int(nprng.choice(26, p=p))
                cur_L[t] = c; N = N0; N[c] += n
            if sw % 10 == 9 or sw == sweeps - 1:
                sc = self.score(cur_L)
                if sc > best: best, best_L = sc, cur_L.copy()
        L2, sc = self.climb(best_L, rng, kicks=0)
        return (L2, sc) if sc >= best else (best_L, best)


def _fit_letters(units, model, rng, warm=None, minc=2, sweeps=200, T0=30.0, tries=1):
    """Returns (table, emit): group -> letter, and group -> log10 P(group | letter) on this cut.
    Simulated annealing (Gibbs sampling with a falling temperature), best of `tries` runs."""
    cl = Climber(units, model, minc)
    if warm is None: warm = {}
    if not cl.types: return {}, {}
    best = None
    for k in range(tries):
        L0 = np.array([warm.get(u, rng.choices(range(26), model.uni_w)[0]) for u in cl.types], dtype=np.int64)
        L1, sc = cl.anneal(L0, rng, sweeps=sweeps, T0=T0)
        if best is None or sc > best[1]: best = (L1, sc)
    L = best[0]
    N = np.bincount(L, weights=cl.counts, minlength=26)
    table = {u: int(L[i]) for i, u in enumerate(cl.types)}
    emit = {u: float(np.log10(cl.counts[i] / N[L[i]])) for i, u in enumerate(cl.types)}
    return table, emit


def _random_cut(seq, rng, w=(1, 2, 1)):
    units = []; p = 0
    while p < len(seq):
        L = min(rng.choices([1, 2, 3], w)[0], len(seq) - p)
        units.append(tuple(seq[p:p + L])); p += L
    return units


def segment_with_table(seq, lang=None, model=None, starts=6, rounds=10, seed=0, minc=2, verbose=False, log=None):
    """Returns (units, (table, emit), info). info has the score per sign of every start."""
    model = model or Model(lang)
    rng = random.Random(seed)
    best = None; info = []
    for s in range(starts):
        r = random.Random(rng.random())
        # alternate the kind of start: a random cut, or a random table of frequent 1-3 sign groups
        if s % 2 == 0:
            units = _random_cut(seq, r)
            table, emit = _fit_letters(units, model, r, minc=minc)
        else:
            ng = collections.Counter(tuple(seq[i:i + L]) for L in (1, 2, 3) for i in range(len(seq) - L + 1))
            table = {g: r.choices(range(26), model.uni_w)[0] for g, k in ng.items() if k >= 5}
            emit = {}
        prev = None
        for it in range(rounds):
            units = viterbi(seq, table, model, emit=emit)
            if units == prev: break
            prev = units
            # the first fit after a random table starts hot; later fits start from the current table, cooler
            hot = (it == 0 and s % 2 == 1)
            table, emit = _fit_letters(units, model, r, warm=table, minc=minc,
                                       sweeps=200 if hot else 60, T0=30.0 if hot else 3.0)
        units, sc = viterbi(seq, table, model, return_score=True, emit=emit)
        per = sc / len(seq)
        info.append(per)
        if verbose:
            msg = f"   start {s}: score/sign {per:.4f}, {len(units)} units, {len(table)} table entries, rounds {it + 1}"
            print(msg, flush=True)
            if log: log(msg)
        if best is None or per > best[0]:
            best = (per, units, (table, emit))
    return best[1], best[2], info


def segment(seq, lang, **kw):
    """Cut a sign stream into groups (tuples of signs) of 1 to 3 signs."""
    return segment_with_table(seq, lang, **kw)[0]


def cut_frozen(seq, table_emit, model):
    """Cut a new stream with a table learned elsewhere (no re-fitting)."""
    table, emit = table_emit
    return viterbi(seq, table, model, emit=emit)
