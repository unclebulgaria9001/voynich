"""Recipe-label test: the shared machinery (pairing rule, the seven statistics, their shuffle nulls, Holm, verdicts).

Used by the planted proof on fake pages (src/recipe_plant.py) and by the one real run (src/recipe_real.py). Nothing
in this file loads any page: it works on whatever "book" it is given.

A word is a tuple of signs (loader.glyphs). Two words are in the same word family when they are the same or differ by
one sign (one sign changed, added or lost) - the near-match rule of LABELREF.md and FAVOURITES.md.

THE PAIRING RULE (fixed before any real statistic; see RECIPE-PLAN.md):
  1. A label run is a stretch of label lines (kind L...) with no paragraph line between them. A paragraph is a
     stretch of paragraph lines (kind P...) from a paragraph start to a paragraph end, in transcription order.
  2. First pass: each label run takes the paragraphs that come after it, up to the next label run.
  3. Second pass: a label run that got no paragraph, when the run just before it got two or more, takes that run's
     last paragraph. (This fits every open jar page but one: the transcription often lists a jar row's labels after
     the two paragraphs above them.) Paragraphs before the first label run belong to no run.
  "R1" stops after step 2; "R2" (the rule used) does both steps.
"""
import numpy as np

ALPHA = 0.05
TESTS = ["A_row", "A_page", "B_unseen", "B_atmost1", "C_same", "C_startend", "D_herbal"]
CLAIM_OF = {"A_row": "A", "A_page": "A", "B_unseen": "B", "B_atmost1": "B", "C_same": "C", "C_startend": "C",
            "D_herbal": "D"}
POWER_GATE = 0.6
MATCH = {"A": "exact", "D": "exact"}      # "family" (same or one sign apart) or "exact"; chosen on fake pages only (RECIPE-PLAN.md)


def lclass(n):
    """Length class in signs: 1 and 2 together, 3 to 7 apart, 8 or more together."""
    return 2 if n <= 2 else min(n, 8)


# ----------------------------------------------------------------------------------------------- word families
class Family:
    """Answers 'is this word the same as, or one sign away from, any word in the vocabulary?'"""

    def __init__(self, vocab):
        self.v = set(vocab)
        self.sub, self.dele = set(), set()
        for w in self.v:
            for i in range(len(w)):
                self.sub.add(w[:i] + ("\0",) + w[i + 1:])
                self.dele.add(w[:i] + w[i + 1:])

    def has(self, q):
        if q in self.v or q in self.dele:                    # same, or one sign added to q gives a vocab word
            return True
        for i in range(len(q)):
            if q[:i] + ("\0",) + q[i + 1:] in self.sub:      # one sign changed
                return True
            if q[:i] + q[i + 1:] in self.v:                  # one sign lost from q gives a vocab word
                return True
        return False


class Exact:
    def __init__(self, vocab):
        self.v = set(vocab)

    def has(self, q):
        return q in self.v


def matcher(claim, vocab):
    return Family(vocab) if MATCH[claim] == "family" else Exact(vocab)


def same_family(a, b):
    return Family([b]).has(a)


def start_or_end(a, b):
    """Same first two signs or same last two signs (a one-sign word compares its one sign)."""
    return a[:2] == b[:2] or a[-2:] == b[-2:]


# ----------------------------------------------------------------------------------------------- the book
class Group:
    def __init__(self):
        self.labels = []      # (word, kind) with kind "Lc" (jar) or "Lf" (plant part) or other L kind
        self.paras = []       # list of paragraphs, each a list of words


class RPage:
    def __init__(self, name, groups, lead):
        self.name, self.groups, self.lead = name, groups, lead     # lead: paragraphs before the first label run

    @property
    def paras(self):
        """Every paragraph word on the page."""
        return [w for para in self.lead for w in para] + [w for g in self.groups for para in g.paras for w in para]

    def labels(self):
        return [(w, k, gi) for gi, g in enumerate(self.groups) for w, k in g.labels]


