"""Plant-crib test: the shared engine (round 12, item 3). New file; nothing old is touched.

Everything that decides a result is FIXED HERE, before any manuscript data is scored:
units, name forms, the five test families, the number of shuffles, the pass marks and the correction for running
several tests. The planted proof (src/crib_planted_run.py) and the real run (src/crib_real.py) both call this file,
so the manuscript is tested with exactly the code that was proven on planted data.

No word is given a meaning anywhere. A test only asks whether the pairing of name lists with pages beats chance.

A "set" handed to the tests is:
    pages : list of pages, each a list of words; a word is a string of signs, ONE character per sign
    lists : list (same length) of candidate lists; a candidate is a dict
            {"plant": id, "forms": [str, ...], "first": str, "genus": str or None}
            forms are plain-letter spellings (a-z only); "first" is the name's first word (forms[0])
    book  : every page of the book (list of word lists), used only to judge how page-unique a word is
    opener: set of signs counted as an opening tall sign (stripped in the "first_stripped" unit)
"""
import math
import random
from collections import Counter

import numpy as np

# ---------------------------------------------------------------- fixed choices (do not change after publishing)

SEED = 20261226
N_SHUFFLE_CHEAP = 10_000          # tests 1-4: list-to-page shuffles per run
N_SHUFFLE_TABLE_MAIN = 2_000      # one-table test, main set: shuffles (whole fit redone each time)
N_SHUFFLE_TABLE_SECOND = 600      # one-table test, secondary set (bigger, so slower): shuffles. Both are enough
                                  # for p = 1/(N+1) to reach the table pass mark below (it needs N >= 600)
FAMILY_ALPHA = 0.01               # at most 1 false alarm in 100 per test family

UNITS = ["first", "first_stripped", "unique"]   # counted units
CONTROL = "random_mid"                          # comparison slot, never counted as evidence
CHEAP_TESTS = ["length", "shape", "pairs", "recurrence"]
TABLE_UNIT = "first_stripped"                   # the one-table test uses this unit only
LANGUAGES = ["latin", "italian", "german"]
SETS = ["main", "secondary"]

# runs per family on the manuscript, and the per-run pass mark (Bonferroni inside each family)
RUNS_PER_CHEAP_FAMILY = len(UNITS) * len(LANGUAGES) * len(SETS)          # 18
RUNS_TABLE_FAMILY = 1 * len(LANGUAGES) * len(SETS)                        # 6
PASS_CHEAP = FAMILY_ALPHA / RUNS_PER_CHEAP_FAMILY                         # 0.000556
PASS_TABLE = FAMILY_ALPHA / RUNS_TABLE_FAMILY                             # 0.001667
CONTROL_CLEAN = 0.05              # a pass only counts if the random-word control of the same run has p > 0.05
MIN_PAGES = 10                    # a run with fewer pages (with names) than this is "cannot tell"

# one-table fit: fixed budget and a cap on the table's freedom
TABLE_FREE_SIGNS = 20             # only the 20 commonest signs of the training words get a letter; others never match
TABLE_RESTARTS = 2                # random starting tables
TABLE_SWEEPS = 5                  # at most 5 passes over the free signs per start
NOTHING = -1                      # a sign may stand for nothing
UNMAPPED = 99                     # a sign outside the cap: never equal to any letter
LETTERS = "abcdefghijklmnopqrstuvwxyz"

EVA_OPENERS = {"t", "k", "p", "f", "cth", "ckh", "cph", "cfh"}   # OPENER.md: gallows signs and their combined forms
EVA_ONE_CHAR = {"ch": "C", "sh": "S", "cth": "T", "ckh": "K", "cph": "P", "cfh": "F"}


def eva_sign_string(word, glyphs):
    """An EVA word as a string with one character per sign (ch -> C and so on)."""
    return "".join(EVA_ONE_CHAR.get(g, g) for g in glyphs(word))


def eva_openers_one_char():
    return {EVA_ONE_CHAR.get(g, g) for g in EVA_OPENERS}


# ---------------------------------------------------------------- name forms

def letters_only(text):
    """Lower case a-z only. Umlauts and accents lose their marks; sharp s becomes ss."""
    t = text.lower().replace("ß", "ss")
    for a, b in (("ä", "a"), ("ö", "o"), ("ü", "u"), ("à", "a"), ("è", "e"), ("é", "e"), ("ì", "i"), ("ò", "o"),
                 ("ù", "u"), ("ç", "c"), ("ñ", "n"), ("æ", "ae"), ("œ", "oe")):
        t = t.replace(a, b)
    return "".join(c if c in LETTERS else " " for c in t)


