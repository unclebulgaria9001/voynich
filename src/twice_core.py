"""The plants-come-twice test (TWICE-PLAN.md): the shared machinery. Groups, the three ways of comparing text, the
scores, the exact sheet shuffle, the nearness gate, Holm and the fixed reading rules.

Used by the planted proof on fake pages (src/twice_plant.py) and by the one real run (src/twice_real.py). Nothing in
this file loads any page: it works on whatever pages it is given.

THE QUESTION (no word is given a meaning): the whole-plant pages come back late in the book (folio 87 on). Do the
late plant pages read differently from the early plant pages, and is their text closer to the recipe pages' text
than the early plant pages' text is?

GROUPS (fixed before any real statistic; all Currier A and scribe 1 by the transliteration's tags, so the writing
style and the hand are the same in all three groups by construction):
  early   herbal pages, Currier A, hand 1, leaf 1 to 57 (f1v to f56v; f57r is Currier B)
  late    herbal pages, Currier A, hand 1, leaf 87 or later (f87, f90, f93, f96)
  recipe  pharmaceutical pages, Currier A, hand 1 (f88, f89, f100, f101)
Left out: the late Currier B plant pages (f94, f95; hand 3, a hand no early plant page has, and no recipe page is
Currier B), the early Currier B plant pages, and the middle plant pages f65 and f66v.

TEXT USED: running text only (lines of kind P...). A word with an unreadable sign ('?' or '*') is dropped.

THE THREE WAYS OF COMPARING TEXT ("families"), each a stream of features per word:
  words   the whole word (a tuple of signs; loader.glyphs counts ch, sh, cth, ckh, cph, cfh as one sign)
  form    two features per word: its first two signs and its last two signs (a word of one sign uses that sign)
  length  the word's length class in signs: 1-2, 3, 4, 5, 6, 7, 8 or more

THE SCORES, per page and family. A reference text is turned into a word-feature frequency table, smoothed by adding
0.5 to every count over a fixed list of all features seen in the three groups. For a page:
  close_H  the average, over the page's features, of log(frequency in the early-plant reference)
  lean     the average, over the page's features seen in at least one of the two references, of
           log(frequency in the recipe reference) - log(frequency in the early-plant reference)
  (Features seen in neither reference are left out of the lean, so a page full of words foreign to both groups does
  not drift towards zero, which would look like "less plant-like, so more recipe-like".)
NEARNESS RULE: no reference ever includes a page whose leaf number is within 5 of the page being scored (so the
late pages f87 and f90 are never compared with f88 and f89, which sit in the same gathering of leaves). Every
reference is a random sample of exactly n_ref words from the pages it may use (n_ref = the smallest such pool any
page has), drawn K_DRAWS times; the scores are averaged over the draws.

THE UNIT is the folded sheet (quire + bifolio tags). The late pages sit on only 2 sheets (f87+f90, f93+f96). A
sheet's score is the word-weighted average of its pages' scores. The chance test deals the "late" label to every
possible choice of 2 sheets among the early and late sheets (exact, every choice once: 231 choices).

THE CANDIDATE TESTS (one-sided):
  Q2 closer to recipe, per family:   the lean is higher for the late sheets.
  Q1 reads differently, per family:  close_H is lower for the late sheets.
  The planted proof decides, on fake books only, which of these six can reach the power bar (0.6 at the strong
  effect of the test's own plant, with Holm over all six). Only those form the counted family: the real run computes
  only them, and Holm at 0.05 runs over exactly them. The family is written in results/twice_planted.json.
NEARNESS GATE, per family (3 more tests, not in Holm, uncorrected so it trips easily): among early pages, is the
  mean similarity (cosine of feature counts) of page pairs 6 to 14 leaves apart higher than of pairs 30 or more
  leaves apart? Chance test: the order of the gatherings 1 to 7 shuffled (all 5,040 orders). If p <= 0.05, nearness
  reaches past the 5-leaf rule, and that family can give no "lead" (only "cannot tell").
"""
import itertools
import re

import numpy as np

