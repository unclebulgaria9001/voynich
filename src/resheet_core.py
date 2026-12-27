"""Re-check of earlier page tests with whole folded sheets as the unit (RESHEET-PLAN.md): the shared machinery.

Used by the proof on fake books (src/resheet_fakes.py) and by the one real run (src/resheet_real.py). Nothing here
loads a page; build() takes pages already loaded by loader.load() (open pages only).

SHEET UNIT: all open pages with the same gathering and sheet tag (Page.quire + Page.bifolio). A leaf whose partner is
lost or held back is a unit of its own; a fold-out sheet is one unit.

THE CORRECTED SHUFFLE (items 1 to 3): every sheet unit whose usable pages all carry one label hands that label over
as one block; labels are dealt again among those units (inside one scribe's units for item 3). A unit that carries two
or more labels ("mixed") stays as it is in every shuffle. Pages, rates and habits never move.

THE CORRECTED SHUFFLE (item 4): all label words of a page move together to the text of another page: of the same sheet
(4a), or of the same section and writing style (4b).

STATISTICS
  1.  section_run.share: unweighted share of page variation between sections (pages with 15 or more cases)
  2.  hands_run.between: the same between scribes, pages weighted by number of cases
  3a. hands2_run.structured_tests: extra share explained by section once scribe is in the model (first-half pages)
  3b. hands2_run.loo_acc, but the whole sheet of the guessed page is left out, not only the page
  4.  labelref_run.page_test, near match: share of label words found in the page's other text, minus what that
      page's text would catch of label words from other sheets ("fair" form; see the plan for why)
p = (1 + shuffles at or above the real value) / (1 + shuffles). All one-sided.
"""
import json
import math
from collections import Counter, defaultdict

import numpy as np

import hands2_run as h2
import pagetail_run as pt
from labelref_run import CONTEXT, LABEL, by_len, match, words_of
from loader import ROOT

ALPHA = 0.05
POWER_GATE = 0.6
EPS = 1e-9


# ------------------------------------------------------------------------------------------------ design
def label_item(idx, lab, unit, strat=None, w=None):
    """One item: pages idx, integer labels, unit and stratum per page."""
    names = sorted({lab[i] for i in idx})
    ix = {a: k for k, a in enumerate(names)}
    strat = strat or {i: "all" for i in idx}
    snames = sorted({strat[i] for i in idx})
    return {"idx": list(idx), "names": names, "lab": np.array([ix[lab[i]] for i in idx]),
            "unit": [unit[i] for i in idx], "strat": [strat[i] for i in idx],
            "strat_code": np.array([snames.index(strat[i]) for i in idx]),
            "w": np.ones(len(idx)) if w is None else np.array([float(w[i]) for i in idx])}


def groups(it):
    """stratum -> list of (page positions, label) for pure units; and the list of mixed units."""
    g = defaultdict(list)
    for k, (s, u) in enumerate(zip(it["strat"], it["unit"])):
        g[(s, u)].append(k)
    pure, mixed = defaultdict(list), []
    for (s, u), ks in g.items():
        ls = {int(it["lab"][k]) for k in ks}
        if len(ls) == 1:
            pure[s].append((np.array(ks), ls.pop()))
        else:
            mixed.append((s, u, len(ks)))
    return pure, mixed


def arrangements(it):
    pure, _ = groups(it)
    tot = 1
    for v in pure.values():
        r = math.factorial(len(v))
        for c in Counter(l for _k, l in v).values():
            r //= math.factorial(c)
        tot *= r
    return tot


def sheet_perms(it, n, rng):
    """n x pages label arrays; whole pure units swap labels inside their stratum."""
    pure, _ = groups(it)
    out = np.tile(it["lab"], (n, 1))
    for v in pure.values():
        ls = np.array([l for _k, l in v])
        if len(set(ls.tolist())) < 2:
            continue
        for r in range(n):
            for (ks, _l), new in zip(v, ls[rng.permutation(len(ls))]):
                out[r, ks] = new
    return out


def page_perms(it, n, rng):
    """The OLD shuffle: labels dealt among single pages (inside a stratum if there is one)."""
    out = np.tile(it["lab"], (n, 1))
    for s in set(it["strat_code"].tolist()):
        ks = np.where(it["strat_code"] == s)[0]
        for r in range(n):
            out[r, ks] = it["lab"][ks[rng.permutation(len(ks))]]
    return out


