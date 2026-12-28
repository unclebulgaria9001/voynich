"""RETURNS test: the statistic itself. Works on any text laid on pages; never loads manuscript text.

THE QUESTION. Does an uncommon word come back at a distance (used in one place, then again many pages later in a
separate clump, as a topic word does in a real book), or do its uses only sit near one home, the way copied or
habit-made words do?

INPUT. A text laid on the manuscript's layout: a list of pages in book order, each page a list of words, and for
each page the folded sheet it belongs to. Words are first normalised by merge() (see below) when asked.

UNCOMMON WORDS. Word forms used 5 to 30 times in the text being tested (counted after normalising).

FOR ONE WORD (n uses, x_p uses on page p, page p holding w_p words of the text):
  * One home (clumpiness). For every run of pages [a, b] whose first and last pages hold a use, the "home"
    model says the word's rate is one value inside the run and another outside it. Its fit is
      L1 = n_in log(n_in / W_in) + n_out log(n_out / W_out)          (W = words of text in that part)
    The best run is the word's home. K = L1 - n log(n / W) is how much better one home is than an even spread.
  * Second home (return). A second run [c, d] is allowed only if (1) it is at least G pages away from the home
    on either side, (2) none of its pages is on a folded sheet that the home's pages are on, (3) it holds at least
    2 uses, and (4) both runs are denser than the rest. Its fit is the three-part version of L1. The search is
    greedy (home first, then the best second run, then the home refitted given the second run, twice).
    R = best three-part fit - L1 (0 when no allowed second run exists).
  * A word RETURNS when R >= TAU.
THE TEXT'S FIGURE. Two numbers:
  returning share   S  = share of uncommon words that return.
  expected share    S0 = the same share when each word's uses are drawn again from its own fitted one-home model
                         (home rate inside the home, the leak rate spread evenly everywhere else), D draws.
  EXCESS = S - S0. This is the figure used for the verdict. A word that is spread evenly, or that has one home and
  a scattered leak, gives S close to S0; a word with a real second clump makes S larger than S0.
  Also reported: mean K per use (how clumpy), and S for the same text with every word shuffled across the whole
  text (the "no clumping at all" reference).

MERGE (spelling choices that vary by page; HELDBACK-RESULT.md claim 4). For manuscript-alphabet (EVA) text each
word is split into signs (loader.glyphs) and the four choices of pagetail_run.SWITCHES are set to their first form:
-aiin written -ain, two e before -y/-dy written as one e, the first t written k, the first sh written ch. For
other alphabets the analogous step is a given character map (used for the spelling habits planted in real books).
"""
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import numpy as np  # noqa: E402

LOW, HIGH = 5, 30
G = 10           # pages between home and second home
TAU = 4.0        # fit gain needed to call a word returning
D = 10           # redraws per word for the expected share
MIN_SECOND = 2


# ------------------------------------------------------------------------------------------- normalising
def eva_merge_word(word, _cache={}):
    """The four page spelling choices set to their first form. word: EVA string -> EVA string."""
    got = _cache.get(word)
    if got is not None:
        return got
    from loader import glyphs
    import pagetail_run as pt
    from line_make import set_switch
    g = tuple(glyphs(word))
    for name, fn in pt.SWITCHES.items():
        if fn(g) is not None:
            g = set_switch(name, g, 0)
    out = "".join(g)
    _cache[word] = out
    return out


def merge_pages(pages, kind):
    """kind: None (no merge), "eva", or a dict {variant character: base character}."""
    if kind is None:
        return pages
    if kind == "eva":
        return [[eva_merge_word(w) for w in p] for p in pages]
    table = str.maketrans(kind)
    return [[w.translate(table) for w in p] for p in pages]


# ---------------------------------------------------------------------------------------------- one word
def _part(n, W):
    return n * np.log(n / W) if n > 0 else 0.0


def fit_word(occ_pages, occ_counts, cumW, sheet_of_page, forbid_cache, G_=G, want_run=False):
    """occ_pages: sorted page indices with a use; occ_counts: uses there. Returns (K, R, home)."""
    k = len(occ_pages)
    n = int(occ_counts.sum())
    Wt = cumW[-1]
    base = n * np.log(n / Wt)
    cumx = np.concatenate([[0], np.cumsum(occ_counts)])
    i, j = np.triu_indices(k)
    a, b = occ_pages[i], occ_pages[j]
    n_in = cumx[j + 1] - cumx[i]
    W_in = cumW[b + 1] - cumW[a]
    n_out = n - n_in
    W_out = Wt - W_in
    with np.errstate(divide="ignore", invalid="ignore"):
        L1 = n_in * np.log(n_in / W_in) + np.where(n_out > 0, n_out * np.log(np.maximum(n_out, 1) / W_out), 0.0)
    dense = n_in / W_in > np.where(W_out > 0, n_out / np.maximum(W_out, 1e-9), 0)
    L1 = np.where(dense, L1, -np.inf)
    best = int(np.argmax(L1))
    home = (int(i[best]), int(j[best]))
    K = float(L1[best] - base)

    def second(h):
        """Best allowed second run given home h (indices into occ). Returns (value, run)."""
        ha, hb = occ_pages[h[0]], occ_pages[h[1]]
        bad = forbid_cache(ha, hb)                 # page mask: within G of home, or on one of home's sheets
        badc = np.concatenate([[0], np.cumsum(bad)])
        ok = (badc[b + 1] - badc[a] == 0) & (n_in >= MIN_SECOND)
        if not ok.any():
            return -np.inf, None
        nh = cumx[h[1] + 1] - cumx[h[0]]
        Wh = cumW[hb + 1] - cumW[ha]
        n0 = n - nh - n_in
        W0 = Wt - Wh - W_in
        with np.errstate(divide="ignore", invalid="ignore"):
            r0 = np.where(W0 > 0, n0 / np.maximum(W0, 1e-9), 0)
            val = (_part(nh, Wh) + n_in * np.log(n_in / W_in)
                   + np.where(n0 > 0, n0 * np.log(np.maximum(n0, 1) / np.maximum(W0, 1e-9)), 0.0))
        ok &= (n_in / W_in > r0) & (nh / Wh > r0)
        val = np.where(ok, val, -np.inf)
        m = int(np.argmax(val))
        if not np.isfinite(val[m]):
            return -np.inf, None
        return float(val[m]), (int(i[m]), int(j[m]))

    v, run = second(home)
    if run is None:
        return (K, 0.0, home, None) if want_run else (K, 0.0, home)
    h = home
    for _ in range(2):                              # refit the home given the second run, then the second run
        v2, h2 = second(run)
        if h2 is None or v2 <= v + 1e-12:
            break
        h, v = h2, v2
        v3, run3 = second(h)
        if run3 is None:
            break
        run, v = run3, max(v, v3)
    R = max(0.0, v - float(L1[best]))
    if want_run:
        return K, R, (int(occ_pages[h[0]]), int(occ_pages[h[1]])), (int(occ_pages[run[0]]), int(occ_pages[run[1]]))
    return K, R, home


