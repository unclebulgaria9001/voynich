"""FAVOURITES: do Voynich pages lean on their own few favourite words harder than made or known texts?
FIRST ("explore") HALF ONLY. Every choice is fixed in results/favourites_plan.json, written before any result.

    python -I src/favourites_run.py book B        # the book, Currier B, all nulls at full size
    python -I src/favourites_run.py book A
    python -I src/favourites_run.py plant         # planted favourites and planted copying, on shuffled Currier B text
    python -I src/favourites_run.py makers        # make text-maker v2 and v5 texts (3 seeds), saved for 'compare'
    python -I src/favourites_run.py compare <group> <B|A>   # groups: prose verse list herbal recipes timm makers ciphers
    python -I src/favourites_run.py summary       # Holm correction and the tables

Only numbers_run.load_half("explore") is used, which calls loader.load() (held-back leaves left out). The second half
is never touched. Nothing is decoded and no word is given a meaning.
"""
import json
import math
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import controls as c
import numbers_run as nr
from loader import ROOT, glyphs

RESULTS = ROOT / "results"
PLAN = json.loads((RESULTS / "favourites_plan.json").read_text(encoding="utf-8"))
SEEDS = PLAN["seeds"]
MAKERS_FILE = RESULTS / "favourites_maker_texts_B_explore.json"
CONC = ["C1_top1", "C2_top3", "C3_top5", "C4_simpson", "C5_fam_top1", "C6_fam_top3", "C7_fam_top5"]
PAIRS = ["next_page", "other_side_of_leaf", "same_sheet", "same_hand", "same_section", "random"]
MIN_SECTION_PAGES = 4


# ---------------------------------------------------------------- texts