def build(pages):
    unit = {i: p.quire + p.bifolio for i, p in enumerate(pages)}
    sec = {i: p.section for i, p in enumerate(pages)}
    hand = {i: p.hand for i, p in enumerate(pages)}
    items = {}
    for lang, names in (("B", list(pt.SWITCHES)), ("A", ["k / t"])):
        for nm in names:
            rates, n = pt.page_rates(pt.tokens(pages, lang, pt.SWITCHES[nm]))
            idx = sorted(rates)
            it = label_item(idx, sec, unit)
            it.update(kind="share", cases=np.array([n[i] for i in idx]), switch=nm)
            items[f"1 {lang} {nm}"] = it
            if lang == "B" and nm in ("one e / two e", "ch / sh"):
                idx = [i for i in idx if hand[i]]
                it = label_item(idx, hand, unit, w=n)
                it.update(kind="share", cases=np.array([n[i] for i in idx]), switch=nm)
                items[f"2 {nm}"] = it
    explore = set(json.loads((ROOT / "data" / "tie_split.json").read_text(encoding="utf-8"))["explore"])
    E = [i for i, p in enumerate(pages) if p.leaf in explore]
    hn = {i: pages[i].hand or "none" for i in E}
    un = h2.unit_values(pages, E)
    idx = sorted(i for i, v in un["k / t"][0].items() if len(v) >= 15)
    it = label_item(idx, sec, unit, strat=hn)
    it.update(kind="extra", cases=np.array([len(un["k / t"][0][i]) for i in idx]), switch="k / t")
    items["3a k / t"] = it
    ok = [i for i in E if h2.page_ok_extra(pages[i])]
    c = Counter(sec[i] for i in ok)
    idx = [i for i in ok if c[sec[i]] >= 3]
    it = label_item(idx, sec, unit, strat=hn)
    it.update(kind="guess")
    items["3b guess"] = it
    return items, un


# ------------------------------------------------------------------------------------------------ statistics 1 and 2
def share_stats(X, L, w, G):
    """X: fakes x pages; L: shuffles x pages. Returns shuffles x fakes: share of variation between groups."""
    w = w / w.sum()
    xc = X - (X @ w)[:, None]
    tot = (xc ** 2 @ w)
    out = np.zeros((L.shape[0], X.shape[0]))
    wx = (xc * w).T
    for g in range(G):
        O = (L == g).astype(float)
        Wg = O @ w
        S = O @ wx
        out += np.where(Wg[:, None] > 0, S ** 2 / np.maximum(Wg, 1e-300)[:, None], 0.0)
    return out / tot


# ------------------------------------------------------------------------------------------------ statistic 3a
def basis(codes_list, n):
    cols = [np.ones(n)]
    for c in codes_list:
        for v in sorted(set(c.tolist()))[1:]:
            cols.append((c == v).astype(float))
    u, s, _ = np.linalg.svd(np.column_stack(cols), full_matrices=False)
    return u[:, s > 1e-9 * s[0]]


def extra_stats(Y, L, strat):
    """Y: fakes x pages. Extra share of variation explained by the label once the stratum is in the model."""
    n = Y.shape[1]
    yc = (Y - Y.mean(1, keepdims=True)).T
    tot = (yc ** 2).sum(0)
    base = ((basis([strat], n).T @ yc) ** 2).sum(0)
    return np.array([((basis([strat, l], n).T @ yc) ** 2).sum(0) - base for l in L]) / tot


# ------------------------------------------------------------------------------------------------ statistic 3b
def guess_acc(X, lab, leave, G):
    """Nearest group average. leave: pages x pages 0/1, row i marks the pages left out when page i is guessed."""
    keep = 1.0 - leave
    m = keep.sum(1)
    mu = keep @ X / m[:, None]
    var = (keep @ (X ** 2) / m[:, None] - mu ** 2) * (m / (m - 1))[:, None]
    O = np.eye(G)[lab]
    cnt = keep @ O                                                   # pages x groups
    best = np.full(len(lab), np.inf)
    pick = np.zeros(len(lab), int)
    for g in range(G):
        cen = (keep * O[:, g]) @ X / np.maximum(cnt[:, g], 1)[:, None]
        d = ((cen - X) ** 2 / np.maximum(var, 1e-12)).sum(1)
        d[cnt[:, g] == 0] = np.inf
        hit = d < best
        best[hit], pick[hit] = d[hit], g
    return float((pick == lab).mean())