def name_forms(name):
    """A name's spellings used for matching: its first word, and the whole name run together."""
    words = letters_only(name).split()
    if not words:
        return []
    forms = [words[0]]
    if len(words) > 1:
        forms.append("".join(words))
    return forms


def candidate(plant, name, genus=None):
    forms = name_forms(name)
    if not forms:
        return None
    return {"plant": plant, "forms": forms, "first": forms[0], "genus": genus}


# ---------------------------------------------------------------- units (part A)

def units_of(pages, book, opener, page_ids):
    """The tested word of each page, for every unit. Returns {unit: [word, ...]} (None where a page has no words).

    first           first word of the page's first paragraph, as written
    first_stripped  the same with its first sign taken off if that sign is an opening tall sign
    unique          the single most page-unique word: highest (count on page) x log(pages / pages holding it),
                    the first word left out; ties go to the earliest
    random_mid      comparison slot: a word picked at random from the middle half of the page (seeded by page id)
    """
    df = Counter()
    for p in book:
        df.update(set(p))
    n_book = len(book)
    out = {u: [] for u in UNITS + [CONTROL]}
    for words, pid in zip(pages, page_ids):
        if not words:
            for u in out:
                out[u].append(None)
            continue
        w0 = words[0]
        out["first"].append(w0)
        out["first_stripped"].append(w0[1:] if len(w0) > 1 and w0[0] in opener else w0)
        cnt = Counter(words[1:])
        best, best_score = None, -1.0
        for w in words[1:]:
            s = cnt[w] * math.log(n_book / max(df[w], 1))
            if s > best_score + 1e-12:
                best, best_score = w, s
        out["unique"].append(best if best is not None else w0)
        rng = random.Random(f"{SEED}-mid-{pid}")
        lo, hi = len(words) // 4, max(len(words) // 4, (3 * len(words)) // 4 - 1)
        out[CONTROL].append(words[rng.randint(lo, hi)])
    return out


# ---------------------------------------------------------------- batched edit distance

def _pad(seqs, fill):
    L = max([len(s) for s in seqs] + [1])
    arr = np.full((len(seqs), L), fill, dtype=np.int32)
    for i, s in enumerate(seqs):
        if len(s):
            arr[i, :len(s)] = s
    return arr, np.array([len(s) for s in seqs], dtype=np.int32)


def batch_edit(A, la, B, lb):
    """Levenshtein distance for each row pair (A[p][:la[p]], B[p][:lb[p]]). A, B int arrays."""
    if len(la) == 0:
        return np.zeros(0, dtype=np.int32)
    A = A[:, :max(int(la.max()), 1)]
    B = B[:, :max(int(lb.max()), 1)]
    P, La = A.shape
    Lb = B.shape[1]
    out = lb.astype(np.int32).copy()                       # la == 0 -> distance lb
    ar = np.arange(Lb + 1, dtype=np.int16)[None, :]
    prev = np.tile(np.arange(Lb + 1, dtype=np.int16), (P, 1))
    for i in range(1, La + 1):
        ne = (A[:, i - 1:i] != B).astype(np.int16)
        base = np.empty_like(prev)
        base[:, 0] = i
        base[:, 1:] = np.minimum(prev[:, :-1] + ne, prev[:, 1:] + 1)
        # insertions: cur[j] = min over k <= j of base[k] + (j - k), a running minimum
        cur = np.minimum.accumulate(base - ar, axis=1) + ar
        sel = la == i
        if sel.any():
            out[sel] = cur[sel, lb[sel]].astype(np.int32)
        prev = cur
    return out


def similarity(A, la, B, lb):
    """1 - normalised edit distance; 0 when either side is empty."""
    d = batch_edit(A, la, B, lb)
    m = np.maximum(la, lb)
    sim = np.where(m > 0, 1.0 - d / np.maximum(m, 1), 0.0)
    return np.where((la == 0) | (lb == 0), 0.0, sim)


def repeat_profile(s):
    """Letter-repeat shape: for each position, how far back the same symbol last occurred (0 = new).
    'alkanet' -> 0 0 0 3 0 0 0. An extra sign in front only shifts the profile by one place."""
    last, out = {}, []
    for k, c in enumerate(s):
        out.append(k - last[c] if c in last else 0)
        last[c] = k
    return out


