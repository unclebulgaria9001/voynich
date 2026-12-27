"""Row-label test (ROWLAB-PLAN.md): the shared machinery. Rows, the nine statistics, their shuffle nulls, Holm and the
fixed reading rules.

Used by the planted proof on fake pages (src/rowlab_plant.py) and by the one real run (src/rowlab_real.py). Nothing in
this file loads any page: it works on whatever rows it is given.

THE QUESTION: do the plant-part label words (kind Lf) in one row look more like each other than plant-part labels
in other rows of the same page? Two side questions separate a page effect and a neighbour effect.

UNITS AND ROWS (fixed before any real statistic):
  * A label is one word on a plant-part label line (kind "Lf"), as in RECIPE-PLAN.md (124 words on 9 open pages).
    Jar words (kind "Lc") are left out of every statistic. A label line with several words gives several labels.
  * A row is a label run: a stretch of label lines with no paragraph line between them, in transcription (typing)
    order. This is step 1 of the pairing rule of src/recipe_core.py (page_from_lines); paragraphs play no part here.
  * Inside a row, labels keep typing order (line order, then word order inside a line). Two labels are neighbours when
    they are next to each other in that order.
  * A word is a tuple of signs (loader.glyphs: ch, sh, cth, ckh, cph, cfh count as one sign each).

THE THREE RESEMBLANCE MEASURES for a pair of labels a, b:
  first  1 if a and b have the same first sign group, else 0. A sign group is the first two signs (a one-sign word
         uses its one sign), as in claim C of RECIPE-PLAN.md. (One sign alone is shared by about 31% of random label
         pairs outside the recipe pages, too common to show a shared part; two signs by about 7%.)
  last   the same for the last two signs (about 6% of random pairs).
  spell  1 - (edit distance over signs) / (length of the longer word, in signs). 1 = same word, 0 = nothing alike.

THE NINE COUNTED TESTS (all one-sided: "more alike"):
  Row family (does a row matter beyond its page?)       R_first, R_last, R_spell
    Pages with 2+ rows. Statistic: the average over rows (each row with 2+ labels counts once) of the mean measure
    over the row's label pairs. Null: labels dealt at random among the rows of the SAME page, each row keeping its
    number of labels. A page's own spelling habits are kept by this null, so they cannot pass.
  Page family (does the page matter?)                   P_first, P_last, P_spell
    Pages with 2+ rows. Statistic: the average over pages of the mean measure over pairs on that page that are in
    DIFFERENT rows (so a row effect cannot feed it). Null: labels dealt at random among all plant-label places on the
    9 labelled pages, only among labels of the same length class (1-2, 3, 4, 5, 6, 7, 8+ signs), so each place keeps
    its row, its page and its label length class.
  Neighbour family (next-door labels in a row)          N_first, N_last, N_spell
    Rows with 3+ labels, all labelled pages. Statistic: the average over rows of (mean measure over neighbour pairs
    minus mean measure over the row's other pairs). Null: the order of labels shuffled inside each row.
"""
import numpy as np

ALPHA = 0.05
MEASURES = ["first", "last", "spell"]
FAMILIES = {"R": "row", "P": "page", "N": "neighbour"}
TESTS = [f"{f}_{m}" for f in "RPN" for m in MEASURES]       # 9 counted tests
POWER_GATE = 0.6
PLANT_KIND = "Lf"


def lclass(n):
    """Length class in signs: 1 and 2 together, 3 to 7 apart, 8 or more together (as recipe_core.lclass)."""
    return 2 if n <= 2 else min(n, 8)


# ----------------------------------------------------------------------------------------------- measures
def edit_distance(a, b):
    """Levenshtein distance over signs (one sign changed, added or lost costs 1)."""
    if len(a) < len(b):
        a, b = b, a
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1]


def measure_matrices(words):
    """Three T x T matrices (float): first, last, spell."""
    T = len(words)
    F, L, S = np.zeros((T, T)), np.zeros((T, T)), np.zeros((T, T))
    for i in range(T):
        a = words[i]
        for j in range(i + 1, T):
            b = words[j]
            F[i, j] = F[j, i] = a[:2] == b[:2]
            L[i, j] = L[j, i] = a[-2:] == b[-2:]
            S[i, j] = S[j, i] = 1.0 - edit_distance(a, b) / max(len(a), len(b), 1)
    return {"first": F, "last": L, "spell": S}