ALPHA = 0.05
POWER_GATE = 0.6
GATE_ALPHA = 0.05
FAMILIES = ["words", "form", "length"]
QUESTIONS = {"Q1": "reads differently from the early plant pages", "Q2": "closer to the recipe pages"}
ALL_TESTS = [f"{q}_{f}" for q in ("Q1", "Q2") for f in FAMILIES]      # 6 candidate tests; the proof picks the family
GATES = [f"gate_{f}" for f in FAMILIES]                               # 3 gate checks
EXCLUDE_WITHIN = 5            # leaves
GATE_NEAR = (6, 14)           # leaves apart
GATE_FAR = 30                 # leaves apart or more
QUIRE_LEAVES = 8              # gatherings 1 to 7 each hold leaves 8(k-1)+1 .. 8k
SMOOTH = 0.5
K_DRAWS = 20
BAD = re.compile(r"[?*]")


def leaf_number(leaf):
    m = re.match(r"f(\d+)", leaf)
    return int(m.group(1)) if m else None


def role_of(section, language, hand, leafno):
    """The fixed group rule. Returns 'early', 'late', 'recipe' or None."""
    if language != "A" or hand != "1" or leafno is None:
        return None
    if section == "herbal" and 1 <= leafno <= 57:
        return "early"
    if section == "herbal" and leafno >= 87:
        return "late"
    if section == "pharmaceutical":
        return "recipe"
    return None


def running_words(page, glyphs):
    """Running-text words of a loader Page, as sign tuples; words with an unreadable sign are dropped."""
    return [tuple(glyphs(w)) for l in page.lines if l.kind[:1] == "P" for w in l.words if w and not BAD.search(w)]


def lclass(n):
    return 2 if n <= 2 else min(n, 8)


def features(word, family):
    if family == "words":
        return [("w",) + tuple(word)]
    if family == "form":
        return [("b",) + tuple(word[:2]), ("e",) + tuple(word[-2:])]
    return [("l", lclass(len(word)))]


class Book:
    """pages: list of dicts with keys name, role, leafno, sheet, words (list of sign tuples)."""

    def __init__(self, pages):
        self.pages = [p for p in pages if p["role"] in ("early", "late", "recipe")]
        self.names = [p["name"] for p in self.pages]
        self.role = np.array([p["role"] for p in self.pages])
        self.leaf = np.array([p["leafno"] for p in self.pages])
        self.sheet = [p["sheet"] for p in self.pages]
        self.nwords = np.array([len(p["words"]) for p in self.pages])
        # feature ids per family: for each page an (n_words, m) int array
        self.feat, self.V = {}, {}
        for fam in FAMILIES:
            ids = {}
            per = []
            for p in self.pages:
                rows = [[ids.setdefault(f, len(ids)) for f in features(w, fam)] for w in p["words"]]
                m = 2 if fam == "form" else 1
                per.append(np.array(rows, dtype=np.int64).reshape(-1, m))
            self.feat[fam], self.V[fam] = per, len(ids)
        P = len(self.pages)
        far = np.abs(self.leaf[:, None] - self.leaf[None, :]) > EXCLUDE_WITHIN
        self.allowed_R = [np.where(far[i] & (self.role == "recipe"))[0] for i in range(P)]
        self.allowed_H = [np.where(far[i] & (self.role == "early"))[0] for i in range(P)]
        self.scored = np.where(np.isin(self.role, ["early", "late"]))[0]
        pool = lambda idx: int(self.nwords[idx].sum())
        self.n_ref = min(min(pool(self.allowed_R[i]), pool(self.allowed_H[i])) for i in self.scored)
        # sheets of early and late pages
        self.sheets = sorted({self.sheet[i] for i in self.scored})
        self.sheet_role = {s: {self.role[i] for i in self.scored if self.sheet[i] == s} for s in self.sheets}
        assert all(len(v) == 1 for v in self.sheet_role.values()), "a sheet holds both early and late pages"
        self.sheet_role = {s: v.pop() for s, v in self.sheet_role.items()}

    def shape(self):
        """Counts only: what each test will use."""
        by = lambda r: [n for n, x in zip(self.names, self.role) if x == r]
        return {
            "early pages": by("early"), "late pages": by("late"), "recipe pages": by("recipe"),
            "running words by page": {n: int(w) for n, w in zip(self.names, self.nwords)},
            "sheet of each page": dict(zip(self.names, self.sheet)),
            "early sheets": [s for s in self.sheets if self.sheet_role[s] == "early"],
            "late sheets": [s for s in self.sheets if self.sheet_role[s] == "late"],
            "reference size (words per draw)": self.n_ref,
            "recipe pages each late page may be compared with": {
                self.names[i]: [self.names[j] for j in self.allowed_R[i]] for i in self.scored
                if self.role[i] == "late"},
        }