# ---------------------------------------------------------------- per-(page, list) score matrices

def _forms_index(lists):
    """Flatten every form of every list. Returns (forms, owner list index, candidate first-word lengths per list)."""
    forms, owner = [], []
    for j, lst in enumerate(lists):
        for c in lst:
            for f in c["forms"]:
                forms.append(f)
                owner.append(j)
    return forms, np.array(owner, dtype=np.int64)


def shape_matrix(words, lists):
    """S[i, j] = best repeat-shape similarity between page i's word and any form of list j."""
    forms, owner = _forms_index(lists)
    n, m = len(words), len(lists)
    S = np.zeros((n, m))
    if not forms:
        return S
    wp = [repeat_profile(w) if w else [] for w in words]
    fp = [repeat_profile(f) for f in forms]
    ii = np.repeat(np.arange(n), len(forms))
    ff = np.tile(np.arange(len(forms)), n)
    A, la = _pad([wp[i] for i in range(n)], -1)
    B, lb = _pad(fp, -2)
    sim = similarity(A[ii], la[ii], B[ff], lb[ff]).reshape(n, len(forms))
    for j in range(m):
        cols = np.nonzero(owner == j)[0]
        if len(cols):
            S[:, j] = sim[:, cols].max(axis=1)
    return S


def list_name_length(lst):
    """Length used by the length test: the median first-word length of the list's candidates (no picking)."""
    return float(np.median([len(c["first"]) for c in lst]))


def related_matrix(lists):
    """R[a, b] = 1 if lists a and b hold candidates of the same genus, or names with the same first three letters."""
    m = len(lists)
    keys = []
    for lst in lists:
        k = set()
        for c in lst:
            if c.get("genus"):
                k.add(("g", c["genus"].lower()))
            if len(c["first"]) >= 3:
                k.add(("f", c["first"][:3]))
        keys.append(k)
    R = np.zeros((m, m), dtype=bool)
    for a in range(m):
        for b in range(a + 1, m):
            if keys[a] & keys[b]:
                R[a, b] = R[b, a] = True
    return R


def overlap_matrix(lists):
    """O[a, b] = 1 if lists a and b share a candidate plant."""
    m = len(lists)
    plants = [{c["plant"] for c in lst} for lst in lists]
    O = np.zeros((m, m), dtype=bool)
    for a in range(m):
        for b in range(a + 1, m):
            if plants[a] & plants[b]:
                O[a, b] = O[b, a] = True
    return O


def word_distance_matrix(words):
    """D[i, j] = normalised edit distance (on signs) between the tested words of pages i and j."""
    n = len(words)
    seqs = [[ord(c) for c in (w or "")] for w in words]
    A, la = _pad(seqs, -1)
    ii, jj = np.triu_indices(n, 1)
    sim = similarity(A[ii], la[ii], A[jj], la[jj])
    D = np.zeros((n, n))
    D[ii, jj] = 1.0 - sim
    D[jj, ii] = 1.0 - sim
    return D


def occurrence_matrix(words, pages):
    """Occ[i, j] = 1 if page i's tested word is written anywhere on page j (j != i)."""
    sets = [set(p) for p in pages]
    n = len(words)
    Occ = np.zeros((n, n))
    for i, w in enumerate(words):
        if not w:
            continue
        for j in range(n):
            if j != i and w in sets[j]:
                Occ[i, j] = 1.0
    return Occ


# ---------------------------------------------------------------- shuffles

def permutations(n, n_shuffle, seed):
    rng = np.random.default_rng(seed)
    return np.array([rng.permutation(n) for _ in range(n_shuffle)], dtype=np.int64)


def p_upper(real, null):
    """Share of shuffles at least as large as the real value, with the real pairing counted in (k+1)/(N+1)."""
    null = np.asarray(null)
    return float((1 + np.sum(null >= real - 1e-12)) / (len(null) + 1))


def _rank(x):
    order = np.argsort(x, kind="mergesort")
    r = np.empty(len(x))
    r[order] = np.arange(len(x), dtype=float)
    xs = np.asarray(x)[order]
    i = 0
    while i < len(xs):                                 # average ranks for ties
        j = i
        while j + 1 < len(xs) and xs[j + 1] == xs[i]:
            j += 1
        if j > i:
            r[order[i:j + 1]] = (i + j) / 2.0
        i = j + 1
    return r


