"""Shared parts for the cycles test (CYCLES.md): data, sequences, lag scans, shuffles, Holm.

Question: do counts or rhythms of 28, 29 or 30 show up in the zodiac labels or the bathing pages more than
chance? Nothing here reads meaning into any word. Open pages only (loader.load()).
"""
import math
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, load, glyphs          # noqa: E402
from pagetail_run import SWITCHES              # noqa: E402

SEED = 20261226
MIN_PAIRS = 10            # a lag is tested only if it has at least this many usable pairs
CYCLE_LAGS = (28, 29, 30)
NAMED_LAGS = (7, 14, 28, 29, 30)
LABEL_LAGS = list(range(2, 41))
TEXT_LAGS = list(range(2, 61))
TOP_WORDS = 5
SWITCH_NAMES = list(SWITCHES)


# ---------------------------------------------------------------- data

def leaf_number(page):
    m = re.match(r"f(\d+)", page.name)
    return int(m.group(1)) if m else -1


def runs_of(pages):
    """Run id per page: a new run starts when the next page is not on the same or the next leaf."""
    out, run, last = [], 0, None
    for p in pages:
        n = leaf_number(p)
        if last is not None and not (n == last or n == last + 1):
            run += 1
        out.append(run)
        last = n
    return out


def label_lines(page):
    return [l for l in page.lines if l.kind[:1] == "L" and l.words]


def label_signs(line):
    return [g for w in line.words for g in glyphs(w)]


def switch_value(line, fn):
    vals = [r[1] for w in line.words for r in [fn(tuple(glyphs(w)))] if r]
    if not vals:
        return -1
    c = Counter(vals)
    if c[0] == c[1]:
        return vals[0]
    return c.most_common(1)[0][0]


def label_table(pages):
    """Per page: list of label dicts in written (file) order."""
    out = []
    for p in pages:
        labs = []
        for l in label_lines(p):
            s = label_signs(l)
            if not s:
                continue
            d = {"signs": s, "first": s[0], "last": s[-1], "length": len(s), "number": l.number}
            for name, fn in SWITCHES.items():
                d[name] = switch_value(l, fn)
            labs.append(d)
        if labs:
            out.append((p, labs))
    return out


def paragraph_units(page):
    """Paragraphs of one page: list of lists of P lines. Lines before the first marked start form one unit."""
    units, cur = [], []
    for l in page.lines:
        if l.kind[:1] != "P" or not l.words:
            continue
        if l.starts_paragraph and cur:
            units.append(cur)
            cur = []
        cur.append(l)
    if cur:
        units.append(cur)
    return units


# ---------------------------------------------------------------- sequences

class Seq:
    """One sequence to scan. kind 'cat' (ints, -1 = not applicable) or 'num' (floats).
    group: shuffle block per element (contiguous, non-decreasing). run: pairs only inside one run."""

    def __init__(self, name, values, kind, group, run):
        self.name = name
        self.kind = kind
        self.values = np.asarray(values, dtype=np.float64 if kind == "num" else np.int32)
        self.group = np.asarray(group, dtype=np.int64)
        self.run = np.asarray(run, dtype=np.int64)
        assert np.all(np.diff(self.group) >= 0)
        if kind == "num":
            v = self.values - self.values.mean()
            sd = v.std()
            self.values = v / sd if sd > 0 else v


def encode(cats):
    """Strings -> ints, keeping -1 for not applicable (None)."""
    index = {}
    out = []
    for c in cats:
        if c is None or c == -1:
            out.append(-1)
        else:
            out.append(index.setdefault(c, len(index)))
    return out


def label_seqs(table, version):
    """Seven label features. version 'page': pairs only inside a page. 'runs': pages joined in book order,
    pairs inside runs of neighbouring leaves (a held-back or missing leaf breaks the run)."""
    pages = [p for p, _ in table]
    page_run = runs_of(pages)
    group, run, rows = [], [], []
    for gi, ((p, labs), r) in enumerate(zip(table, page_run)):
        for d in labs:
            group.append(gi)
            run.append(gi if version == "page" else r)
            rows.append(d)
    seqs = [Seq("first sign", encode([d["first"] for d in rows]), "cat", group, run),
            Seq("last sign", encode([d["last"] for d in rows]), "cat", group, run),
            Seq("length", [d["length"] for d in rows], "num", group, run)]
    for name in SWITCH_NAMES:
        seqs.append(Seq(name, [d[name] for d in rows], "cat", group, run))
    return seqs