# ----------------------------------------------------------------------------------------------- rows
def rows_from_lines(lines):
    """lines: list of (kind, words) in transcription order -> list of rows, each a list of plant-label words in
    typing order. A row is a run of label lines (kind L...) with no paragraph line (kind P...) between them; only
    words on lines of kind Lf are kept. Lines of other kinds (none on these pages) neither start nor end a run.
    This gives the same runs as step 1 of recipe_core.page_from_lines."""
    rows, in_run = [], False
    for kind, words in lines:
        if kind[:1] == "L":
            if not in_run:
                rows.append([])
                in_run = True
            if kind == PLANT_KIND:
                rows[-1].extend(words)
        elif kind[:1] == "P":
            in_run = False
    return [r for r in rows if r]


class LabelSet:
    """pages: dict page name -> list of rows (list of word tuples). Builds the flat label list and the pair lists the
    tests use. Order of pages is kept."""

    def __init__(self, pages):
        self.pages = pages
        self.words, self.page_of, self.row_of, self.pos = [], [], [], []
        rid = 0
        for pi, (name, rows) in enumerate(pages.items()):
            for r in rows:
                for k, w in enumerate(r):
                    self.words.append(tuple(w))
                    self.page_of.append(pi)
                    self.row_of.append(rid)
                    self.pos.append(k)
                rid += 1
        self.page_of, self.row_of, self.pos = map(np.array, (self.page_of, self.row_of, self.pos))
        self.cls = np.array([lclass(len(w)) for w in self.words])
        self.T = len(self.words)
        # pages with 2+ rows (row and page families)
        multi = {pi for pi in set(self.page_of.tolist()) if len(set(self.row_of[self.page_of == pi].tolist())) >= 2}
        self.multi_pages = sorted(multi)
        # Row family: pairs inside a row, rows on multi-row pages with 2+ labels; group id = row
        self.R_pairs = self._pairs(lambda i, j: self.row_of[i] == self.row_of[j] and self.page_of[i] in multi,
                                   lambda i, j: self.row_of[i])
        # Page family: pairs on the same multi-row page, different rows; group id = page
        self.P_pairs = self._pairs(lambda i, j: self.page_of[i] == self.page_of[j] and self.row_of[i] != self.row_of[j]
                                   and self.page_of[i] in multi, lambda i, j: self.page_of[i])
        # Neighbour family: rows with 3+ labels; adjacent pairs vs other pairs in the row
        sizes = np.bincount(self.row_of)
        big = lambda i: sizes[self.row_of[i]] >= 3
        self.N_adj = self._pairs(lambda i, j: self.row_of[i] == self.row_of[j] and big(i)
                                 and abs(self.pos[i] - self.pos[j]) == 1, lambda i, j: self.row_of[i])
        self.N_far = self._pairs(lambda i, j: self.row_of[i] == self.row_of[j] and big(i)
                                 and abs(self.pos[i] - self.pos[j]) >= 2, lambda i, j: self.row_of[i])

    def _pairs(self, keep, group):
        I, J, G = [], [], []
        for i in range(self.T):
            for j in range(i + 1, self.T):
                if keep(i, j):
                    I.append(i)
                    J.append(j)
                    G.append(group(i, j))
        G = np.array(G, dtype=int)
        uniq, g = np.unique(G, return_inverse=True) if len(G) else (np.array([], int), np.array([], int))
        return np.array(I, dtype=int), np.array(J, dtype=int), g, len(uniq)

    def shape(self):
        """Counts only, no word compared with another: what each test will use."""
        return {
            "pages with plant labels": len(self.pages),
            "plant label words": self.T,
            "row sizes by page": {n: [len(r) for r in rows] for n, rows in self.pages.items()},
            "label lengths by page and row (signs)": {n: [[len(w) for w in r] for r in rows]
                                                       for n, rows in self.pages.items()},
            "row and page families: pages with 2+ rows": len(self.multi_pages),
            "row family: rows with 2+ labels": self.R_pairs[3],
            "row family: same-row pairs": int(len(self.R_pairs[0])),
            "page family: same-page different-row pairs": int(len(self.P_pairs[0])),
            "neighbour family: rows with 3+ labels": self.N_adj[3],
            "neighbour family: neighbour pairs": int(len(self.N_adj[0])),
            "neighbour family: other same-row pairs": int(len(self.N_far[0])),
        }