def _pair_stat(M, Ds, perms, chunk=500):
    """For each shuffle pi: mean of D over pairs (i, j) with M[pi i, pi j] minus mean over the other pairs.
    Ds: stacked (u, n, n), one matrix per unit. Returns real (u,) and null (N, u)."""
    u, n, _ = Ds.shape
    off = ~np.eye(n, dtype=bool)
    Dflat = Ds.reshape(u, n * n).T.astype(np.float32)  # (n*n, u)
    total = (Ds * off[None]).reshape(u, -1).sum(axis=1)
    n_off = off.sum()

    def stat(Mp):                                      # Mp: (k, n*n) bool
        a = Mp.sum(axis=1).astype(float)
        s_in = (Mp.astype(np.float32) @ Dflat).astype(float)             # (k, u)
        with np.errstate(invalid="ignore", divide="ignore"):
            mean_in = s_in / a[:, None]
            mean_out = (total[None, :] - s_in) / (n_off - a)[:, None]
        return mean_in - mean_out

    real = stat((M & off).reshape(1, -1))[0]
    null = []
    for s in range(0, len(perms), chunk):
        P = perms[s:s + chunk]
        Mp = M[P[:, :, None], P[:, None, :]] & off[None]
        null.append(stat(Mp.reshape(len(P), -1)))
    return real, np.vstack(null)