# ----------------------------------------------------------------------------------------------- scores
def page_scores(book, seed, k_draws=K_DRAWS):
    """Scores for every early and late page, per family. Returns dict fam -> (close_H, lean), each an array over
    book.pages (NaN for recipe pages).
      close_H  average over the page's features of log(smoothed frequency in the early-plant reference sample)
      lean     average, over the page's features SEEN in at least one of the two reference samples, of
               log(frequency in the recipe sample) - log(frequency in the early-plant sample)
    Features seen in neither sample are left out of the lean, so a page full of words foreign to both groups does
    not drift towards zero (which would look like "less plant-like, so more recipe-like")."""
    rng = np.random.default_rng(seed)
    P = len(book.pages)
    out = {}
    pooled = {}       # reference features, by family and allowed pages
    for fam in FAMILIES:
        V = book.V[fam]
        cH, ln = np.full(P, np.nan), np.full(P, np.nan)
        for i in book.scored:
            x = book.feat[fam][i].ravel()
            pools = []
            for acc_idx in (book.allowed_R[i], book.allowed_H[i]):
                key = (fam, tuple(acc_idx))
                if key not in pooled:
                    pooled[key] = np.concatenate([book.feat[fam][j] for j in acc_idx], axis=0)
                pools.append(pooled[key])
            sH = sL = 0.0
            for _ in range(k_draws):
                cnt = []
                for pool in pools:
                    pick = rng.choice(len(pool), size=book.n_ref, replace=False)
                    cnt.append(np.bincount(pool[pick].ravel(), minlength=V))
                lR, lH = (np.log((c + SMOOTH) / (c.sum() + SMOOTH * V)) for c in cnt)
                seen = (cnt[0][x] + cnt[1][x]) > 0
                sH += lH[x].mean()
                sL += (lR[x][seen] - lH[x][seen]).mean() if seen.any() else 0.0
            cH[i], ln[i] = sH / k_draws, sL / k_draws
        out[fam] = (cH, ln)
    return out


def sheet_values(book, per_page):
    """per_page: array over pages -> dict sheet -> word-weighted average over its pages (features weigh equally;
    every page of a sheet has the same number of features per word, so word weights are used)."""
    vals = {}
    for s in book.sheets:
        idx = [i for i in book.scored if book.sheet[i] == s]
        w = book.nwords[idx].astype(float)
        vals[s] = float(np.sum(per_page[idx] * w) / w.sum())
    return vals


def exact_p(book, vals, higher=True):
    """One-sided p over every choice of the late sheets' number of sheets among all early + late sheets.
    Statistic: mean of the chosen sheets minus mean of the rest. p = share of choices at or beyond the real one."""
    sheets = book.sheets
    v = np.array([vals[s] for s in sheets])
    late = [k for k, s in enumerate(sheets) if book.sheet_role[s] == "late"]
    n, m = len(sheets), len(late)
    tot = v.sum()

    def stat(chosen):
        a = v[list(chosen)].sum()
        return a / m - (tot - a) / (n - m)

    obs = stat(late)
    null = np.array([stat(c) for c in itertools.combinations(range(n), m)])
    beyond = (null >= obs - 1e-12) if higher else (null <= obs + 1e-12)
    return {"observed late minus rest": round(float(obs), 5), "direction tested": "higher" if higher else "lower",
            "choices": int(len(null)), "choices at or beyond": int(beyond.sum()), "p": float(np.mean(beyond))}


# ----------------------------------------------------------------------------------------------- nearness gate
_GATE_CACHE = {}