def book_pages(language):
    """The first half's pages of one Currier language with their paragraph lines and labels."""
    sheet = {}
    for row in (ROOT / "data/structure/bifolios.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        f = row.split("\t")
        sheet[f[0]] = f[2]
    out = []
    for p in nr.load_half("explore"):
        if p.language != language:
            continue
        lines = [l for l in p.lines if l.kind[:1] == "P" and l.words]
        if not lines:
            continue
        out.append({"name": p.name, "leaf": p.leaf, "sheet": sheet.get(p.leaf, p.leaf), "hand": p.hand,
                    "section": p.section, "lines": [list(l.words) for l in lines],
                    "par_first": [bool(l.starts_paragraph) for l in lines]})
    return out


def section_groups(meta):
    n = Counter(m["section"] for m in meta)
    return [m["section"] if n[m["section"]] >= MIN_SECTION_PAGES else "other" for m in meta]


def inherit(text_pages, meta):
    """Give poured pages the labels of the book pages whose shape they took."""
    out = []
    for words, m in zip(text_pages, meta):
        d = dict(m)
        d["lines"] = words
        d["par_first"] = m["par_first"][:len(words)]
        out.append(d)
    return out


class Text:
    """Pages encoded as arrays. signs: function word -> sequence of signs (for one-sign-apart families)."""

    def __init__(self, pages, signs):
        self.pages = pages
        self.P = len(pages)
        words = [w for p in pages for l in p["lines"] for w in l]
        freq = Counter(words)
        order = sorted(freq, key=lambda w: (-freq[w], w))
        self.vocab = {w: i for i, w in enumerate(order)}
        self.words = order
        self.V = len(order)
        tok, pg, line, pos, first, last, parf, ppos = [], [], [], [], [], [], [], []
        li = 0
        for pi, p in enumerate(pages):
            k = 0
            for l, pf in zip(p["lines"], p["par_first"] + [False] * (len(p["lines"]) - len(p["par_first"]))):
                for j, w in enumerate(l):
                    tok.append(self.vocab[w]); pg.append(pi); line.append(li); pos.append(j)
                    first.append(j == 0); last.append(j == len(l) - 1); parf.append(pf); ppos.append(k)
                    k += 1
                li += 1
        self.tok = np.array(tok, dtype=np.int64)
        self.pg = np.array(pg, dtype=np.int64)
        self.line = np.array(line, dtype=np.int64)
        self.first = np.array(first); self.last = np.array(last); self.parf = np.array(parf)
        self.ppos = np.array(ppos, dtype=np.int64)
        self.N = len(tok)
        self.n = np.bincount(self.pg, minlength=self.P).astype(float)
        self.adj = (self.line[1:] == self.line[:-1])
        self.adj_pairs = np.bincount(self.pg[1:][self.adj], minlength=self.P).astype(float)
        self.groups = section_groups(pages)
        self.group_idx = {g: np.where(np.array(self.groups)[self.pg] == g)[0] for g in sorted(set(self.groups))}
        self.tiebreak = 0.5 * (1 - np.arange(self.V) / self.V)          # higher for words more common in the text
        self._families(signs)
        self._section_share()

    def _families(self, signs):
        seqs = [tuple(signs(w)) for w in self.words]
        dele = defaultdict(list)
        for i, s in enumerate(seqs):
            for k in range(len(s)):
                dele[(k, s[:k] + s[k + 1:])].append(i)
        whole = {}
        for (k, key), ids in dele.items():
            whole.setdefault(key, []).extend(ids)
        nb = defaultdict(set)
        for (k, key), ids in dele.items():           # one sign changed (same place dropped gives the same key)
            if len(ids) > 1:
                for a in ids:
                    for b in ids:
                        if a != b:
                            nb[a].add(b)
        index = {s: i for i, s in enumerate(seqs)}
        for key, ids in whole.items():                # one sign added or dropped
            j = index.get(key)
            if j is not None:
                for a in set(ids):
                    if a != j:
                        nb[a].add(j); nb[j].add(a)
        self.nb = nb
        heads = [not any(b < i for b in nb[i]) for i in range(self.V)]      # id order = frequency order
        fam = np.arange(self.V)
        for i in range(self.V):
            if not heads[i]:
                hs = [b for b in nb[i] if heads[b] and b < i]
                if hs:
                    fam[i] = min(hs)
        _, self.fam = np.unique(fam, return_inverse=True)
        self.F = int(self.fam.max()) + 1
        codes = [a * self.V + b for a in nb for b in nb[a]]
        self.near_codes = np.array(sorted(codes), dtype=np.int64)

    def _section_share(self):
        gi = np.array([sorted(set(self.groups)).index(g) for g in self.groups])
        G = gi.max() + 1
        tot = np.zeros((G, self.V))
        np.add.at(tot, (gi[self.pg], self.tok), 1)
        share = tot / tot.sum(1, keepdims=True)
        self.expect = self.n[:, None] * share[gi]                       # P x V, fixed under every null here

    def counts(self, tok, fam=False):
        if fam:
            tok = self.fam[tok]
            width = self.F
        else:
            width = self.V
        return np.bincount(self.pg * width + tok, minlength=self.P * width).reshape(self.P, width)


# ---------------------------------------------------------------- measures

def top_shares(M, n):
    k = min(5, M.shape[1])
    top = -np.sort(-np.partition(M, M.shape[1] - k, axis=1)[:, -k:], axis=1)
    cs = np.cumsum(top, axis=1)
    return cs[:, 0] / n, cs[:, min(2, k - 1)] / n, cs[:, k - 1] / n


def simpson(M, n):
    return (M * (M - 1)).sum(1) / np.maximum(n * (n - 1), 1)


def conc_pages(t, M, Mf):
    """Per-page C1..C7, shape 7 x P."""
    a = top_shares(M, t.n)
    b = top_shares(Mf, t.n)
    return np.vstack([a[0], a[1], a[2], simpson(M, t.n), b[0], b[1], b[2]])


def pool(t, vals, pages):
    """Aggregate per-page measures over a set of pages: mean for C1-3, C5-7; pair-weighted for C4."""
    out = vals[..., pages].mean(-1)
    w = t.adj_pairs[pages]
    out[..., 3] = (vals[..., 3, :][..., pages] * w).sum(-1) / w.sum()
    return out


def topk_ids(t, M, own=False):
    score = (M - t.expect if own else M.astype(float)) + t.tiebreak[None, :] * (1e-3 if own else 1)
    return np.argpartition(-score, 4, axis=1)[:, :5]


def pair_lists(t):
    pages = t.pages
    P = t.P
    out = {k: [] for k in PAIRS}
    for i in range(P):
        for j in range(i + 1, P):
            a, b = pages[i], pages[j]
            out["random"].append((i, j))
            if a["leaf"] == b["leaf"]:
                out["other_side_of_leaf"].append((i, j))
            elif a["sheet"] == b["sheet"]:
                out["same_sheet"].append((i, j))
            if a["hand"] and a["hand"] == b["hand"]:
                out["same_hand"].append((i, j))
            if a["section"] == b["section"]:
                out["same_section"].append((i, j))
        if i + 1 < P and pages[i + 1]["leaf"] != pages[i]["leaf"]:
            out["next_page"].append((i, i + 1))
    return {k: (np.array([p[0] for p in v], dtype=np.int64), np.array([p[1] for p in v], dtype=np.int64))
            for k, v in out.items() if v}


def overlaps(K, pairs):
    return {k: float((K[a][:, :, None] == K[b][:, None, :]).sum((1, 2)).mean()) for k, (a, b) in pairs.items()}


def order_measures(t, tok, fav):
    """Measures that depend on word order inside a page. tok: tokens placed on the fixed positions."""
    out = {}
    rep = (tok[1:] == tok[:-1]) & t.adj
    out["B1_repeat_prev"] = rep.sum() / t.adj.sum()
    out["_B1_page"] = np.bincount(t.pg[1:][rep], minlength=t.P).astype(float)
    r3 = np.zeros(t.N, bool)
    r10 = np.zeros(t.N, bool)
    n3 = np.zeros(t.N, bool)
    for d in range(1, 11):
        same_page = t.pg[d:] == t.pg[:-d]
        hit = (tok[d:] == tok[:-d]) & same_page
        r10[d:] |= hit
        if d <= 3:
            r3[d:] |= hit
            code = tok[:-d] * t.V + tok[d:]
            near = np.isin(code, t.near_codes) & same_page
            n3[d:] |= near
    out["B2_within3"] = r3.mean()
    out["B3_within10"] = r10.mean()
    order = np.lexsort((t.ppos, tok, t.pg))
    sp, st, spos = t.pg[order], tok[order], t.ppos[order]
    same = (sp[1:] == sp[:-1]) & (st[1:] == st[:-1])
    gaps = (spos[1:] - spos[:-1])[same]
    out["B4_mean_log_gap"] = float(np.log(gaps).mean()) if len(gaps) else float("nan")
    out["_gap_le3"] = float((gaps <= 3).mean()) if len(gaps) else float("nan")
    out["_gap_le10"] = float((gaps <= 10).mean()) if len(gaps) else float("nan")
    code = tok[:-1] * t.V + tok[1:]
    out["F2_near_adjacent"] = (np.isin(code, t.near_codes) & t.adj).sum() / t.adj.sum()
    out["F3_near_within3"] = n3.mean()
    f = fav[t.pg, tok]
    nf = f.sum()
    out["P2_line_first"] = (f & t.first).sum() / nf
    out["P3_line_last"] = (f & t.last).sum() / nf
    out["P4_par_first_line"] = (f & t.parf).sum() / nf
    _, cl = np.unique(t.line[f] * t.V + tok[f], return_counts=True)
    _, cp = np.unique(t.pg[f] * t.V + tok[f], return_counts=True)
    out["P1_same_line"] = (cl * (cl - 1)).sum() / max((cp * (cp - 1)).sum(), 1)
    return out


def page_stats(t, tok, need_k=True):
    """Fast sparse version: per-page C1..C7 (7 x P), top-5 ids (P x 5) and own top-5 ids (P x 5)."""
    out = np.zeros((7, t.P))
    for fam, base in ((False, 0), (True, 4)):
        w_all = t.fam[tok] if fam else tok
        width = t.F if fam else t.V
        u, cnt = np.unique(t.pg * width + w_all, return_counts=True)
        p = u // width
        order = np.lexsort((-cnt, p))
        ps, cs = p[order], cnt[order]
        start = np.searchsorted(ps, np.arange(t.P))
        rank = np.arange(len(ps)) - start[ps]
        for j, k in enumerate((1, 3, 5)):
            keep = rank < k
            out[base + j] = np.bincount(ps[keep], cs[keep], minlength=t.P) / t.n
        if not fam:
            out[3] = np.bincount(p, cnt * (cnt - 1.0), minlength=t.P) / np.maximum(t.n * (t.n - 1), 1)
            if need_k:
                w = u % width
                ks = []
                for score in (cnt + t.tiebreak[w], cnt - t.expect[p, w] + 1e-3 * t.tiebreak[w]):
                    o = np.lexsort((-score, p))
                    po, wo = p[o], w[o]
                    r = np.arange(len(po)) - np.searchsorted(po, np.arange(t.P))[po]
                    ks.append(wo[r < 5].reshape(t.P, 5))
    return (out, ks[0], ks[1]) if need_k else (out, None, None)


def favourites_mask(t, M):
    K = topk_ids(t, M)
    fav = np.zeros((t.P, t.V), bool)
    fav[np.arange(t.P)[:, None], K] = True
    return fav


# ---------------------------------------------------------------- nulls

def deal(t, rng):
    tok = t.tok.copy()
    for idx in t.group_idx.values():
        tok[idx] = rng.permutation(t.tok[idx])
    return tok


def within_page(t, rng):
    return t.tok[np.lexsort((rng.random(t.N), t.pg))]


def swap_chain(t, draws, seed, thin=2, burn=5):
    """Null 2: yield count matrices; each word keeps its page set, each page keeps its size."""
    rng = np.random.default_rng(seed)
    cnt = [Counter() for _ in range(t.P)]
    tp = t.pg.tolist()
    tw = t.tok.tolist()
    for p, w in zip(tp, tw):
        cnt[p][w] += 1
    N = t.N
    # Swaps stay inside one section group, as null 1 does (added after the planted test: swapping across sections
    # moved copies of section-common words into other sections and made null 2 too low on shuffled text).
    members = np.concatenate([idx for idx in t.group_idx.values()])
    gstart = np.zeros(N, dtype=np.int64)
    gsize = np.zeros(N, dtype=np.int64)
    k = 0
    for idx in t.group_idx.values():
        gstart[idx] = k
        gsize[idx] = len(idx)
        k += len(idx)
    for d in range(draws):
        steps = N * (burn if d == 0 else thin)
        ii = rng.integers(0, N, size=steps)
        jj = members[gstart[ii] + (rng.random(steps) * gsize[ii]).astype(np.int64)]
        for i, j in zip(ii.tolist(), jj.tolist()):
            p1, p2 = tp[i], tp[j]
            if p1 == p2:
                continue
            w1, w2 = tw[i], tw[j]
            if w1 == w2:
                continue
            c1, c2 = cnt[p1], cnt[p2]
            if c1[w1] >= 2 and c2[w2] >= 2 and c2.get(w1, 0) >= 1 and c1.get(w2, 0) >= 1:
                tw[i], tw[j] = w2, w1
                c1[w1] -= 1; c1[w2] += 1; c2[w2] -= 1; c2[w1] += 1
        yield np.array(tw, dtype=np.int64)


# ---------------------------------------------------------------- statistics

def pval(obs, null, side):
    null = np.asarray(null, dtype=float)
    null = null[~np.isnan(null)]
    D = len(null)
    up = ((null >= obs - 1e-12).sum() + 1) / (D + 1)
    lo = ((null <= obs + 1e-12).sum() + 1) / (D + 1)
    if side == "upper":
        return float(up)
    if side == "lower":
        return float(lo)
    return float(min(1.0, 2 * min(up, lo)))


def stat(obs, null, side="upper"):
    null = np.asarray(null, dtype=float)
    mu, sd = float(np.nanmean(null)), float(np.nanstd(null))
    return {"observed": float(obs), "null mean": mu, "null sd": sd, "z": (float(obs) - mu) / sd if sd > 0 else None,
            "ratio": float(obs) / mu if mu else None, "p": pval(obs, null, side), "draws": int(len(null)),
            "side": side}


def spread(x):
    x = np.asarray(x, dtype=float)
    x = x[~np.isnan(x)]
    return {"p10": float(np.percentile(x, 10)), "median": float(np.median(x)), "p90": float(np.percentile(x, 90)),
            "mean": float(x.mean()), "pages": int(len(x))}


# ---------------------------------------------------------------- one full analysis

def analyse(t, n1, n2, nsh, seed_shift=0, sections=False, overlaps_on=True):
    t0 = time.time()
    rng1 = np.random.default_rng(SEEDS["null1"] + seed_shift)
    rngs = np.random.default_rng(SEEDS["shuffle"] + seed_shift)
    M = t.counts(t.tok)
    Mf = t.counts(t.tok, fam=True)
    obs_pages = conc_pages(t, M, Mf)
    allp = np.arange(t.P)
    pairs = pair_lists(t) if overlaps_on else {}
    K = topk_ids(t, M)
    Ko = topk_ids(t, M, own=True)
    obs_ov = overlaps(K, pairs)
    obs_ovo = overlaps(Ko, pairs)
    fav = favourites_mask(t, M)
    obs_ord = order_measures(t, t.tok, fav)
    # null 1
    n1_pages = np.zeros((n1, 7, t.P), dtype=np.float32)
    n1_b1 = np.zeros((n1, t.P), dtype=np.float32)
    n1_ov = {k: np.zeros(n1) for k in pairs}
    n1_ovo = {k: np.zeros(n1) for k in pairs}
    for d in range(n1):
        tok = deal(t, rng1)
        n1_pages[d], Kd, Kod = page_stats(t, tok, need_k=bool(pairs))
        rep = (tok[1:] == tok[:-1]) & t.adj
        n1_b1[d] = np.bincount(t.pg[1:][rep], minlength=t.P)
        if pairs:
            for k, v in overlaps(Kd, pairs).items():
                n1_ov[k][d] = v
            for k, v in overlaps(Kod, pairs).items():
                n1_ovo[k][d] = v
    t1 = time.time()
    # null 2
    n2_pages = np.zeros((n2, 7, t.P), dtype=np.float32)
    for d, tok in enumerate(swap_chain(t, n2, SEEDS["null2"] + seed_shift)):
        n2_pages[d] = page_stats(t, tok, need_k=False)[0]
    t2 = time.time()
    # within-page shuffle
    sh = defaultdict(list)
    sh_b1 = np.zeros((nsh, t.P))
    for d in range(nsh):
        o = order_measures(t, within_page(t, rngs), fav)
        for k, v in o.items():
            if k == "_B1_page":
                sh_b1[d] = v
            else:
                sh[k].append(v)
    t3 = time.time()

    res = {"pages": t.P, "words": t.N, "distinct words": t.V, "families": t.F,
           "seconds": {"null1": round(t1 - t0), "null2": round(t2 - t1), "shuffle": round(t3 - t2)}}
    obs_all = pool(t, obs_pages, allp)
    n1_all = pool(t, n1_pages, allp)
    n2_all = pool(t, n2_pages, allp)
    res["concentration"] = {name: {"null1": stat(obs_all[i], n1_all[:, i]), "null2": stat(obs_all[i], n2_all[:, i])}
                            for i, name in enumerate(CONC)}
    b1_obs = obs_ord["B1_repeat_prev"]
    n1_b1_all = n1_b1.sum(1) / t.adj.sum()
    res["B1_vs_null1"] = stat(b1_obs, n1_b1_all)
    sides = {"B4_mean_log_gap": "two", "P3_line_last": "two"}
    res["order"] = {k: stat(obs_ord[k], sh[k], sides.get(k, "upper")) for k in sh if not k.startswith("_")}
    res["order_extra"] = {k: {"observed": obs_ord[k], "shuffle mean": float(np.nanmean(sh[k]))}
                          for k in ("_gap_le3", "_gap_le10")}
    if pairs:
        res["overlap_top5"] = {k: {**stat(obs_ov[k], n1_ov[k], "two"), "pairs": int(len(pairs[k][0]))} for k in pairs}
        res["overlap_own_top5"] = {k: {**stat(obs_ovo[k], n1_ovo[k], "two"), "pairs": int(len(pairs[k][0]))}
                                   for k in pairs}
    # per-page spreads (excess over each page's own null-1 mean)
    n1_mean_pages = n1_pages.mean(0)
    res["page_spread"] = {
        "C1_top1": spread(obs_pages[0]), "C3_top5": spread(obs_pages[2]), "C4_simpson": spread(obs_pages[3]),
        "C1_excess_over_null1": spread(obs_pages[0] - n1_mean_pages[0]),
        "C3_excess_over_null1": spread(obs_pages[2] - n1_mean_pages[2]),
        "C4_ratio_to_null1": spread(obs_pages[3] / np.maximum(n1_mean_pages[3], 1e-9)),
        "C7_fam_excess_over_null1": spread(obs_pages[6] - n1_mean_pages[6]),
        "B1_page_rate": spread(obs_ord["_B1_page"] / np.maximum(t.adj_pairs, 1)),
    }
    # family against exact: how much of the top family is one spelling
    shares = []
    for p in range(t.P):
        f = int(np.argmax(Mf[p]))
        members = np.where(t.fam == f)[0]
        tot = M[p, members].sum()
        if tot >= 3:
            shares.append(M[p, members].max() / tot)
    res["F_descr_member_share"] = spread(shares)
    if sections:
        sec = {}
        for g, idx in t.group_idx.items():
            pages = np.unique(t.pg[idx])
            if g == "other" or len(pages) < MIN_SECTION_PAGES:
                continue
            o = pool(t, obs_pages, pages)
            a1 = pool(t, n1_pages, pages)
            a2 = pool(t, n2_pages, pages)
            adjs = t.adj_pairs[pages].sum()
            sec[g] = {"pages": int(len(pages)), "words": int(len(idx))}
            for i, name in [(0, "C1_top1"), (2, "C3_top5"), (3, "C4_simpson")]:
                sec[g][name] = {"null1": stat(o[i], a1[:, i]), "null2": stat(o[i], a2[:, i])}
            sec[g]["B1_vs_shuffle"] = stat(obs_ord["_B1_page"][pages].sum() / adjs, sh_b1[:, pages].sum(1) / adjs)
        res["sections"] = sec
    return res


# ---------------------------------------------------------------- comparison texts

def culpeper_entries():
    from recipes_make import clean
    lines = (ROOT / "data/lists_raw/pg49513.txt").read_text(encoding="utf-8-sig").splitlines()
    start = next(i for i, l in enumerate(lines) if l.strip() == "AMARA DULCIS.")
    end = next(i for i, l in enumerate(lines) if l.startswith("DIRECTIONS FOR MAKING SYRUPS"))
    head = re.compile(r"^ {4}[A-Z][A-Z'’ ,.\-()&]+\.?\s*$")
    entries, cur = [], []
    for l in lines[start:end]:
        if head.match(l):
            if cur:
                entries.append(cur)
            cur = []
            continue
        cur.extend(w for w in clean(l.replace("’", " ").replace("'", " ")) if w.isascii())
    if cur:
        entries.append(cur)
    return entries


def one_entry_per_page(entries, shape, start):
    pages, k = [], start
    for page_shape in shape:
        size = sum(page_shape)
        while k < len(entries) and len(entries[k]) < size:
            k += 1
        if k >= len(entries):
            break
        pages.append(c.pour(entries[k][:size], [page_shape])[0])
        k += 1
    return pages, k


def compare_texts(group, language, meta):
    shape = [[len(l) for l in m["lines"]] for m in meta]
    size = sum(map(sum, shape))
    out = []

    def stretches(words, name, kind, signs=list, n=2):
        for s in range(n):
            w = words[s * size:(s + 1) * size]
            if len(w) < size:
                break
            out.append((f"{name}.stretch{s + 1}", kind, c.pour(w, shape), signs))

    if group == "prose":
        for b in ["latin_1484_travel", "italian_1350s_chronicle", "german_1464_building", "hebrew_1204_philosophy"]:
            stretches(nr.read(b), b, "prose")
    elif group == "verse":
        stretches(nr.read("finnish_1849_verse"), "finnish_1849_verse", "verse")
    elif group == "list":
        stretches(nr.read("latin_1753_catalogue"), "latin_1753_catalogue", "list (plant catalogue)")
    elif group == "herbal":
        e = culpeper_entries()
        stretches([w for x in e for w in x], "culpeper_herbal_running", "herbal, run on")
        k = 0
        for s in range(2):
            pages, k = one_entry_per_page(e, shape, k)
            if len(pages) == len(shape):
                out.append((f"culpeper_herbal_one_plant_per_page.stretch{s + 1}", "herbal, one plant a page", pages,
                            list))
    elif group == "recipes":
        from recipes_make import entries
        words = [w for r in entries("recipes_1390") for l in r for w in l]
        stretches(words, "recipes_1390", "recipes, run on")
    elif group == "timm":
        stretches(nr.sample_words(), "timm_schinner_sample", "copy-and-change sample", glyphs)
    elif group == "ciphers":
        for name in ["latin_1484_travel.homophonic.1", "latin_1484_travel.verbose.1"]:
            w = (ROOT / "data/controls" / f"{name}.txt").read_text(encoding="utf-8").split()
            stretches(w, name, "cipher of Latin (several spellings a word)", list, n=1)
    elif group == "makers":
        if language != "B":
            return out
        saved = json.loads(MAKERS_FILE.read_text(encoding="utf-8"))
        for name, text in saved.items():
            if c.shape_of(text) != shape:
                text = c.pour([w for p in text for l in p for w in l], shape)
            out.append((name, "text maker", text, glyphs))
    else:
        raise ValueError(group)
    return out


def run_makers():
    import line5_run as l5
    saved = {}
    for variant in ("v2", "v5_full"):
        for s, text in l5.make_texts(variant, [0, 1, 2]):
            saved[f"maker_{variant}.seed{s}"] = [[[w if isinstance(w, str) else "".join(w) for w in l]
                                                 for l in p] for p in text]
            print(variant, s, sum(len(l) for p in text for l in p), "words", flush=True)
    MAKERS_FILE.write_text(json.dumps(saved) + "\n", encoding="utf-8", newline="\n")


# ---------------------------------------------------------------- plant

def run_plant():
    meta = book_pages("B")
    t0 = Text(meta, glyphs)
    rng = np.random.default_rng(SEEDS["plant"])
    base = deal(t0, rng)
    words = t0.words
    groups = np.array(t0.groups)

    def as_pages(tok):
        out, k = [], 0
        for m in meta:
            lines = []
            for l in m["lines"]:
                lines.append([words[x] for x in tok[k:k + len(l)]])
                k += len(l)
            out.append(lines)
        return inherit(out, meta)

    sec_words = {}
    for g, idx in t0.group_idx.items():
        cnt = Counter(base[idx].tolist())
        sec_words[g] = np.array([w for w, n in cnt.items() if n >= 2])
    results = []
    settings = [("favourites", k, s) for k in (1, 3, 5) for s in (0, 0.01, 0.02, 0.05, 0.10)]
    settings += [("copy_nearby", 0, s) for s in (0.02, 0.05, 0.10)]
    for kind, k, s in settings:
        tok = base.copy()
        if kind == "favourites" and s > 0:
            for p in range(t0.P):
                idx = np.where(t0.pg == p)[0]
                pool_w = sec_words[groups[p]]
                fav = rng.choice(pool_w, size=k, replace=False)
                hit = idx[rng.random(len(idx)) < s]
                tok[hit] = rng.choice(fav, size=len(hit))
        elif kind == "copy_nearby":
            for i in range(t0.N):
                if rng.random() < s:
                    back = int(rng.integers(1, 4))
                    if t0.ppos[i] >= back:
                        tok[i] = tok[i - back]
        t = Text(as_pages(tok), glyphs)
        r = analyse(t, 1000, 100, 200, seed_shift=1, overlaps_on=False)
        row = {"kind": kind, "k": k, "s": s,
               **{f"{n} null1 z": r["concentration"][n]["null1"]["z"] for n in ("C1_top1", "C3_top5", "C4_simpson")},
               **{f"{n} null1 p": r["concentration"][n]["null1"]["p"] for n in ("C1_top1", "C3_top5", "C4_simpson")},
               "C3_top5 null2 z": r["concentration"]["C3_top5"]["null2"]["z"],
               "C7_fam_top5 null1 z": r["concentration"]["C7_fam_top5"]["null1"]["z"],
               "B1 vs null1 ratio": r["B1_vs_null1"]["ratio"], "B1 vs null1 p": r["B1_vs_null1"]["p"],
               "B1 vs shuffle ratio": r["order"]["B1_repeat_prev"]["ratio"],
               "B1 vs shuffle p": r["order"]["B1_repeat_prev"]["p"],
               "B2 vs shuffle z": r["order"]["B2_within3"]["z"], "B4 vs shuffle z": r["order"]["B4_mean_log_gap"]["z"]}
        results.append(row)
        print(json.dumps({k2: (round(v, 3) if isinstance(v, float) else v) for k2, v in row.items()}), flush=True)
    out = {"half": "explore (first) only, Currier B, base = one section deal (seed 777)",
           "draws": "null1 1000, null2 100, shuffle 200", "rows": results}
    (RESULTS / "favourites_plant_explore.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8",
                                                           newline="\n")


# ---------------------------------------------------------------- summary

def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    adj = [0.0] * len(ps)
    run = 0.0
    m = len(ps)
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (m - rank) * ps[i]))
        adj[i] = run
    return adj