def cheap_tests(pages, lists, book, opener, page_ids, n_shuffle=N_SHUFFLE_CHEAP, seed=SEED, units=None):
    """Tests 1-4 on one set, for every unit (and the control slot). Returns {unit: {test: {...}}}.

    1 length      rank correlation between tested-word length (signs) and the list's median name length
    2 shape       sum over pages of the best repeat-shape similarity between the word and any candidate
    3 pairs       pages whose lists share a genus or a name start: are their words closer (edit distance)?
    4 recurrence  is a page's word written on pages whose lists share a plant more often than on other pages?
    Every shuffle deals the whole lists to other pages (sizes kept) and redoes the best-candidate pick.
    """
    keep = [i for i, (p, l) in enumerate(zip(pages, lists)) if p and l]
    pages = [pages[i] for i in keep]
    lists = [lists[i] for i in keep]
    page_ids = [page_ids[i] for i in keep]
    n = len(pages)
    units = units or (UNITS + [CONTROL])
    res = {"n_pages": n}
    if n < 4:
        return res
    U = units_of(pages, book, opener, page_ids)
    perms = permutations(n, n_shuffle, seed)
    R = related_matrix(lists)
    O = overlap_matrix(lists)
    name_len = np.array([list_name_length(l) for l in lists])
    rn = _rank(name_len)
    Ds, Occs = [], []
    for u in units:
        words = U[u]
        wl = np.array([len(w) for w in words], dtype=float)
        rw = _rank(wl)
        out = {}
        # 1 length: Spearman = Pearson on ranks
        rwc = rw - rw.mean()
        rnc = rn - rn.mean()
        den = math.sqrt((rwc ** 2).sum() * (rnc ** 2).sum())
        if den > 0:
            real = float((rwc * rnc).sum() / den)
            null = (rnc[perms] * rwc[None, :]).sum(axis=1) / den
            out["length"] = {"stat": real, "null_mean": float(null.mean()), "null_sd": float(null.std()),
                             "p": p_upper(real, null)}
        else:
            out["length"] = {"stat": None, "p": 1.0}
        # 2 shape
        S = shape_matrix(words, lists)
        real = float(np.trace(S))
        null = S[np.arange(n)[None, :], perms].sum(axis=1)
        out["shape"] = {"stat": real, "null_mean": float(null.mean()), "null_sd": float(null.std()),
                        "p": p_upper(real, null)}
        res[u] = out
        Ds.append(word_distance_matrix(words))
        Occs.append(occurrence_matrix(words, pages))
    res["related_pairs"] = int(R.sum() // 2)
    res["overlap_pairs"] = int(O.sum() // 2)
    # 3 pairs: unrelated mean distance minus related mean distance (bigger = related words more alike)
    if R.any():
        real, null = _pair_stat(R, np.stack(Ds), perms)
        for k, u in enumerate(units):
            r, nl = -real[k], -null[:, k]
            nl = nl[np.isfinite(nl)]
            res[u]["pairs"] = {"stat": float(r), "null_mean": float(nl.mean()), "null_sd": float(nl.std()),
                               "p": p_upper(r, nl) if np.isfinite(r) else 1.0}
    else:
        for u in units:
            res[u]["pairs"] = {"stat": None, "p": None, "why": "no related pairs"}
    # 4 recurrence: occurrence rate on overlapping pages minus on the others
    if O.any():
        real, null = _pair_stat(O, np.stack(Occs), perms)
        for k, u in enumerate(units):
            nl = null[:, k]
            nl = nl[np.isfinite(nl)]
            res[u]["recurrence"] = {"stat": float(real[k]), "null_mean": float(nl.mean()),
                                    "null_sd": float(nl.std()),
                                    "p": p_upper(real[k], nl) if np.isfinite(real[k]) else 1.0}
    else:
        for u in units:
            res[u]["recurrence"] = {"stat": None, "p": None, "why": "no overlapping lists"}
    return res


# ---------------------------------------------------------------- one-table test (part C)

class Table:
    """One sign-to-letter table for the whole book, fitted on training pages, frozen for scoring."""

    def __init__(self, words, lists, free_signs=TABLE_FREE_SIGNS):
        self.signs = sorted({c for w in words for c in w})
        self.sid = {c: k for k, c in enumerate(self.signs)}
        cnt = Counter(c for w in words for c in w)
        self.free = [self.sid[c] for c, _ in sorted(cnt.items(), key=lambda x: (-x[1], x[0]))[:free_signs]]


def _encode_words(words, sid, pad_sign):
    seqs = [[sid.get(c, pad_sign) for c in w] for w in words]
    return _pad(seqs, pad_sign)


def _forms_arrays(lists):
    forms, owner = [], []
    for j, lst in enumerate(lists):
        for c in lst:
            for f in c["forms"]:
                forms.append([LETTERS.index(ch) for ch in f])
                owner.append(j)
    B, lb = _pad(forms, -2)
    return B, lb, np.array(owner, dtype=np.int64)


def _decode(W, table_vals):
    """W: (k, L) sign ids (pad = last id, mapped to NOTHING). Returns compressed letter arrays and lengths."""
    vals = table_vals[W]
    keep = vals != NOTHING
    order = np.argsort(~keep, axis=-1, kind="stable")
    comp = np.take_along_axis(vals, order, axis=-1)
    ln = keep.sum(axis=-1).astype(np.int32)
    comp = np.where(np.arange(comp.shape[-1])[None, :] < ln[..., None], comp, -3)
    return comp.astype(np.int32), ln


def _page_scores(W, lw_rows, B, lb, owner, rows, table_vals):
    """Best similarity per row (page) between decoded word and any form of that row's list."""
    comp, ln = _decode(W[rows], table_vals)
    # pairs: each row with each of its forms
    pr, pf = [], []
    for k, r in enumerate(rows):
        f = lw_rows[r]
        pr.extend([k] * len(f))
        pf.extend(f)
    pr = np.array(pr, dtype=np.int64)
    pf = np.array(pf, dtype=np.int64)
    sim = similarity(comp[pr], ln[pr], B[pf], lb[pf])
    best = np.zeros(len(rows))
    np.maximum.at(best, pr, sim)
    return best


def fit_and_score(words, lists, train, test, seed, restarts=TABLE_RESTARTS, sweeps=TABLE_SWEEPS):
    """Fit one table on the train pages (coordinate ascent, fixed budget), score the test pages with it frozen.
    Returns (test score = summed best similarity, train score, table as {sign: letter or '' or '?'})."""
    rng = np.random.default_rng(seed)
    T = Table([words[i] for i in train], [lists[i] for i in train])
    n_signs = len(T.signs)
    pad = n_signs                                      # extra id for padding and unseen signs
    W, _ = _encode_words(words, T.sid, pad)
    B, lb, owner = _forms_arrays(lists)
    forms_of = {j: list(np.nonzero(owner == j)[0]) for j in range(len(lists))}
    rows_forms = {i: forms_of[i] for i in range(len(words))}
    train = np.array(train)
    options = np.array(list(range(26)) + [NOTHING], dtype=np.int32)
    k_opt = len(options)
    plan = {}                                          # per free sign: rows holding it, and the (row, form) pairs
    for s in T.free:
        rows = [int(i) for i in train if (W[i] == s).any()]
        if not rows:
            continue
        rp = np.concatenate([[q] * len(rows_forms[r]) for q, r in enumerate(rows)]).astype(np.int64)
        fp = np.concatenate([rows_forms[r] for r in rows]).astype(np.int64)
        nr = len(rows)
        pr = (np.arange(k_opt)[:, None] * nr + rp[None, :]).ravel()
        pf = np.tile(fp, k_opt)
        plan[s] = (rows, W[rows], pr, pf, B[pf], lb[pf])
    best_vals, best_score = None, -1.0
    for _ in range(restarts):
        vals = np.full(n_signs + 1, UNMAPPED, dtype=np.int32)
        vals[pad] = NOTHING
        vals[T.free] = rng.integers(0, 26, size=len(T.free))
        page_score = _page_scores(W, rows_forms, B, lb, owner, list(train), vals)
        score_of = dict(zip(train.tolist(), page_score))
        for _sweep in range(sweeps):
            changed = False
            for s in rng.permutation(T.free):
                if s not in plan:
                    continue
                rows, Wr, pr, pf, Bp, lbp = plan[s]
                nr = len(rows)
                cur = sum(score_of[r] for r in rows)
                big_vals = np.tile(vals, (k_opt, 1))
                big_vals[:, s] = options
                dec = big_vals[np.arange(k_opt)[:, None, None], Wr[None, :, :]].reshape(k_opt * nr, -1)
                keep = dec != NOTHING
                order = np.argsort(~keep, axis=-1, kind="stable")
                C = np.take_along_axis(dec, order, axis=-1)
                Ln = keep.sum(axis=-1).astype(np.int32)
                C = np.where(np.arange(C.shape[1])[None, :] < Ln[:, None], C, -3).astype(np.int32)
                sim = similarity(C[pr], Ln[pr], Bp, lbp)
                best = np.zeros(k_opt * nr)
                np.maximum.at(best, pr, sim)
                per_opt = best.reshape(k_opt, nr)
                totals = per_opt.sum(axis=1)
                o_best = int(np.argmax(totals))
                if totals[o_best] > cur + 1e-9 and options[o_best] != vals[s]:
                    vals[s] = options[o_best]
                    for q, r in enumerate(rows):
                        score_of[r] = per_opt[o_best, q]
                    changed = True
            if not changed:
                break
        total = sum(score_of.values())
        if total > best_score + 1e-9:
            best_score, best_vals = total, vals.copy()
    test_score = float(_page_scores(W, rows_forms, B, lb, owner, list(test), best_vals).sum()) if len(test) else 0.0
    table = {}
    for c, k in T.sid.items():
        v = best_vals[k]
        table[c] = "" if v == NOTHING else "?" if v == UNMAPPED else LETTERS[v]
    return test_score, best_score, table


def table_test(pages, lists, book, opener, page_ids, n_shuffle, seed=SEED, unit=TABLE_UNIT, time_limit=None):
    """Part C. Split pages in half (fixed by seed), fit on one half, score the other with the table frozen.
    Chance: deal the lists to other pages (sizes kept), refit from scratch, rescore; n_shuffle times."""
    import time
    keep = [i for i, (p, l) in enumerate(zip(pages, lists)) if p and l]
    pages = [pages[i] for i in keep]
    lists = [lists[i] for i in keep]
    page_ids = [page_ids[i] for i in keep]
    n = len(pages)
    if n < 4:
        return {"n_pages": n, "p": None}
    words = units_of(pages, book, opener, page_ids)[unit]
    rng = np.random.default_rng(seed)
    order = rng.permutation(n)
    train, test = sorted(order[: n // 2].tolist()), sorted(order[n // 2:].tolist())
    real, real_train, _table = fit_and_score(words, lists, train, test, seed)
    perms = permutations(n, n_shuffle, seed + 1)
    null = []
    t0 = time.time()
    for k, pi in enumerate(perms):
        if time_limit and time.time() - t0 > time_limit:
            break
        sl = [lists[j] for j in pi]
        s, _, _ = fit_and_score(words, sl, train, test, seed)
        null.append(s)
    null = np.array(null)
    return {"n_pages": n, "n_train": len(train), "n_test": len(test), "stat": real, "train_score": real_train,
            "null_mean": float(null.mean()) if len(null) else None,
            "null_sd": float(null.std()) if len(null) else None,
            "n_shuffles_done": int(len(null)), "p": p_upper(real, null) if len(null) else None}