def gate_test(book):
    """Per family: early pages' pairwise cosine similarity, pairs 6-14 leaves apart against 30+ apart, with the order
    of gatherings 1-7 shuffled (every order once)."""
    early = [i for i in range(len(book.pages)) if book.role[i] == "early"]
    leaf = book.leaf[early]
    q = (leaf - 1) // QUIRE_LEAVES                  # 0..6
    off = (leaf - 1) % QUIRE_LEAVES
    I, J = np.triu_indices(len(early), 1)
    key = tuple(leaf.tolist())
    if key not in _GATE_CACHE:
        perms = np.array(list(itertools.permutations(range(7))), dtype=np.int64)   # slot of each gathering
        ident = int(np.where((perms == np.arange(7)).all(axis=1))[0][0])
        near_m, far_m = [], []
        for s in range(0, len(perms), 1000):
            pr = perms[s:s + 1000]
            pos = pr[:, q] * QUIRE_LEAVES + off[None, :]
            d = np.abs(pos[:, I] - pos[:, J])
            near_m.append((d >= GATE_NEAR[0]) & (d <= GATE_NEAR[1]))
            far_m.append(d >= GATE_FAR)
        _GATE_CACHE[key] = (np.concatenate(near_m), np.concatenate(far_m), ident)
    near, far, ident = _GATE_CACHE[key]
    out = {}
    for fam in FAMILIES:
        V = book.V[fam]
        C = np.zeros((len(early), V))
        for k, i in enumerate(early):
            np.add.at(C[k], book.feat[fam][i].ravel(), 1)
        C /= np.linalg.norm(C, axis=1, keepdims=True)
        sim = (C @ C.T)[I, J]
        nm = (near * sim).sum(1) / np.maximum(near.sum(1), 1)
        fm = (far * sim).sum(1) / np.maximum(far.sum(1), 1)
        st = nm - fm
        obs = st[ident]
        out[f"gate_{fam}"] = {"observed": round(float(obs), 5), "null_mean": round(float(st.mean()), 5),
                              "orders": int(len(st)), "p": float(np.mean(st >= obs - 1e-12)),
                              "pairs near": int(near[ident].sum()), "pairs far": int(far[ident].sum())}
    return out


# ----------------------------------------------------------------------------------------------- all tests
def run_all(book, seed, tests=ALL_TESTS):
    """The listed tests (and always the three nearness gates). The real run lists only the frozen family."""
    sc = page_scores(book, seed)
    res = {}
    for fam in FAMILIES:
        cH, ln = sc[fam]
        if f"Q2_{fam}" in tests:
            b = exact_p(book, sheet_values(book, ln), higher=True)
            res[f"Q2_{fam}"] = {"lean": b, "p": b["p"]}
        if f"Q1_{fam}" in tests:
            c = exact_p(book, sheet_values(book, cH), higher=False)
            res[f"Q1_{fam}"] = {"close_H": c, "p": c["p"]}
    res.update(gate_test(book))
    return res


def holm(pvals, alpha=ALPHA):
    items = sorted((p, k) for k, p in pvals.items() if p is not None)
    m, passed, ok = len(items), {}, True
    for i, (p, k) in enumerate(items):
        ok = ok and p <= alpha / (m - i)
        passed[k] = ok
    for k in pvals:
        passed.setdefault(k, False)
    return passed


def verdicts(res, family, power=None):
    """The fixed reading rules. family: the counted tests (Holm runs over exactly these). power: dict test name ->
    planted power at the strong effect of that test's own plant (None while the proof is being made). Per question:
      a test counts only if it is in the family and its power is at least 0.6;
      "lead"        if a counted test of the question passes Holm and its family's nearness gate did not trip;
      "cannot tell" if the question has no counted test, or if every counted test that passes Holm had its gate
                    trip;
      "nothing"     otherwise."""
    passed = holm({k: res[k]["p"] for k in family})
    gate_trip = {f: res[f"gate_{f}"]["p"] <= GATE_ALPHA for f in FAMILIES}
    out = {}
    for q in ("Q1", "Q2"):
        counted = [t for t in family if t.startswith(q) and (power is None or power.get(t, 0) >= POWER_GATE)]
        hits = [t for t in counted if passed[t]]
        if not counted:
            out[q] = "cannot tell"
        elif any(not gate_trip[t.split("_", 1)[1]] for t in hits):
            out[q] = "lead"
        elif hits:
            out[q] = "cannot tell"
        else:
            out[q] = "nothing"
    return {"passes_holm": passed, "gate_tripped": gate_trip, "verdicts": out}
