"""Shared parts for ALTLINES (does a bathing word come back every second line?). Choices: results/altlines_plan.json.
Open pages only (loader.load()). No word is given a meaning.
"""
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, load, glyphs, IT  # noqa: E402,F401
from pagetail_run import SWITCHES        # noqa: E402

SEED = 20261226
WORD = "qokedy"
SPLIT = json.loads((ROOT / "data/tie_split.json").read_text(encoding="utf-8"))


class Text:
    """Lines of running text with page, paragraph and place. words: list of word lists."""

    def __init__(self, words, page, para):
        self.words = [list(w) for w in words]
        self.page = np.asarray(page, dtype=np.int64)
        self.para = np.asarray(para, dtype=np.int64)
        n = len(self.words)
        self.pos = np.zeros(n, dtype=np.int64)       # 1-based line number inside paragraph
        self.plen = np.zeros(n, dtype=np.int64)
        self.pline = np.zeros(n, dtype=np.int64)     # 1-based line number inside page
        for i in range(n):
            self.pos[i] = 1 if i == 0 or self.para[i] != self.para[i - 1] else self.pos[i - 1] + 1
            self.pline[i] = 1 if i == 0 or self.page[i] != self.page[i - 1] else self.pline[i - 1] + 1
        for pid in np.unique(self.para):
            m = self.para == pid
            self.plen[m] = m.sum()
        self.nwords = np.array([len(w) for w in self.words], dtype=np.float64)
        self.nsigns = np.array([sum(len(glyphs(x)) for x in w) for w in self.words], dtype=np.float64)

    def __len__(self):
        return len(self.words)

    def place(self):
        """0 first line of paragraph, 1 last line, 2 other (a one-line paragraph counts as first)."""
        return np.where(self.pos == 1, 0, np.where(self.pos == self.plen, 1, 2))


def from_pages(pages):
    words, page, para = [], [], []
    pc = 0
    for gi, p in enumerate(pages):
        first = True
        for l in p.lines:
            if l.kind[:1] != "P" or not l.words:
                continue
            if l.starts_paragraph and not first:
                pc += 1
            first = False
            words.append(l.words)
            page.append(gi)
            para.append(pc)
        pc += 1
    return Text(words, page, para)


def pages_of(section=None, half="explore", path=None, lang=None, hand=None, not_section=None):
    pages = load() if path is None else load(path)
    leaves = set(SPLIT[half]) if half in ("explore", "check") else None
    out = []
    for p in pages:
        if leaves is not None and p.leaf not in leaves:
            continue
        if section is not None and p.section not in (section if isinstance(section, (list, tuple)) else [section]):
            continue
        if not_section is not None and p.section in not_section:
            continue
        if lang is not None and p.language != lang:
            continue
        if hand is not None and p.hand != hand:
            continue
        if any(l.kind[:1] == "P" and l.words for l in p.lines):
            out.append(p)
    return out


# ------------------------------------------------------------------ features

def present(t, w, where="any"):
    out = []
    for ws in t.words:
        if where == "any":
            out.append(float(w in ws))
        elif where == "first":
            out.append(float(bool(ws) and ws[0] == w))
        elif where == "last":
            out.append(float(bool(ws) and ws[-1] == w))
        elif where == "interior":
            out.append(float(w in ws[1:-1]))
    return np.array(out)


def share(t, pred):
    return np.array([sum(pred(w) for w in ws) / len(ws) if ws else np.nan for ws in t.words])


def switch_share(t, fn):
    out = []
    for ws in t.words:
        vals = [r[1] for w in ws for r in [fn(tuple(glyphs(w)))] if r]
        out.append(sum(vals) / len(vals) if vals else np.nan)
    return np.array(out)


CLASSES = {"starts qo-": lambda w: w.startswith("qo"), "ends -dy": lambda w: w.endswith("dy"),
           "ends -ain or -aiin": lambda w: w.endswith("ain") or w.endswith("aiin"),
           "ends -ol": lambda w: w.endswith("ol"), "ends -ar": lambda w: w.endswith("ar")}


def top_words(t, n):
    return [w for w, _ in Counter(w for ws in t.words for w in ws).most_common(n)]


# ------------------------------------------------------------------ statistics

def standardise(x):
    x = np.asarray(x, dtype=np.float64)
    m, s = np.nanmean(x), np.nanstd(x)
    return (x - m) / s if s > 0 else x - m


def pair_index(t, k, scope="para"):
    a = np.arange(len(t) - k)
    b = a + k
    key = t.para if scope == "para" else t.page
    keep = key[a] == key[b]
    return a[keep], b[keep]