def page_from_lines(name, lines, rule="R2"):
    """lines: list of (kind, words, starts_par, ends_par) in transcription order -> RPage."""
    items = []                                   # ("L", Group) or ("P", paragraph)
    para = None
    for kind, words, sp, ep in lines:
        if kind[:1] == "L":
            if para is not None:
                items.append(("P", para))
                para = None
            if not items or items[-1][0] != "L":
                items.append(("L", Group()))
            items[-1][1].labels.extend((w, kind) for w in words)
        elif kind[:1] == "P":
            if para is not None and sp:
                items.append(("P", para))
                para = None
            para = (para or []) + list(words)
            if ep:
                items.append(("P", para))
                para = None
    if para is not None:
        items.append(("P", para))
    groups, current, lead = [], None, []
    for typ, obj in items:
        if typ == "L":
            groups.append(obj)
            current = obj
        elif current is not None:
            current.paras.append(obj)
        else:
            lead.append(obj)
    page = RPage(name, groups, lead)
    if rule == "R2":
        second_pass(page)
    elif rule != "R1":
        raise ValueError(rule)
    return page


def second_pass(page):
    """Step 3 of the pairing rule, in place."""
    g = page.groups
    for i in range(1, len(g)):
        if not g[i].paras and len(g[i - 1].paras) >= 2:
            g[i].paras.append(g[i - 1].paras.pop())


def regrouped(page):
    """A copy of an R1 page with step 3 applied (the paragraph and label lists themselves are shared)."""
    groups = []
    for g in page.groups:
        h = Group()
        h.labels, h.paras = g.labels, list(g.paras)
        groups.append(h)
    out = RPage(page.name, groups, page.lead)
    second_pass(out)
    return out


class Book:
    """pages: list of RPage (the open recipe pages); running: Counter of words in the running text used for claim B;
    herbal_first: list of words in the first paragraph line of each open herbal page (claim D)."""

    def __init__(self, pages, running, herbal_first):
        self.pages, self.running, self.herbal_first = pages, running, herbal_first


def describe(book):
    """Counts only (no word compared with any other): what each test will use."""
    row_pages = [p for p in book.pages if sum(1 for g in p.groups if g.paras and g.labels) >= 2]
    return {
        "pages": len(book.pages),
        "pages with labels": sum(1 for p in book.pages if p.labels()),
        "label words": sum(len(p.labels()) for p in book.pages),
        "jar label words": sum(1 for p in book.pages for _w, k, _g in p.labels() if k == "Lc"),
        "groups (label runs)": sum(len(p.groups) for p in book.pages),
        "groups with a paragraph": sum(1 for p in book.pages for g in p.groups if g.paras),
        "A_row: pages with 2+ paired groups": len(row_pages),
        "A_row: paired groups on those pages": sum(1 for p in row_pages for g in p.groups if g.paras and g.labels),
        "A_row: label words": sum(len(g.labels) for p in row_pages for g in p.groups if g.paras),
        "paragraph words on labelled pages": sum(len(p.paras) for p in book.pages if p.labels()),
        "jar pages": sum(1 for p in book.pages if any(k == "Lc" for _w, k, _g in p.labels())),
        "running-text words (claim B)": sum(book.running.values()),
        "herbal first-line words (claim D)": len(book.herbal_first),
    }


# ----------------------------------------------------------------------------------------------- statistics
def _p(obs, null):
    return float((1 + np.sum(null >= obs - 1e-12)) / (1 + len(null)))


def _out(obs, null):
    return {"observed": round(float(obs), 4), "null_mean": round(float(np.mean(null)), 4),
            "null_95": round(float(np.quantile(null, 0.95)), 4), "p": _p(obs, null)}


def _perm_sum(M, slots, n, rng, chunk=2000):
    """Sum of M[token, slot] when tokens are dealt at random to the fixed slots, n times."""
    k = len(slots)
    out = np.empty(n)
    for s in range(0, n, chunk):
        m = min(chunk, n - s)
        perms = np.argsort(rng.random((m, k)), axis=1)
        out[s:s + m] = M[perms, slots[None, :]].sum(axis=1)
    return out