def book_tests(book):
    tests = []
    for lang in ("B", "A"):
        r = book[lang]
        for n in CONC:
            for nu in ("null1", "null2"):
                tests.append((f"{lang} {n} vs {nu}", r["concentration"][n][nu]))
        for n in ("B1_repeat_prev", "B2_within3", "B3_within10", "B4_mean_log_gap"):
            tests.append((f"{lang} {n} vs shuffle", r["order"][n]))
        tests.append((f"{lang} B1_repeat_prev vs null1", r["B1_vs_null1"]))
        for kind in ("overlap_top5", "overlap_own_top5"):
            for k in PAIRS:
                if k in r[kind]:
                    tests.append((f"{lang} {kind} {k} vs null1", r[kind][k]))
        for n in ("P1_same_line", "P2_line_first", "P3_line_last", "P4_par_first_line", "F2_near_adjacent",
                  "F3_near_within3"):
            tests.append((f"{lang} {n} vs shuffle", r["order"][n]))
        for g, s in r["sections"].items():
            for n in ("C1_top1", "C3_top5", "C4_simpson"):
                for nu in ("null1", "null2"):
                    tests.append((f"{lang} section {g} {n} vs {nu}", s[n][nu]))
            tests.append((f"{lang} section {g} B1 vs shuffle", s["B1_vs_shuffle"]))
    return tests