def M(V, ab):
    a, b = ab
    if len(a) == 0:
        return np.full(V.shape[0], np.nan)
    return np.nanmean(V[:, a] * V[:, b], axis=1)


def oddeven(V, num):
    ev, od = (num % 2 == 0), (num % 2 == 1)
    return np.nanmean(V[:, ev], axis=1) - np.nanmean(V[:, od], axis=1)


def perms(rng, strata, S):
    strata = np.asarray(strata)
    _, sid = np.unique(strata, return_inverse=True)
    keys = rng.random((S, len(sid))) + sid[None, :] * 2.0
    order = np.argsort(keys, axis=1, kind="stable")      # sorted by stratum, random inside
    pos_sorted = np.argsort(sid, kind="stable")          # where each stratum's slots are
    P = np.empty_like(order)
    P[:, pos_sorted] = order                             # slot j (in sorted order) gets a random member of its stratum
    return P


def gauss_tail(z):
    return 0.5 * math.erfc(z / math.sqrt(2.0))


def p_of(obs, null, two_sided=False):
    null = null[~np.isnan(null)]
    S = len(null)
    mu, sd = float(null.mean()), float(null.std())
    z = (obs - mu) / sd if sd > 0 else 0.0
    if two_sided:
        k = int((np.abs(null - mu) >= abs(obs - mu) - 1e-12).sum())
        p_emp = (k + 1) / (S + 1)
        p = p_emp if k > 0 else min(p_emp, 2 * gauss_tail(abs(z)))
    else:
        k = int((null >= obs - 1e-12).sum())
        p_emp = (k + 1) / (S + 1)
        p = p_emp if k > 0 else min(p_emp, gauss_tail(z))
    return {"observed": round(float(obs), 5), "shuffle_mean": round(mu, 5), "z": round(z, 3), "p": p,
            "p_empirical": p_emp}


def run_stats(x, stats, strata, S, rng, chunk=1000, two_sided=()):
    """x: (n,) values; stats: {name: fn(V)->(S,)}; strata: shuffle blocks. Returns {name: result dict}."""
    x = standardise(x)
    obs = {k: float(f(x[None, :])[0]) for k, f in stats.items()}
    nulls = {k: [] for k in stats}
    done = 0
    while done < S:
        s = min(chunk, S - done)
        V = x[perms(rng, strata, s)]
        for k, f in stats.items():
            nulls[k].append(f(V))
        done += s
    return {k: p_of(obs[k], np.concatenate(nulls[k]), k in two_sided) for k in stats}


def lag_stats(t, ks=(1, 2, 3), contrast=True, scope="para"):
    st = {f"M{k}": (lambda V, ab=pair_index(t, k, scope): M(V, ab)) for k in ks}
    if contrast:
        a1, a2, a3 = (pair_index(t, k, scope) for k in (1, 2, 3))
        st["C"] = lambda V: M(V, a2) - (M(V, a1) + M(V, a3)) / 2
    return st


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    m, run, adj = len(ps), 0.0, [0.0] * len(ps)
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (m - rank) * ps[i]))
        adj[i] = run
    return adj


def save(name, obj):
    path = ROOT / "results" / name
    path.write_text(json.dumps(obj, indent=1, default=float), encoding="utf-8")
    return path


def bands_of(nwords, cuts):
    return np.digitize(nwords, cuts)


def explore_cuts():
    t = from_pages(pages_of("balneological", "explore"))
    return [float(c) for c in np.quantile(t.nwords, [1 / 3, 2 / 3])]


# ------------------------------------------------------------------ outside texts

def clean(s):
    return re.sub(r"[^\w]+", " ", s.lower()).split()


def blocks_text(lines, per_page=29, para_breaks=None):
    """Lines (word lists) -> Text with pages of per_page lines; paragraph breaks at given line indexes, else page."""
    page = [i // per_page for i in range(len(lines))]
    para, pc = [], 0
    for i in range(len(lines)):
        if i > 0 and (page[i] != page[i - 1] or (para_breaks and i in para_breaks)):
            pc += 1
        para.append(pc)
    return Text(lines, page, para)


def pour(words, layout_t, min_lines=576):
    """Pour a word list into the layout of a Text (words per line, pages, paragraphs), repeated as needed."""
    lines, page, para, i = [], [], [], 0
    rep = 0
    while len(lines) < min_lines:
        for j, ws in enumerate(layout_t.words):
            n = len(ws)
            lines.append(words[i:i + n])
            i += n
            page.append(int(layout_t.page[j]) + rep * 1000)
            para.append(int(layout_t.para[j]) + rep * 100000)
        rep += 1
    return Text(lines, page, para)