def test_A_row(book, n, rng):
    """Share of label words whose family is in their OWN group's paragraph(s). Null: labels dealt among the paired
    groups of the same page (each group keeps its number of labels). Only pages with 2+ paired groups."""
    obs, null, tokens = 0.0, np.zeros(n), 0
    for p in book.pages:
        gs = [g for g in p.groups if g.paras and g.labels]
        if len(gs) < 2:
            continue
        fams = [matcher("A", [w for para in g.paras for w in para]) for g in gs]
        words = [w for g in gs for w, _k in g.labels]
        slots = np.array([gi for gi, g in enumerate(gs) for _ in g.labels])
        M = np.array([[f.has(w) for f in fams] for w in words], dtype=float)
        obs += M[np.arange(len(words)), slots].sum()
        null += _perm_sum(M, slots, n, rng)
        tokens += len(words)
    if not tokens:
        return None
    return _out(obs / tokens, null / tokens) | {"label_words": tokens}


def test_A_page(book, n, rng):
    """Share of label words whose family is in their own page's paragraphs. Null: labels dealt among the labelled
    recipe pages that have paragraphs (each page keeps its number of labels). Same section, same Currier language."""
    ps = [p for p in book.pages if p.paras and p.labels()]
    fams = [matcher("A", p.paras) for p in ps]
    words = [w for p in ps for w, _k, _g in p.labels()]
    slots = np.array([i for i, p in enumerate(ps) for _ in p.labels()])
    M = np.array([[f.has(w) for f in fams] for w in words], dtype=float)
    obs = M[np.arange(len(words)), slots].sum()
    null = _perm_sum(M, slots, n, rng)
    return _out(obs / len(words), null / len(words)) | {"label_words": len(words)}


def _stratified(label_vals, ctrl_vals, label_cls, ctrl_cls, n, rng, chunk=2000):
    """Label share of a 0/1 value, against the same number of words drawn from labels + controls of the same length
    class (a matched resample: the label / paragraph tag is shuffled inside each length class)."""
    label_vals, ctrl_vals = np.asarray(label_vals, float), np.asarray(ctrl_vals, float)
    label_cls, ctrl_cls = np.asarray(label_cls), np.asarray(ctrl_cls)
    obs = label_vals.sum()
    null = np.zeros(n)
    for c in np.unique(label_cls):
        pool = np.concatenate([label_vals[label_cls == c], ctrl_vals[ctrl_cls == c]])
        k = int((label_cls == c).sum())
        for s in range(0, n, chunk):
            m = min(chunk, n - s)
            idx = np.argpartition(rng.random((m, len(pool))), k - 1, axis=1)[:, :k] if k < len(pool) else \
                np.tile(np.arange(len(pool)), (m, 1))
            null[s:s + m] += pool[idx].sum(axis=1)
    return _out(obs / len(label_vals), null / len(label_vals)) | {"label_words": int(len(label_vals)),
                                                                     "control_words": int(len(ctrl_vals))}


def _labels_and_controls(book):
    ps = [p for p in book.pages if p.labels()]
    labels = [w for p in ps for w, _k, _g in p.labels()]
    ctrl = [w for p in ps for w in p.paras]
    return labels, ctrl


def test_B(book, n, rng):
    """Name-like: labels rarer in the running text than length-matched paragraph words of the same pages.
    B_unseen: share never seen in the running text. B_atmost1: share seen at most once."""
    labels, ctrl = _labels_and_controls(book)
    lc, cc = [lclass(len(w)) for w in labels], [lclass(len(w)) for w in ctrl]
    cnt = book.running
    out = {}
    for name, cap in (("B_unseen", 0), ("B_atmost1", 1)):
        out[name] = _stratified([cnt.get(w, 0) <= cap for w in labels], [cnt.get(w, 0) <= cap for w in ctrl],
                                lc, cc, n, rng)
    return out