def run_summary():
    book = {lang: json.loads((RESULTS / f"favourites_book_{lang}_explore.json").read_text(encoding="utf-8"))
            for lang in ("B", "A")}
    tests = book_tests(book)
    adj = holm([s["p"] for _, s in tests])
    table = [{"test": name, "observed": s["observed"], "null mean": s["null mean"], "z": s["z"], "ratio": s["ratio"],
              "p raw": s["p"], "p Holm": a, "draws": s["draws"]} for (name, s), a in zip(tests, adj)]
    comp = {}
    for f in sorted(RESULTS.glob("favourites_compare_*_explore.json")):
        comp[f.stem] = json.loads(f.read_text(encoding="utf-8"))
    n_comp = sum(len(v["texts"]) for v in comp.values())
    out = {"half": "explore (first) only; no clean confirming set exists, all results exploratory",
           "book tests": len(tests), "holm family": "all book tests above", "tests": table,
           "comparison texts analysed": n_comp,
           "comparison note": "comparison-text z scores are descriptive, not in the Holm family"}
    (RESULTS / "favourites_summary_explore.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8",
                                                             newline="\n")
    for row in table:
        z = row["z"]
        print(f"{row['test']:58} obs {row['observed']:.4f} null {row['null mean']:.4f} "
              f"z {z if z is None else round(z, 2)} p {row['p raw']:.4g} holm {row['p Holm']:.3g}")
    print(len(tests), "book tests;", n_comp, "comparison texts")