def text_seqs(pages, top_words=TOP_WORDS):
    """Running-text sequences for one section: lines per paragraph, words per line, and for each of the
    section's most frequent paragraph words whether a line holds it."""
    pages = [p for p in pages if any(l.kind[:1] == "P" and l.words for l in p.lines)]
    page_run = runs_of(pages)
    plines, pg, pr = [], [], []
    para, para_g, para_r = [], [], []
    for gi, (p, r) in enumerate(zip(pages, page_run)):
        for u in paragraph_units(p):
            para.append(len(u))
            para_g.append(gi)
            para_r.append(r)
            for l in u:
                plines.append(l)
                pg.append(gi)
                pr.append(r)
    freq = Counter(w for l in plines for w in l.words)
    top = [w for w, _ in freq.most_common(top_words)]
    seqs = [Seq("lines per paragraph", para, "num", para_g, para_r),
            Seq("words per line", [len(l.words) for l in plines], "num", pg, pr)]
    for k, w in enumerate(top, 1):
        seqs.append(Seq(f"top word {k} in line", [float(w in l.words) for l in plines], "num", pg, pr))
    counts = [len(paragraph_units(p)) for p in pages]
    seqs.append(Seq("paragraphs per page", counts, "num", [0] * len(pages), page_run))
    return seqs, top, [p.name for p in pages]


# ---------------------------------------------------------------- lag statistics

def pair_count(seq, lag):
    v, r = seq.values, seq.run
    if lag >= len(v):
        return 0
    m = r[:-lag] == r[lag:]
    if seq.kind == "cat":
        m = m & (v[:-lag] >= 0) & (v[lag:] >= 0)
    return int(m.sum())


def lag_stat_matrix(V, seq, lag):
    """V: (S, n) arrays of values (rows = shuffles). Returns (S,) statistic for one lag."""
    pos = seq.run[:-lag] == seq.run[lag:]
    a, b = V[:, :-lag][:, pos], V[:, lag:][:, pos]
    if seq.kind == "cat":
        ok = (a >= 0) & (b >= 0)
        n = ok.sum(axis=1)
        return np.where(n > 0, ((a == b) & ok).sum(axis=1) / np.maximum(n, 1), np.nan)
    return (a * b).mean(axis=1)


def perms(rng, group, S):
    keys = rng.random((S, len(group))) + group[None, :] * 2.0
    return np.argsort(keys, axis=1, kind="stable")


def gauss_tail(z):
    return 0.5 * math.erfc(z / math.sqrt(2.0))


def p_of(obs, null):
    """One-sided (more alike than chance). Empirical p; if no shuffle reached obs, a normal tail estimate
    from the shuffles (never larger than the empirical p). Fixed in the plan."""
    null = null[~np.isnan(null)]
    S = len(null)
    k = int((null >= obs - 1e-12).sum())
    p_emp = (k + 1) / (S + 1)
    mu, sd = float(null.mean()), float(null.std())
    z = (obs - mu) / sd if sd > 0 else 0.0
    p = p_emp if k > 0 else min(p_emp, gauss_tail(z))
    return p, p_emp, z, mu


def scan(seq, lags, S, rng, chunk=1000):
    """Lag scan of one sequence against within-group shuffles. Returns list of dict per lag tested."""
    usable = [L for L in lags if pair_count(seq, L) >= MIN_PAIRS]
    if not usable:
        return [], [L for L in lags]
    obs = {L: float(lag_stat_matrix(seq.values[None, :], seq, L)[0]) for L in usable}
    nulls = {L: [] for L in usable}
    done = 0
    while done < S:
        s = min(chunk, S - done)
        V = seq.values[perms(rng, seq.group, s)]
        for L in usable:
            nulls[L].append(lag_stat_matrix(V, seq, L))
        done += s
    out = []
    for L in usable:
        null = np.concatenate(nulls[L])
        p, p_emp, z, mu = p_of(obs[L], null)
        out.append({"lag": L, "pairs": pair_count(seq, L), "observed": round(obs[L], 5),
                    "shuffle_mean": round(mu, 5), "z": round(z, 3), "p": p, "p_empirical": p_emp})
    return out, [L for L in lags if L not in usable]