# ----------------------------------------------------------------------------------------------- statistics
def _group_mean(vals, g, ng):
    """vals: (n, pairs) -> (n,) average over groups of the group's mean."""
    sums = np.zeros((vals.shape[0], ng))
    np.add.at(sums.T, g, vals.T)
    cnt = np.bincount(g, minlength=ng)
    return (sums / cnt).mean(axis=1)


def _stat(M, perm, pairs):
    """perm: (n, T) label index placed in each place. Average over groups of mean M over the groups' place pairs."""
    I, J, g, ng = pairs
    return _group_mean(M[perm[:, I], perm[:, J]], g, ng)


def _p(obs, null):
    return float((1 + np.sum(null >= obs - 1e-12)) / (1 + len(null)))


def _out(obs, null):
    return {"observed": round(float(obs), 4), "null_mean": round(float(np.mean(null)), 4),
            "null_95": round(float(np.quantile(null, 0.95)), 4), "p": _p(obs, null)}


def _perms_within(groups, n, rng):
    """(n, T) permutations that move labels only among places with the same group id."""
    T = len(groups)
    out = np.tile(np.arange(T), (n, 1))
    for gval in np.unique(groups):
        idx = np.where(groups == gval)[0]
        if len(idx) < 2:
            continue
        r = np.argsort(rng.random((n, len(idx))), axis=1)
        out[:, idx] = idx[r]
    return out


def run_all(ls, n, seed, chunk=1000):
    """The nine tests on a LabelSet, n shuffles each. Returns dict test -> result."""
    rng = np.random.default_rng(seed)
    Ms = measure_matrices(ls.words)
    ident = np.arange(ls.T)[None, :]
    res = {}
    # null groupings: row family = within page; page family = within length class (all places);
    # neighbour family = within row (order shuffle)
    plans = {"R": ls.page_of, "P": ls.cls, "N": ls.row_of}
    for fam in "RPN":
        nulls = {m: np.empty(n) for m in MEASURES}
        for s in range(0, n, chunk):
            k = min(chunk, n - s)
            perm = _perms_within(plans[fam], k, rng)
            for m in MEASURES:
                if fam == "R":
                    nulls[m][s:s + k] = _stat(Ms[m], perm, ls.R_pairs)
                elif fam == "P":
                    nulls[m][s:s + k] = _stat(Ms[m], perm, ls.P_pairs)
                else:
                    nulls[m][s:s + k] = _stat(Ms[m], perm, ls.N_adj) - _stat(Ms[m], perm, ls.N_far)
        for m in MEASURES:
            if fam == "R":
                obs = _stat(Ms[m], ident, ls.R_pairs)[0]
            elif fam == "P":
                obs = _stat(Ms[m], ident, ls.P_pairs)[0]
            else:
                obs = (_stat(Ms[m], ident, ls.N_adj) - _stat(Ms[m], ident, ls.N_far))[0]
            res[f"{fam}_{m}"] = _out(obs, nulls[m])
    return res


# ----------------------------------------------------------------------------------------------- correction and verdicts
def holm(pvals, alpha=ALPHA):
    """pvals: dict name -> p (None = not run). Returns dict name -> passes Holm (bool)."""
    items = sorted((p, k) for k, p in pvals.items() if p is not None)
    m, passed, ok = len(items), {}, True
    for i, (p, k) in enumerate(items):
        ok = ok and p <= alpha / (m - i)
        passed[k] = ok
    for k in pvals:
        passed.setdefault(k, False)
    return passed


def verdicts(res, power=None):
    """The fixed reading rules. power: dict family letter -> planted power at the strong effect of that family's own
    plant (None while the proof is being made). Each question: "lead" if any of its three tests passes Holm over all
    nine; "nothing" if none does; "cannot tell" if its planted power at the strong effect is under 0.6."""
    passed = holm({k: (v["p"] if v else None) for k, v in res.items()})
    out = {}
    for fam in "RPN":
        hit = any(passed[f"{fam}_{m}"] for m in MEASURES)
        powered = power is None or power.get(fam, 0) >= POWER_GATE
        out[FAMILIES[fam]] = "cannot tell" if not powered else ("lead" if hit else "nothing")
    return {"passes_holm": passed, "verdicts": out}