def key_row(r):
    cc = r["concentration"]
    return {"C1 obs": cc["C1_top1"]["null1"]["observed"], "C1 ratio n1": cc["C1_top1"]["null1"]["ratio"],
            "C3 obs": cc["C3_top5"]["null1"]["observed"], "C3 ratio n1": cc["C3_top5"]["null1"]["ratio"],
            "C3 ratio n2": cc["C3_top5"]["null2"]["ratio"],
            "C4 obs": cc["C4_simpson"]["null1"]["observed"], "C4 ratio n1": cc["C4_simpson"]["null1"]["ratio"],
            "C4 ratio n2": cc["C4_simpson"]["null2"]["ratio"],
            "C7 ratio n1": cc["C7_fam_top5"]["null1"]["ratio"],
            "B1 obs": r["order"]["B1_repeat_prev"]["observed"], "B1 ratio shuffle": r["order"]["B1_repeat_prev"]["ratio"],
            "B1 ratio n1": r["B1_vs_null1"]["ratio"], "B3 ratio shuffle": r["order"]["B3_within10"]["ratio"],
            "F2 ratio shuffle": r["order"]["F2_near_adjacent"]["ratio"],
            "C3 excess p10-p90": [r["page_spread"]["C3_excess_over_null1"]["p10"],
                                  r["page_spread"]["C3_excess_over_null1"]["p90"]],
            "C4 page ratio p10-p90": [r["page_spread"]["C4_ratio_to_null1"]["p10"],
                                      r["page_spread"]["C4_ratio_to_null1"]["p90"]]}


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "book":
        lang = sys.argv[2]
        t = Text(book_pages(lang), glyphs)
        res = analyse(t, 10000, 1000, 1000, sections=True)
        res["half"] = "explore (first) only"
        res["language"] = lang
        (RESULTS / f"favourites_book_{lang}_explore.json").write_text(json.dumps(res, indent=1) + "\n",
                                                                      encoding="utf-8", newline="\n")
        print(json.dumps(key_row(res), indent=1), res["seconds"])
    elif what == "plant":
        run_plant()
    elif what == "makers":
        run_makers()
    elif what == "compare":
        group, lang = sys.argv[2], sys.argv[3]
        meta = book_pages(lang)
        path = RESULTS / f"favourites_compare_{group}_{lang}_explore.json"
        done = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"texts": {}}
        t0 = time.time()
        for name, kind, pages, signs in compare_texts(group, lang, meta):
            if name in done["texts"]:
                continue
            if len(pages) != len(meta):
                print("skip", name, "pages", len(pages), "of", len(meta))
                continue
            t = Text(inherit(pages, meta), signs)
            r = analyse(t, 1000, 200, 200)
            r["kind"] = kind
            done["texts"][name] = r
            done["half"] = "explore (first) layout only"
            path.write_text(json.dumps(done, indent=1) + "\n", encoding="utf-8", newline="\n")
            print(name, json.dumps({k: (np.round(v, 4).tolist() if not isinstance(v, str) else v)
                                    for k, v in key_row(r).items()}), r["seconds"], flush=True)
            if time.time() - t0 > 200:
                print("stopping early to keep the run short; run again to continue", flush=True)
                break
    elif what == "summary":
        run_summary()