# ---------------------------------------------------------------- position match (test C)

def lev(a, b):
    prev = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        cur = [i]
        for j, y in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (x != y)))
        prev = cur
    return prev[-1]


def sim_matrices(la, lb):
    """Similarity matrices between two pages' labels: edit (1 - normalised edit distance), first, ending."""
    n, m = len(la), len(lb)
    E = np.zeros((n, m)); F = np.zeros((n, m)); N = np.zeros((n, m))
    for i, a in enumerate(la):
        for j, b in enumerate(lb):
            E[i, j] = 1 - lev(a, b) / max(len(a), len(b))
            F[i, j] = a[0] == b[0]
            N[i, j] = tuple(a[-2:]) == tuple(b[-2:])
    return {"edit": E, "first": F, "ending": N}


def alignments(n):
    """All 2n ways to lay one ring of n over another: n turns, both directions. Index 0 = as written."""
    base = np.arange(n)
    out = [(base + k) % n for k in range(n)]
    out += [(-base + k) % n for k in range(n)]
    return np.array(out)


def position_stats(mats, perm_a, perm_b, al):
    """For page pair matrix M (n x n), label order perm_a / perm_b (S x n): returns fixed (as written)
    and best-alignment mean similarity, each (S,)."""
    M = mats
    S, n = perm_a.shape
    # Mp[s, i, j] = M[perm_a[s,i], perm_b[s,j]]
    Mp = M[perm_a[:, :, None], perm_b[:, None, :]]
    idx = np.arange(n)
    scores = Mp[:, idx[None, :], al].mean(axis=2)    # (S, 2n)
    return scores[:, 0], scores.max(axis=1), scores


# ---------------------------------------------------------------- Holm

def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    m = len(ps)
    adj = [0.0] * m
    run = 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (m - rank) * ps[i]))
        adj[i] = run
    return adj


def zodiac_and_others():
    pages = load()
    by = {}
    for p in pages:
        by.setdefault(p.section, []).append(p)
    return pages, by


def save(name, obj):
    import json
    path = ROOT / "results" / name
    path.write_text(json.dumps(obj, indent=1, default=float), encoding="utf-8")
    return path


# ---------------------------------------------------------------- folding (amendment 1, before real results)

def fold_stat_matrix(V, seq, period):
    """Between-phase sum of squares: positions folded by `period`, phase counted from the start of each run
    (a run restarts the phase, since the number of missing lines at a break is unknown). V: (S, n)."""
    out = np.zeros(V.shape[0])
    for r in np.unique(seq.run):
        idx = np.nonzero(seq.run == r)[0]
        if len(idx) < 2 * period:
            continue
        X = V[:, idx]
        phase = np.arange(len(idx)) % period
        mu = X.mean(axis=1, keepdims=True)
        for ph in range(period):
            cols = phase == ph
            m = X[:, cols].mean(axis=1)
            out += cols.sum() * (m - mu[:, 0]) ** 2
    return out


def fold_usable(seq, period):
    return any((seq.run == r).sum() >= 2 * period for r in np.unique(seq.run))


def fold_scan(seq, periods, S, rng, chunk=1000):
    usable = [P for P in periods if fold_usable(seq, P)]
    obs = {P: float(fold_stat_matrix(seq.values[None, :], seq, P)[0]) for P in usable}
    nulls = {P: [] for P in usable}
    done = 0
    while done < S:
        s = min(chunk, S - done)
        V = seq.values[perms(rng, seq.group, s)]
        for P in usable:
            nulls[P].append(fold_stat_matrix(V, seq, P))
        done += s
    out = []
    for P in usable:
        p, p_emp, z, mu = p_of(obs[P], np.concatenate(nulls[P]))
        out.append({"lag": P, "observed": round(obs[P], 5), "shuffle_mean": round(mu, 5), "z": round(z, 3),
                    "p": p, "p_empirical": p_emp})
    return out, [P for P in periods if P not in usable]