# ---------------------------------------------------------------------------------------------- one text
class Layout:
    def __init__(self, page_sizes, page_sheets, G_=G):
        self.w = np.asarray(page_sizes, dtype=float)
        self.cumW = np.concatenate([[0.0], np.cumsum(self.w)])
        self.sheet = list(page_sheets)
        self.P = len(self.w)
        self.G = G_
        self._cache = {}
        idx = np.arange(self.P)
        self.sheet_arr = np.array([hash(s) for s in self.sheet])
        self.idx = idx

    def forbid(self, ha, hb):
        key = (ha, hb)
        m = self._cache.get(key)
        if m is None:
            sheets = set(self.sheet_arr[ha:hb + 1].tolist())
            m = ((self.idx >= ha - self.G) & (self.idx <= hb + self.G)) | np.isin(self.sheet_arr, list(sheets))
            m = m.astype(np.int32)
            self._cache[key] = m
        return m


def word_positions(pages):
    """word -> Counter(page index -> uses)."""
    pos = {}
    for p, words in enumerate(pages):
        for w in words:
            pos.setdefault(w, Counter())[p] += 1
    return pos


def score_text(pages, page_sheets, merge=None, rng=None, tau=TAU, draws=D, G_=G, low=LOW, high=HIGH,
               shuffled_ref=True):
    """Full figure for one text. pages: list of word lists (book order). Returns a dict."""
    rng = rng or np.random.default_rng(1)
    pages = merge_pages(pages, merge)
    lay = Layout([len(p) for p in pages], page_sheets, G_)
    pos = word_positions(pages)
    words = [w for w, c in pos.items() if low <= sum(c.values()) <= high]
    out = {"uncommon words": len(words), "pages": lay.P, "words": int(lay.cumW[-1])}
    if not words:
        out.update({"returning share": None, "expected share": None, "excess": None, "clumpiness": None})
        return out
    Ks, Rs, exp_ret, uses = [], [], [], []
    probs_all = lay.w / lay.cumW[-1]
    for w in words:
        c = pos[w]
        occ = np.array(sorted(c))
        cnt = np.array([c[p] for p in occ])
        n = int(cnt.sum())
        K, R, home = fit_word(occ, cnt, lay.cumW, lay.sheet, lay.forbid, G_)
        Ks.append(K / n)
        Rs.append(R)
        uses.append(n)
        # expected: redraw from the fitted one-home model
        ha, hb = occ[home[0]], occ[home[1]]
        n_in = cnt[home[0]:home[1] + 1].sum()
        W_in = lay.cumW[hb + 1] - lay.cumW[ha]
        W_out = lay.cumW[-1] - W_in
        r_in = n_in / W_in
        r_out = (n - n_in) / W_out if W_out > 0 else 0.0
        rate = np.full(lay.P, r_out)
        rate[ha:hb + 1] = r_in
        pr = rate * lay.w
        pr = pr / pr.sum()
        hits = 0
        for _ in range(draws):
            x = rng.multinomial(n, pr)
            o = np.nonzero(x)[0]
            _, R2, _ = fit_word(o, x[o], lay.cumW, lay.sheet, lay.forbid, G_)
            hits += R2 >= tau
        exp_ret.append(hits / draws)
    Rs = np.array(Rs)
    S = float((Rs >= tau).mean())
    S0 = float(np.mean(exp_ret))
    out.update({"returning share": S, "expected share": S0, "excess": S - S0,
                "clumpiness": float(np.mean(Ks)), "mean R": float(Rs.mean())})
    if shuffled_ref:
        flat = [w for p in pages for w in p]
        perm = rng.permutation(len(flat))
        flat = [flat[k] for k in perm]
        sh, at = [], 0
        for p in pages:
            sh.append(flat[at:at + len(p)])
            at += len(p)
        spos = word_positions(sh)
        sR = []
        for w in words:
            c = spos[w]
            occ = np.array(sorted(c))
            cnt = np.array([c[p] for p in occ])
            _, R, _ = fit_word(occ, cnt, lay.cumW, lay.sheet, lay.forbid, G_)
            sR.append(R)
        out["shuffled returning share"] = float((np.array(sR) >= tau).mean())
    return out