def leave_matrix(it, whole_sheet=True):
    n = len(it["idx"])
    if not whole_sheet:
        return np.eye(n)
    u = np.array(it["unit"])
    return (u[:, None] == u[None, :]).astype(float)


def habit_matrix(un, idx):
    """The ten habits of hands2_run.prediction, same rules."""
    cols = []
    for name in h2.SWITCH_NAMES:
        d = un[name][0]
        cols.append([float(np.mean(d[i])) if len(d.get(i, [])) >= 5 else 0.0 for i in idx])
    for name in h2.EXTRA_NAMES:
        d = un[name][0]
        cols.append([float(np.mean(d[i])) if d.get(i) else 0.0 for i in idx])
    return np.array(cols).T


# ------------------------------------------------------------------------------------------------ item 4
class Labels:
    """Label counts per page, near-match table of every label word against every page's other text, strata."""

    def __init__(self, pages):
        self.idx = [i for i, p in enumerate(pages) if words_of(p, CONTEXT)]
        self.unit = np.array([pages[i].quire + pages[i].bifolio for i in self.idx])
        self.section = np.array([pages[i].section for i in self.idx])
        self.group = np.array([pages[i].section + "|" + pages[i].language for i in self.idx])
        toks = [words_of(pages[i], (LABEL,)) for i in self.idx]
        types = sorted({w for t in toks for w in t})
        ix = {w: k for k, w in enumerate(types)}
        self.N = np.array([len(t) for t in toks])
        self.C = np.zeros((len(self.idx), len(types)))
        for r, t in enumerate(toks):
            for w in t:
                self.C[r, ix[w]] += 1
        self.H = np.zeros((len(types), len(self.idx)))
        for q, i in enumerate(self.idx):
            voc = set(words_of(pages[i], CONTEXT))
            vbl = by_len(voc)
            for k, w in enumerate(types):
                self.H[k, q] = match(w, voc, vbl)[1]
        self.base = self.catch(self.C)

    def catch(self, C):
        """Expected catch of each page's text: share of the label words on OTHER sheets (whole book) found in it."""
        out = np.zeros(len(self.idx))
        tot = C.sum(0)
        for u in set(self.unit.tolist()):
            m = self.unit == u
            c = tot - C[m].sum(0)
            out[m] = c @ self.H[:, m] / c.sum()
        return out

    def classes(self, within):
        key = self.group if within == "section" else np.char.add(np.char.add(self.group, "|"), self.unit)
        d = defaultdict(list)
        for k, v in enumerate(key.tolist()):
            d[v].append(k)
        return [np.array(v) for v in d.values() if len(v) > 1 and self.N[v].sum() > 0]

    def arrangements(self, within):
        t = 1
        for v in self.classes(within):
            z = int((self.N[v] == 0).sum())
            t *= math.factorial(len(v)) // math.factorial(z)
        return t

    def perms(self, within, n, rng):
        P = np.tile(np.arange(len(self.idx)), (n, 1))
        for v in self.classes(within):
            for r in range(n):
                P[r, v] = v[rng.permutation(len(v))]
        return P

    def stat(self, A, P, fair=True, base=None):
        """A: pages x pages, label words of row page found in column page's text. P: which text each block meets."""
        if fair:
            A = A - self.N[:, None] * (self.base if base is None else base)[None, :]
        return A[np.arange(len(self.idx))[None, :], P].sum(1) / self.N.sum()


# ------------------------------------------------------------------------------------------------ reading rules
def pval(null, obs):
    return (1 + (null >= obs - EPS).sum(0)) / (1 + null.shape[0])


def holm(pv, alpha=ALPHA):
    keys = sorted(pv, key=lambda k: pv[k])
    out, go = {}, True
    for r, k in enumerate(keys):
        go = go and pv[k] <= alpha / (len(keys) - r)
        out[k] = bool(go)
    return out