def test_C(book, n, rng):
    """Jar words: do jar labels on different pages resemble each other more than plant-part labels on different pages
    do? Statistic: mean over cross-page jar pairs minus mean over cross-page plant-part pairs. Null: the jar / plant
    tag shuffled among labels of the same length class, across the pages that have a jar label (each length class
    keeps its number of jar labels). Only pages with a jar label.
    (Changed on fake pages before freezing: a shuffle inside each page ignored length, and gave p <= 0.05 in 17% of
    no-effect fake cases for the start-or-end statistic, because jar labels have their own lengths.)"""
    ps = [p for p in book.pages if any(k == "Lc" for _w, k, _g in p.labels())]
    if len(ps) < 2:
        return None
    words, page, jar = [], [], []
    for i, p in enumerate(ps):
        for w, k, _g in p.labels():
            words.append(w)
            page.append(i)
            jar.append(k == "Lc")
    page, jar = np.array(page), np.array(jar, dtype=float)
    cls = np.array([lclass(len(w)) for w in words])
    T = len(words)
    X = (page[:, None] != page[None, :]).astype(float)
    S1 = np.array([[same_family(a, b) for b in words] for a in words], float) * X
    S2 = np.array([[start_or_end(a, b) for b in words] for a in words], float) * X
    J = np.zeros((n, T))
    for c in np.unique(cls):
        idx = np.where(cls == c)[0]
        k = int(jar[idx].sum())
        if k == 0:
            continue
        r = np.argsort(rng.random((n, len(idx))), axis=1)[:, :k]
        J[np.arange(n)[:, None], idx[r]] = 1.0
    P = 1.0 - J

    def pairs(v):                       # ordered cross-page pairs among the tagged labels, per row
        v = np.atleast_2d(v)
        return np.einsum("ni,ij,nj->n", v, X, v)

    njj, npp = pairs(J), pairs(P)
    ojj, opp = pairs(jar)[0], pairs(1 - jar)[0]
    out = {}
    for name, S in (("C_same", S1), ("C_startend", S2)):
        obs = (jar @ S @ jar) / ojj - ((1 - jar) @ S @ (1 - jar)) / opp
        null = np.einsum("ni,ij,nj->n", J, S, J) / np.maximum(njj, 1) - np.einsum("ni,ij,nj->n", P, S, P) / npp
        out[name] = _out(obs, null) | {"jar_words": int(jar.sum()), "plant_words": int(T - jar.sum())}
    return out


def test_D(book, n, rng):
    """Herbal link: share of recipe label words whose family is in the first lines of the open herbal pages, against
    length-matched paragraph words of the same recipe pages (tag shuffled inside each length class)."""
    labels, ctrl = _labels_and_controls(book)
    fam = matcher("D", book.herbal_first)
    return _stratified([fam.has(w) for w in labels], [fam.has(w) for w in ctrl],
                       [lclass(len(w)) for w in labels], [lclass(len(w)) for w in ctrl], n, rng)


def run_all(book, n, seed):
    rng = np.random.default_rng(seed)
    res = {"A_row": test_A_row(book, n, rng), "A_page": test_A_page(book, n, rng)}
    res.update(test_B(book, n, rng))
    c = test_C(book, n, rng)
    res.update(c if c else {"C_same": None, "C_startend": None})
    res["D_herbal"] = test_D(book, n, rng)
    return res


# ----------------------------------------------------------------------------------------------- correction and verdicts
def holm(pvals, alpha=ALPHA):
    """pvals: dict name -> p (None = not run). Returns dict name -> passes Holm (bool)."""
    items = sorted((p, k) for k, p in pvals.items() if p is not None)
    m, passed, ok = len(items), {}, True
    for i, (p, k) in enumerate(items):
        ok = ok and p <= alpha / (m - i)
        passed[k] = ok
    for k, p in pvals.items():
        passed.setdefault(k, False)
    return passed


def verdicts(res, power=None):
    """The fixed reading rules. power: dict claim -> planted power at the strong effect (None = not yet known)."""
    ps = {k: (v["p"] if v else None) for k, v in res.items()}
    passed = holm(ps)
    out = {}
    for claim in "ABCD":
        tests = [t for t in TESTS if CLAIM_OF[t] == claim]
        if claim == "A":
            hit = passed["A_row"]
        else:
            hit = any(passed[t] for t in tests)
        powered = power is None or power.get(claim, 0) >= POWER_GATE
        if not powered:
            v = "cannot tell"
        elif hit:
            v = "lead"
        elif claim == "A" and passed["A_page"]:
            v = "cannot tell"           # same-page reuse alone can do this (LABELREF.md)
        else:
            v = "nothing"
        out[claim] = v
    return {"passes_holm": passed, "verdicts": out}
