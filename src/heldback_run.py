"""The one-time held-back run (HELDBACK-PLAN.md). One command computes every primary claim and the secondary list
on one set of pages and writes ONE results file.

    cd C:/projects/voynich
    python -I src/heldback_run.py --set open                 # reproduce the published open-page numbers (table)
    python -I src/heldback_run.py --set fake --seed 3        # a fake held-back set drawn from OPEN pages
    python -I src/heldback_run.py --set real --open-heldback-once      # THE run. Once. See the guards below.

Guards on --set real (all must hold, or the program stops before the loader is called):
  - the flag --open-heldback-once is given,
  - results/heldback_go.txt exists (made by the person who runs it, after the 24-hour wait; this program never makes it),
  - results/heldback_run_started.txt and results/heldback_results.json do not exist (no second run),
  - this file's SHA-256 is written in HELDBACK-PLAN.md (so the code is the frozen code),
  - data/holdout.json and the transliteration file have the SHA-256 values frozen below,
  - logs/heldback_access.log has exactly the 7 setup lines of 24 December 2026 (no earlier opening).
Then it writes the start time to results/heldback_run_started.txt, loads the held-back leaves ONCE through
loader.load(which="heldback", ...) (one line in the access log), drops the 4 reserve leaves before any statistic,
computes everything, writes results/heldback_results.json, and prints only "done" (or an error type and line).

Every statistic is re-implemented here, from the scripts and write-ups named beside it; only the loader is imported.
No word is given a meaning. Nothing here decodes anything.
"""
import argparse
import copy
import datetime
import hashlib
import json
import math
import sys
import traceback
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import HOLDOUT, ROOT, ZL, glyphs, held_back_leaves, leaf_of, load  # noqa: E402

# ----------------------------------------------------------------------------------------------- frozen settings
ALPHA = 0.05                       # family error rate, one-sided, Holm across the primary claims
SHUFFLES = 10000                   # shuffles or re-draws for every primary p-value. The smallest p a shuffle test can
                                   # give is 1/(SHUFFLES+1). The strictest Holm bar is ALPHA/8 = 0.00625, which needs
                                   # at least 160 shuffles (1/161 < 0.00625); 10,000 measure p near the bar to about
                                   # +-0.0008 and match the plan.
SEC_SHUFFLES = 2000                # secondary (exploratory) list: no pass mark, fewer shuffles
M_BASE_SHUFFLES = 100              # page shuffles for the tie baseline (M3, M4), as measures.measure_all uses
UNDER_BIN = 0.05                   # "directly under": sideways distance under 5% of the line width
SEED = 20261227                    # base seed; every claim adds its own fixed offset below
SEEDS = {"P1": 1, "P2": 1, "P3": 3, "P4": 4, "P5": 5, "P6": 6, "P7": 7, "P8": 8,
         "S1": 11, "S2": 12, "S3": 13, "S4": 14, "S5": 15, "S6": 16, "S7": 17, "S8": 1, "S9": 19, "S10": 20,
         "S11": 21, "S12": 22, "S13": 23}

# Claim 7's pass mark, fixed on 26 December 2026 BEFORE any held-back data was seen, from the open-page effect and its
# spread: the pooled directly-under ratio against the own-third yardstick on ALL open pages (Currier A and B, exact
# and one-sign look-alikes, source one line up) is R_open = 1.0794 with a page re-draw standard error of 0.0233
# (`--set open`, results/heldback_repro.json). The mark is the top of the open pages' 95% range,
# R_open + 1.96 x 0.0233 = 1.1251, rounded up to 1.13. UNDER2.md's "under 1.10" was written after seeing results and
# is NOT used.
UNDER_MARK = 1.13
LABEL_MARK = 1.10                  # claim 8, as approved in the draft plan

# Primary list. Claims 7 and 8 stayed only if the dry run gave them power of at least 0.6 (decision 2). The dry run
# (src/heldback_dryrun.py, results/heldback_dryrun.json; 20 fake sets from open pages) gave claim 7 power 0.05, so it
# moved to the secondary list as S12, and Holm is over the 7 claims left. Claim 8 had 0.60 (Holm over 8) and 0.70
# (Holm over 7), so it stayed.
PRIMARY = ["P1", "P2", "P3", "P4", "P5", "P6", "P8"]
SECONDARY = ["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "S9", "S10", "S11", "S12"]

# The verdict rules, word for word as applied in verdict() below.
RULES = {
    "confirmed": "floor met, direction right, and Holm-adjusted p at most ALPHA (0.05)",
    "not confirmed": "floor met, and either the direction is wrong or the estimate's 95% range lies wholly on the "
                     "weak side of the claim's 'half size'; for the claims judged against a fixed mark (2, 7 and 8) "
                     "only the 95% range counts: wholly on the wrong side of the mark",
    "cannot tell": "anything else, including a floor not met (a claim below its floor enters Holm with p = 1)",
}

# Expected checksums, frozen with the plan. The transliteration checksum is the one published in SOURCES.md.
HOLDOUT_SHA = "315d8c4ec523a766a13b81f798f19c9cbaa346c71fe81301f3911f014ddbf40e"
ZL_SHA = "bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc"
SETUP_LOG_LINES = 7
PLAN = ROOT / "HELDBACK-PLAN.md"
RESULTS = ROOT / "results"
REAL_OUT = RESULTS / "heldback_results.json"
STARTED = RESULTS / "heldback_run_started.txt"
GO = RESULTS / "heldback_go.txt"
RESERVE_FILE = RESULTS / "heldback_reserve.json"
REAL_REASON = "HELDBACK-PLAN one-time run of src/heldback_run.py, frozen code sha256 {sha}"

# Published open-page numbers each statistic must reproduce (source in brackets).
PUBLISHED = {
    "P1 r ch/sh, all open B": (-0.150, "results/place_check.json (PLACE.md)"),
    "P1 r k/t, all open B": (0.126, "results/place_check.json"),
    "P1 z ch/sh, all open B": (-8.9, "results/place_check.json, 1,000 shuffles"),
    "P1 z k/t, all open B": (7.8, "results/place_check.json, 1,000 shuffles"),
    "P2 M3, all open B": (0.25282, "results/step3_manuscript.csv"),
    "P2 M4, all open B": (-0.06469, "results/step3_manuscript.csv"),
    "P3 ratio, all open A": (0.45, "LINESTARTS.md (6.0% against 13.4%)"),
    "P3 ratio, all open B": (0.67, "LINESTARTS.md (10.7% against 16.0%)"),
    "P4 page-rate sd -ain/-aiin, all open B": (0.203, "results/pagetail.json"),
    "P4 page-rate sd one e/two e, all open B": (0.120, "results/pagetail.json"),
    "P4 page-rate sd k/t, all open B": (0.103, "results/pagetail.json"),
    "P4 page-rate sd ch/sh, all open B": (0.123, "results/pagetail.json"),
    "P4 spread z -ain/-aiin": (34.4, "results/pagetail.json, 1,000 shuffles"),
    "P4 spread z one e/two e": (11.7, "results/pagetail.json"),
    "P4 spread z k/t": (15.4, "results/pagetail.json"),
    "P4 spread z ch/sh": (25.4, "results/pagetail.json"),
    "P5 repeats, first-half B": (82, "WORDCODE.md"),
    "P5 ratio, first-half B": (1.32, "WORDCODE.md, 1,000 shuffles"),
    "P6 m last share B, all open": (0.807, "results/a_check.json"),
    "P6 m last share A, all open": (0.461, "results/a_check.json"),
    "P7 zero-bin pairs, first-half pooled": (633, "results/under2.json (UNDER2.md)"),
    "P7 ratio against own third, first-half pooled": (1.067, "results/under2.json, 2,000 draws"),
    "P8 near rate own section, all open": (0.7057, "results/labelref.json"),
    "P8 ratio, all open": (0.99, "results/labelref.json, 2,000 draws"),
    "S1 qokedy two below if here, first-half bathing": (0.28, "ALTLINES.md"),
    "S1 qokedy two below if not, first-half bathing": (0.10, "ALTLINES.md"),
    "S2 word layer cross / matched within, all open B": (0.241, "results/linebreak_matched.json"),
    "S3 page near rate, all open": (0.4906, "results/labelref.json"),
    "S3 page ratio, all open": (1.11, "results/labelref.json"),
    "S4 openers start with a tall sign, B": (0.868, "results/opener.json"),
    "S4 openers start with a tall sign, A": (0.849, "results/opener.json"),
    "S5 p-type signs per word, first lines B": (0.1742, "results/swap.json"),
    "S5 p-type signs per word, body lines B": (0.0121, "results/swap.json"),
    "S6 -ain/-aiin together r, A": (0.132, "results/pagetail.json"),
    "S7 near-copy ratio B": (1.04, "results/nearcopy.json"),
    "S7 near-copy ratio A": (1.01, "results/nearcopy.json"),
    "S8 M3, all open A": (0.13273, "results/step3_manuscript.csv"),
    "S10 together r -ain/-aiin, B": (0.651, "results/pagetail.json"),
    "S10 together r ch/sh, B": (0.483, "results/pagetail.json"),
    "S11 r ch/sh, all open A": (-0.113, "results/place_check.json"),
    "S11 r k/t, all open A": (0.103, "results/place_check.json"),
}

# Open-page sizes used for the "half size" of claim 4 (results/pagetail.json, Currier B tokens and z).
P4_OPEN = {"-ain / -aiin": (2925, 34.4), "one e / two e": (5337, 11.7), "k / t": (8264, 15.4), "ch / sh": (7143, 25.4)}


# ----------------------------------------------------------------------------------------------- small helpers
def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def now():
    return datetime.datetime.now().isoformat(timespec="seconds")


def rnd(v, k=4):
    if v is None:
        return None
    v = float(v)
    return None if math.isnan(v) else round(v, k)


def para_lines(p):
    return [l for l in p.lines if l.kind[:1] == "P" and l.words]


def gtuples(words):
    return [g for g in (tuple(glyphs(w)) for w in words) if g]


def gid(*cols):
    m = {}
    return np.array([m.setdefault(k, len(m)) for k in zip(*cols)], dtype=np.int64)


def normal_tail(z):
    return 0.5 * math.erfc(z / math.sqrt(2.0))


def emp_p(null, obs, side):
    """One-sided shuffle p: (1 + shuffles at least as extreme) / (shuffles + 1)."""
    null = np.asarray(null)
    k = int((null >= obs - 1e-12).sum()) if side == "high" else int((null <= obs + 1e-12).sum())
    return (k + 1) / (len(null) + 1)


def batches(total, size=500):
    done = 0
    while done < total:
        s = min(size, total - done)
        yield s
        done += s


def group_perms(g, rng, s):
    """s rows; row t: indexes into the original order such that y[idx] is y shuffled inside groups g.
    Use as shuffled[:, slots] = y[idx] with slots = argsort(g, stable)."""
    return np.argsort(g[None, :] + rng.random((s, len(g))), axis=1, kind="stable")


def summarise(null):
    null = np.asarray(null, dtype=float)
    return {"mean": rnd(null.mean()), "sd": rnd(null.std()), "2.5%": rnd(np.percentile(null, 2.5)),
            "97.5%": rnd(np.percentile(null, 97.5)), "draws": int(len(null))}


def one_sign(a, b):
    """a and b differ by exactly one sign (changed, added or dropped)."""
    la, lb = len(a), len(b)
    if la == lb:
        return sum(x != y for x, y in zip(a, b)) == 1
    if abs(la - lb) != 1:
        return False
    if la < lb:
        a, b = b, a
    i = 0
    while i < len(b) and a[i] == b[i]:
        i += 1
    return a[i + 1:] == b[i:]


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    adj, run = [1.0] * len(ps), 0.0
    for r, i in enumerate(order):
        run = max(run, min(1.0, (len(ps) - r) * ps[i]))
        adj[i] = run
    return adj


# ----------------------------------------------------------------------------------------------- spelling switches
# From src/pagetail_run.py (sw_tail, sw_e, sw_first). Each returns (stem, 0 or 1) or None.
def sw_tail(g):
    if g[-3:] == ("a", "i", "n") and (len(g) < 4 or g[-4] != "i"):
        return "".join(g[:-3]), 0
    if g[-4:] == ("a", "i", "i", "n") and (len(g) < 5 or g[-5] != "i"):
        return "".join(g[:-4]), 1
    return None


def sw_e(g):
    for end in (("d", "y"), ("y",)):
        n = len(end)
        if g[-n:] == end:
            body = g[:-n]
            k = 0
            while k < len(body) and body[-1 - k] == "e":
                k += 1
            if k in (1, 2):
                return "".join(body[:len(body) - k]) + "|" + "".join(end), k - 1
            return None
    return None


def sw_first(pair):
    a, b = pair

    def f(g):
        for i, x in enumerate(g):
            if x in (a, b):
                return "".join(g[:i]) + "_" + "".join(g[i + 1:]), int(x == b)
        return None
    return f


SWITCHES = {"-ain / -aiin": sw_tail, "one e / two e": sw_e,
            "k / t": sw_first(("k", "t")), "ch / sh": sw_first(("ch", "sh"))}


# ----------------------------------------------------------------------------------------------- P1 / S11: place in line
# From src/place_run.py (collect: lines of 5+ words, first and last word left out) and src/place_check.py
# (wide_stem_null, within=("stem",)): r between place in the line and the choice, page means taken out, against
# shuffles of the choice among words of the same stem across the set's Currier language.
def place_tokens(pages, lang, fn, cut=1, min_words=5):
    page, x, v, stem = [], [], [], []
    for p in pages:
        if p.language != lang:
            continue
        for l in para_lines(p):
            gs = gtuples(l.words)
            n = len(gs)
            if n < min_words:
                continue
            for i in range(cut, n - cut):
                r = fn(gs[i])
                if r:
                    page.append(p.name)
                    x.append(i / (n - 1))
                    v.append(r[1])
                    stem.append(r[0])
    return {"page": np.array(page, dtype=object), "x": np.array(x, float), "v": np.array(v, float),
            "stem": np.array(stem, dtype=object)}


def place_r(T, n_shuf, rng):
    """Seen r, and r under n_shuf within-stem shuffles."""
    n = len(T["v"])
    if n < 10:
        return None
    pg = gid(T["page"])
    cnt = np.bincount(pg).astype(float)
    xd = T["x"] - (np.bincount(pg, weights=T["x"]) / cnt)[pg]
    sx = math.sqrt(float((xd ** 2).sum()))
    P = np.zeros((n, pg.max() + 1))
    P[np.arange(n), pg] = 1.0
    total = float(T["v"].sum())

    def r_rows(Y):
        S = Y @ P
        ss = total - (S ** 2 / cnt[None, :]).sum(1)
        with np.errstate(invalid="ignore", divide="ignore"):
            return (Y @ xd) / (sx * np.sqrt(ss))
    obs = float(r_rows(T["v"][None, :])[0])
    g = gid(T["stem"])
    slots = np.argsort(g, kind="stable")
    rs = []
    for s in batches(n_shuf):
        idx = group_perms(g, rng, s)
        Y = np.empty((s, n))
        Y[:, slots] = T["v"][idx]
        rs.append(r_rows(Y))
    return obs, np.concatenate(rs), n


def stat_place(pages, lang, n_shuf, rng, half=(-0.075, 0.065)):
    parts = {}
    for name in ("ch / sh", "k / t"):
        T = place_tokens(pages, lang, SWITCHES[name])
        res = place_r(T, n_shuf, rng)
        if res is None:
            return {"floor met": False, "note": f"too few {name} words"}
        obs, rs, n = res
        m, sd = float(rs.mean()), float(rs.std())
        parts[name] = {"words": n, "r seen": obs, "r expected": m, "z": (obs - m) / sd if sd else float("nan"),
                       "null": rs, "sd": sd}
    zsh, zt = parts["ch / sh"]["z"], parts["k / t"]["z"]
    comb = (-zsh + zt) / math.sqrt(2)
    nsh = (parts["ch / sh"]["null"] - parts["ch / sh"]["r expected"]) / parts["ch / sh"]["sd"]
    nt = (parts["k / t"]["null"] - parts["k / t"]["r expected"]) / parts["k / t"]["sd"]
    cnull = (-nsh + nt) / math.sqrt(2)
    p = emp_p(cnull, comb, "high")
    rsh, rt = parts["ch / sh"]["r seen"], parts["k / t"]["r seen"]
    direction = rsh < 0 and rt > 0 and zsh < 0 and zt > 0
    rng_sh = [rsh - 1.96 * parts["ch / sh"]["sd"], rsh + 1.96 * parts["ch / sh"]["sd"]]
    rng_t = [rt - 1.96 * parts["k / t"]["sd"], rt + 1.96 * parts["k / t"]["sd"]]
    weak = rng_sh[0] > half[0] or rng_t[1] < half[1]
    floor = parts["ch / sh"]["words"] >= 500 and parts["k / t"]["words"] >= 500
    return {"statistic": "(-z ch/sh + z k/t) / sqrt 2, z against within-stem shuffles", "value": rnd(comb, 3),
            "parts": {k: {"words": v["words"], "r seen": rnd(v["r seen"]), "r expected": rnd(v["r expected"]),
                          "z": rnd(v["z"], 2), "r 95% range": [rnd(x) for x in (rng_sh if k == "ch / sh" else rng_t)]}
                      for k, v in parts.items()},
            "null": summarise(cnull), "p": p, "direction right": bool(direction), "weak side": bool(weak),
            "floor met": bool(floor), "floor": "500 words in each of ch/sh and k/t"}


# ----------------------------------------------------------------------------------------------- P2 / S8: the tie
# From src/measures.py (Text, raw_m3, raw_m4, measure_all with n = 100 and the same random-number order, so the
# published value comes back exactly): M3 = tie between last sign of a word and first sign of the next, linked
# neighbours in a line, page-shuffle mean taken off; M4 = the same across a line end inside a paragraph, divided by M3.
def entropy(counts):
    c = np.asarray(counts, dtype=float)
    c = c[c > 0]
    if c.size == 0:
        return 0.0
    p = c / c.sum()
    return float(-(p * np.log2(p)).sum())


def mi_codes(a, b, ka, kb):
    if len(a) == 0:
        return float("nan")
    joint = np.bincount(a * kb + b, minlength=ka * kb)
    return entropy(np.bincount(a, minlength=ka)) + entropy(np.bincount(b, minlength=kb)) - entropy(joint)


class TieText:
    def __init__(self, pages):
        ids, vocab, word, page, link, last_in, para = {}, [], [], [], [], [], []
        for pi, p in enumerate(pages):
            for l in p.lines:
                if l.kind[0] != "P" or not l.words:
                    continue
                for i, w in enumerate(l.words):
                    if w not in ids:
                        ids[w] = len(vocab)
                        vocab.append(w)
                    word.append(ids[w])
                    page.append(pi)
                    last = i + 1 == len(l.words)
                    link.append(not last and l.gaps[i] != "-")
                    last_in.append(last)
                    para.append(bool(l.starts_paragraph))
        self.n = len(word)
        self.word = np.array(word, dtype=np.int64)
        pg = np.array(page, dtype=np.int64)
        self.page = np.unique(pg, return_inverse=True)[1] if self.n else pg
        self.link = np.array(link, dtype=bool)
        last_in = np.array(last_in, dtype=bool)
        para = np.array(para, dtype=bool)
        eol = np.zeros(self.n, dtype=bool)
        if self.n > 1:
            eol[:-1] = last_in[:-1] & (self.page[1:] == self.page[:-1]) & ~para[1:]
        self.eol = eol
        sid = {}
        spell = [tuple(glyphs(w)) for w in vocab]
        for s in spell:
            for g in s:
                sid.setdefault(g, len(sid))
        self.k = max(len(sid), 1)
        self.first = np.array([sid[s[0]] for s in spell], dtype=np.int64)
        self.last = np.array([sid[s[-1]] for s in spell], dtype=np.int64)
        self.at3 = np.flatnonzero(self.link)
        self.at4 = np.flatnonzero(self.eol)

    def raw(self, w, at):
        return mi_codes(self.last[w[at]], self.first[w[at + 1]], self.k, self.k)

    def m3_m4(self, seed=1, n=M_BASE_SHUFFLES):
        rng = np.random.default_rng(seed)
        r3, r4 = self.raw(self.word, self.at3), self.raw(self.word, self.at4)
        b3 = b4 = 0.0
        for _ in range(n):
            s = self.word[np.argsort(self.page + rng.random(self.n), kind="stable")]
            b3 += self.raw(s, self.at3) / n
            b4 += self.raw(s, self.at4) / n
            rng.random(self.n)                 # measure_all's line shuffle (for M2) uses these draws
            rng.permutation(self.n)            # measure_all's whole-text shuffle (for M10) uses these draws
        m3 = r3 - b3
        m4 = (r4 - b4) / m3 if m3 >= 0.005 else float("nan")
        return m3, m4, int(self.eol.sum())


def stat_tie(pages, seed):
    B = [p for p in pages if p.language == "B" and para_lines(p)]
    t = TieText(B)
    m3, m4, ends = t.m3_m4(seed)
    if math.isnan(m4) or len(B) < 3:
        return {"floor met": False, "M3": rnd(m3), "line ends": ends, "note": "M3 under 0.005 or too few pages"}
    jk = []
    for i in range(len(B)):
        tt = TieText(B[:i] + B[i + 1:])
        jk.append(tt.m3_m4(seed)[1])
    jk = np.array(jk)
    g = len(jk)
    se = math.sqrt((g - 1) / g * float(np.nansum((jk - np.nanmean(jk)) ** 2)))
    z = (0.5 - m4) / se if se > 0 else float("nan")
    p = normal_tail(z) if not math.isnan(z) else 1.0
    lo, hi = m4 - 1.96 * se, m4 + 1.96 * se
    return {"statistic": "M4 (line-end tie / within-line tie); claim M4 < 0.5; z = (0.5 - M4) / jackknife spread",
            "value": rnd(m4), "M3": rnd(m3), "line ends": ends, "pages": len(B), "jackknife spread": rnd(se),
            "95% range": [rnd(lo), rnd(hi)], "null": {"kind": "normal, centred on 0.5, spread from leaving out one page"},
            "p": p, "direction right": bool(m4 < 0.5), "weak side": bool(lo > 0.5),
            "floor met": bool(ends >= 250 and m3 >= 0.005), "floor": "250 line ends inside paragraphs, M3 >= 0.005"}


# ----------------------------------------------------------------------------------------------- P3: line starts
# From src/linestarts_common.py (Lines with default settings, pairs lag 1 skip 1, expect_same, shuffle_inside, jack,
# test): a line and the next line of the same paragraph, the paragraph's first line never the upper line; first signs
# compared; expected share worked out pair by pair with values shuffled inside the paragraph.
class StartLines:
    def __init__(self, pages):
        page, para, place, first, lang = [], [], [], [], []
        pc = -1
        for pi, p in enumerate(pages):
            fresh = True
            pl = 0
            for l in p.lines:
                if not l.words or l.kind[0] != "P":
                    continue
                if l.starts_paragraph or fresh:
                    pc += 1
                    pl = 0
                fresh = False
                page.append(pi)
                para.append(pc)
                place.append(pl)
                first.append(glyphs(l.words[0])[0])
                lang.append(p.language)
                pl += 1
        self.n = len(page)
        self.page = np.array(page, dtype=np.int64)
        self.para = np.array(para, dtype=np.int64)
        self.place = np.array(place, dtype=np.int64)
        ids = {}
        self.feat = np.array([ids.setdefault(f, len(ids)) for f in first], dtype=np.int64)
        self.lang = np.array(lang, dtype=object)


def expect_same(feat, group, a, b, pool):
    g = np.unique(group[pool], return_inverse=True)[1]
    gidx = np.full(len(feat), -1, dtype=np.int64)
    gidx[pool] = g
    k = int(feat.max()) + 1
    table = np.zeros((g.max() + 1, k))
    np.add.at(table, (g, feat[pool]), 1)
    m = table.sum(1)
    within = (table * (table - 1)).sum(1) / np.maximum(m * (m - 1), 1)
    return within[gidx[a]]                    # a and b are always in the same paragraph here


def jack_ratio(seen, expected, page):
    ids = np.unique(page, return_inverse=True)[1]
    s = np.bincount(ids, weights=seen.astype(float))
    e = np.bincount(ids, weights=expected)
    S, E, G = s.sum(), e.sum(), len(s)
    ratio = S / E if E > 0 else float("nan")
    if G < 2:
        return ratio, float("nan")
    with np.errstate(divide="ignore", invalid="ignore"):
        ra = np.where((E - e) > 0, (S - s) / (E - e), np.nan)
    se = math.sqrt((G - 1) / G * float(np.nansum((ra - np.nanmean(ra)) ** 2)))
    return ratio, se


def stat_linestarts(pages, n_shuf, rng, langs=("A", "B"), half=0.79):
    L = StartLines(pages)
    keep = np.isin(L.lang, list(langs))
    a = np.arange(L.n - 1)
    b = a + 1
    ok = (L.para[a] == L.para[b]) & (L.place[a] >= 1) & keep[a] & keep[b]
    a, b = a[ok], b[ok]
    if len(a) < 2:
        return {"floor met": False, "pairs": int(len(a))}
    pool = np.zeros(L.n, dtype=bool)
    pool[a] = True
    pool[b] = True
    exp = expect_same(L.feat, L.para, a, b, pool)
    seen = L.feat[a] == L.feat[b]
    ratio, se = jack_ratio(seen, exp, L.page[a])
    idx = np.flatnonzero(pool)
    g = L.para[idx]
    slots = idx[np.argsort(g, kind="stable")]
    got = []
    for s in batches(n_shuf):
        order = idx[np.argsort(g[None, :] + rng.random((s, len(idx))), axis=1, kind="stable")]
        F = np.tile(L.feat, (s, 1))
        F[:, slots] = L.feat[order]
        got.append((F[:, a] == F[:, b]).mean(1))
    got = np.concatenate(got)
    sm = float(seen.mean())
    p = emp_p(got, sm, "low")
    lo, hi = ratio - 1.96 * se, ratio + 1.96 * se
    return {"statistic": "first-sign matches between neighbouring lines / expected with lines shuffled in the paragraph",
            "value": rnd(ratio), "pairs": int(len(a)), "seen share": rnd(sm), "expected share": rnd(exp.mean()),
            "95% range": [rnd(lo), rnd(hi)], "null": summarise(got / exp.mean()), "p": p,
            "direction right": bool(ratio < 1), "weak side": bool(lo > half), "floor met": bool(len(a) >= 300),
            "floor": "300 line pairs"}


# ----------------------------------------------------------------------------------------------- P4 / S6 / S10
# From src/pagetail_run.py (tokens, page_rates with 15 or more cases, wvar, together): page rates of each spelling
# choice against shuffles that deal the two forms among uses of the same stem.
def switch_tokens(pages, lang, fn):
    pg, stem, v = [], [], []
    for i, p in enumerate(pages):
        if p.language != lang:
            continue
        for l in para_lines(p):
            for w in l.words:
                r = fn(tuple(glyphs(w)))
                if r:
                    pg.append(i)
                    stem.append(r[0])
                    v.append(r[1])
    return np.array(pg, dtype=np.int64), np.array(stem, dtype=object), np.array(v, dtype=float)


def wcorr_rows(X, Y, w):
    tw = w.sum()
    mx = (X * w).sum(1, keepdims=True) / tw
    my = (Y * w).sum(1, keepdims=True) / tw
    sxx = (w * (X - mx) ** 2).sum(1)
    syy = (w * (Y - my) ** 2).sum(1)
    sxy = (w * (X - mx) * (Y - my)).sum(1)
    with np.errstate(invalid="ignore", divide="ignore"):
        return sxy / np.sqrt(sxx * syy)


def switch_test(pages, lang, name, n_shuf, rng, min_page=15):
    pg, stem, v = switch_tokens(pages, lang, SWITCHES[name])
    out = {"switch": name, "tokens": int(len(v))}
    if len(v) == 0:
        out["pages used"] = 0
        return out, None, None
    cnt = np.bincount(pg)
    kept = np.flatnonzero(cnt >= min_page)
    out["pages used"] = int(len(kept))
    sg = gid(stem)
    slots = np.argsort(sg, kind="stable")
    n = len(v)
    # spread of page rates
    kp = np.isin(pg, kept)
    colmap = {p: j for j, p in enumerate(kept)}
    P = np.zeros((n, max(len(kept), 1)))
    for i in np.flatnonzero(kp):
        P[i, colmap[pg[i]]] = 1.0
    nk = cnt[kept].astype(float)
    tot = nk.sum()

    def wvar_rows(Y):
        S = Y @ P
        if len(kept) == 0:
            return np.full(Y.shape[0], np.nan)
        m = S.sum(1, keepdims=True) / tot
        return (nk[None, :] * (S / nk[None, :] - m) ** 2).sum(1) / tot
    # together: (page, stem) cells with 3+ uses and 8+ other uses on the page
    cell = gid(pg, stem)
    ccount = np.bincount(cell).astype(float)
    stem_tot = np.bincount(sg, weights=v)
    base = stem_tot / np.bincount(sg)
    cell_page = np.zeros(cell.max() + 1, dtype=np.int64)
    cell_page[cell] = pg
    cell_stem = np.zeros(cell.max() + 1, dtype=np.int64)
    cell_stem[cell] = sg
    page_n = np.bincount(pg, minlength=pg.max() + 1).astype(float)
    rest = page_n[cell_page] - ccount
    use = (ccount >= 3) & (rest >= 8)
    used = np.flatnonzero(use)
    ucol = {c: j for j, c in enumerate(used)}
    Cu = np.zeros((n, max(len(used), 1)))             # one column per used (page, stem) cell
    for i in range(n):
        j = ucol.get(cell[i])
        if j is not None:
            Cu[i, j] = 1.0
    Pall = np.zeros((n, pg.max() + 1))                # one column per page
    Pall[np.arange(n), pg] = 1.0
    base_page = np.bincount(pg, weights=base[sg], minlength=pg.max() + 1)   # sum of stem rates on the page
    cb_u = ccount[used] * base[cell_stem[used]]
    rest_u = np.where(rest[used] > 0, rest[used], 1)

    def together_rows(Y):
        Cs = Y @ Cu                                    # used cell sums
        left = Cs[:, :len(used)] - cb_u[None, :]
        page_left = Y @ Pall - base_page[None, :]      # leftover of the whole page
        X = Cs[:, :len(used)] / ccount[used][None, :] - base[cell_stem[used]][None, :]
        Yy = (page_left[:, cell_page[used]] - left) / rest_u[None, :]
        return wcorr_rows(X, Yy, ccount[used])
    obs_var = float(wvar_rows(v[None, :])[0])
    obs_tog = float(together_rows(v[None, :])[0]) if use.sum() >= 5 else float("nan")
    nv, nt = [], []
    for s in batches(n_shuf, 250):
        idx = group_perms(sg, rng, s)
        Y = np.empty((s, n))
        Y[:, slots] = v[idx]
        nv.append(wvar_rows(Y))
        if use.sum() >= 5:
            nt.append(together_rows(Y))
    nv = np.concatenate(nv)
    out.update({"spread of page rates (sd)": rnd(math.sqrt(obs_var)) if len(kept) else None,
                "spread expected (sd)": rnd(math.sqrt(nv.mean())) if len(kept) else None,
                "spread z": rnd((obs_var - nv.mean()) / nv.std(), 2) if len(kept) and nv.std() > 0 else None,
                "stems move together (r)": rnd(obs_tog, 3), "cells": int(use.sum())})
    zt = None
    if nt:
        nt = np.concatenate(nt)
        nt = nt[~np.isnan(nt)]
        if len(nt) and nt.std() > 0 and not math.isnan(obs_tog):
            zt = (obs_tog - nt.mean()) / nt.std()
            out["together z"] = rnd(zt, 2)
            out["together p (high)"] = emp_p(nt, obs_tog, "high")
    zs = (nv - nv.mean()) / nv.std() if nv.std() > 0 else None
    return out, ((obs_var - nv.mean()) / nv.std() if nv.std() > 0 else None), zs


def stat_pagetail(pages, n_shuf, rng):
    parts, zobs, znull = [], [], []
    for name in SWITCHES:
        out, z, zs = switch_test(pages, "B", name, n_shuf, rng)
        out["kept"] = bool(out.get("pages used", 0) >= 8 and z is not None)
        parts.append(out)
        if out["kept"]:
            zobs.append(z)
            znull.append(zs)
    k = len(zobs)
    if k < 2:
        return {"floor met": False, "parts": parts, "note": "fewer than 2 choices with 8 pages"}
    comb = sum(zobs) / math.sqrt(k)
    cnull = sum(znull) / math.sqrt(k)
    p = emp_p(cnull, comb, "high")
    positive = sum(z > 0 for z in zobs)
    half = sum(P4_OPEN[o["switch"]][1] * math.sqrt(o["tokens"] / P4_OPEN[o["switch"]][0]) / 2
               for o in parts if o["kept"]) / math.sqrt(k)
    return {"statistic": "sum of spread z over the kept choices / sqrt(number kept)", "value": rnd(comb, 2),
            "parts": parts, "choices kept": k, "null": summarise(cnull), "p": p,
            "direction right": bool(positive >= k - 1 and positive >= 2),
            "half size (z)": rnd(half, 2), "95% range": [rnd(comb - 1.96, 2), rnd(comb + 1.96, 2)],
            "weak side": bool(comb + 1.96 < half), "floor met": True,
            "floor": "a choice needs 8 pages with 15+ cases; at least 2 choices"}


# ----------------------------------------------------------------------------------------------- P5: repeats
# From src/wordcode_check.py (repeats) on ideas_common.book_lines(pages, "B") flattened per page.
def flat_pages(pages, lang):
    out = []
    for p in pages:
        if p.language != lang:
            continue
        ws = [w for l in para_lines(p) for w in l.words]
        if ws:
            out.append(ws)
    return out


def poisson_sf(k, lam):
    """P(X >= k) for X ~ Poisson(lam)."""
    if k <= 0:
        return 1.0
    term = math.exp(-lam)
    cdf = term
    for i in range(1, k):
        term *= lam / i
        cdf += term
    return max(0.0, 1.0 - cdf)


def poisson_range(k):
    """Exact 95% range for a Poisson mean given k (by bisection)."""
    def cdf(kk, lam):
        return 1.0 - poisson_sf(kk + 1, lam)
    lo = 0.0
    if k > 0:
        a, b = 0.0, k + 10 * math.sqrt(k) + 10
        for _ in range(80):
            m = (a + b) / 2
            a, b = (m, b) if poisson_sf(k, m) < 0.025 else (a, m)
        lo = (a + b) / 2
    a, b = 0.0, k + 10 * math.sqrt(k + 1) + 20
    for _ in range(80):
        m = (a + b) / 2
        a, b = (m, b) if cdf(k, m) > 0.025 else (a, m)
    return lo, (a + b) / 2


def repeat_counts(flat, n_shuf, rng):
    ids = {}
    word = np.array([ids.setdefault(w, len(ids)) for ws in flat for w in ws], dtype=np.int64)
    page = np.array([i for i, ws in enumerate(flat) for _ in ws], dtype=np.int64)
    same_page = page[1:] == page[:-1]
    obs = int(((word[1:] == word[:-1]) & same_page).sum())
    null = []
    for s in batches(n_shuf):
        idx = np.argsort(page[None, :] + rng.random((s, len(word))), axis=1, kind="stable")
        W = word[idx]
        null.append(((W[:, 1:] == W[:, :-1]) & same_page[None, :]).sum(1))
    return obs, np.concatenate(null), len(word)


def stat_repeats(pages, n_shuf, rng, mark=0.73, half=1.03):
    flat = flat_pages(pages, "B")
    if not flat:
        return {"floor met": False}
    obs, null, n = repeat_counts(flat, n_shuf, rng)
    mean = float(null.mean())
    ratio = obs / mean if mean else float("nan")
    p = poisson_sf(obs, mark * mean)
    lo, hi = poisson_range(obs)
    return {"statistic": "repeats of the word just before (same page) / within-page shuffle mean; claim ratio > 0.73",
            "value": rnd(ratio, 3), "repeats": obs, "words": n, "shuffle mean": rnd(mean, 2),
            "null": summarise(null), "p": p, "p against 1.0 (exploratory, not used)": poisson_sf(obs, mean),
            "95% range": [rnd(lo / mean, 3), rnd(hi / mean, 3)], "direction right": bool(ratio > mark),
            "weak side": bool(hi / mean < half), "floor met": bool(mean >= 15), "floor": "15 repeats expected by chance"}


# ----------------------------------------------------------------------------------------------- P6 / S9: m at line end
# From src/a_check_run.py (count): share of words ending in m that are last in their line.
def m_page_counts(pages, lang):
    rows = []
    for p in pages:
        if p.language != lang:
            continue
        m_all = m_last = 0
        for l in para_lines(p):
            line = gtuples(l.words)
            for i, w in enumerate(line):
                if w[-1] == "m":
                    m_all += 1
                    m_last += i == len(line) - 1
        rows.append((m_all, m_last))
    return np.array(rows, dtype=float).reshape(-1, 2)


def stat_mgap(pages, n_draw, rng, half=0.17, floor=(25, 50)):
    A, B = m_page_counts(pages, "A"), m_page_counts(pages, "B")
    if A[:, 0].sum() == 0 or B[:, 0].sum() == 0:
        return {"floor met": False, "m words A": int(A[:, 0].sum()), "m words B": int(B[:, 0].sum())}
    sa, sb = A[:, 1].sum() / A[:, 0].sum(), B[:, 1].sum() / B[:, 0].sum()
    diff = sb - sa
    ia = rng.integers(0, len(A), size=(n_draw, len(A)))
    ib = rng.integers(0, len(B), size=(n_draw, len(B)))
    with np.errstate(invalid="ignore", divide="ignore"):
        da = A[ia, 1].sum(1) / A[ia, 0].sum(1)
        db = B[ib, 1].sum(1) / B[ib, 0].sum(1)
    d = db - da
    d = d[~np.isnan(d)]
    p = emp_p(d, 0.0, "low")
    lo, hi = float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))
    return {"statistic": "share of m-final words last in their line, B minus A; spread from page re-draws",
            "value": rnd(diff, 3), "B share": rnd(sb, 3), "A share": rnd(sa, 3),
            "m words A": int(A[:, 0].sum()), "m words B": int(B[:, 0].sum()), "pages A": len(A), "pages B": len(B),
            "null": summarise(d), "p": p, "95% range": [rnd(lo, 3), rnd(hi, 3)],
            "direction right": bool(diff > 0), "weak side": bool(hi < half),
            "floor met": bool(A[:, 0].sum() >= floor[0] and B[:, 0].sum() >= floor[1]),
            "floor": f"{floor[0]} m words in A and {floor[1]} in B"}


# ----------------------------------------------------------------------------------------------- P7: directly under
# From src/under2_run.py (L, build, pairs gap 1, share measure, null b) for the statistic UNDER2.md settled on: the
# pooled directly-under ratio (A and B, exact and one-sign look-alikes, source one line up, distance under 0.05 of the
# line width) against yardstick (b), words of the line above moved only inside their own third of the line. The
# yardstick's expected count is worked out exactly (a word in slot b lands evenly on the slots of its third), which is
# the value UNDER2's 2,000 random draws estimate.
def under_lines(p):
    out = []
    for l in p.lines:
        if not l.kind or l.kind[0] != "P":
            continue
        ws = gtuples(l.words)
        if ws:
            m = len(ws)
            lens = np.array([len(x) for x in ws], float)
            pos = (np.cumsum(lens) - lens / 2) / lens.sum()
            band = np.array([0 if k < m / 3 else (2 if k >= 2 * m / 3 else 1) for k in range(m)])
            out.append((ws, pos, band))
    return out


def under_page(p):
    lines = under_lines(p)
    O = E = n = 0
    if len(lines) < 2:
        return None
    for k in range(1, len(lines)):
        tw, tpos, _ = lines[k]
        sw, spos, sband = lines[k - 1]
        for a, wa in enumerate(tw):
            if len(wa) < 2:
                continue
            for b, wb in enumerate(sw):
                if len(wb) < 2:
                    continue
                if wa == wb or one_sign(wa, wb):
                    n += 1
                    O += abs(spos[b] - tpos[a]) < UNDER_BIN
                    inband = spos[sband == sband[b]]
                    E += float((np.abs(inband - tpos[a]) < UNDER_BIN).mean())
    return O, E, n


def under_table(pages):
    rows = []
    for p in pages:
        if p.language not in ("A", "B"):
            continue
        r = under_page(p)
        if r is not None:
            rows.append((p.language, *r))
    return rows


def stat_under(pages, n_draw, rng, mark=None):
    mark = UNDER_MARK if mark is None else mark
    rows = under_table(pages)
    if not rows:
        return {"floor met": False}
    lang = np.array([r[0] for r in rows])
    O = np.array([r[1] for r in rows], float)
    E = np.array([r[2] for r in rows], float)
    n = int(sum(r[3] for r in rows))
    R = O.sum() / E.sum() if E.sum() else float("nan")
    draws = []
    groups = [np.flatnonzero(lang == g) for g in ("A", "B") if (lang == g).any()]
    for s in batches(n_draw, 1000):
        Os = np.zeros(s)
        Es = np.zeros(s)
        for g in groups:
            pick = g[rng.integers(0, len(g), size=(s, len(g)))]
            Os += O[pick].sum(1)
            Es += E[pick].sum(1)
        draws.append(Os / Es)
    d = np.concatenate(draws)
    p = emp_p(d, mark, "high")
    lo, hi = float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))
    return {"statistic": "pooled directly-under ratio against the own-third yardstick (b); claim: below the mark",
            "mark": mark, "value": rnd(R), "pairs": n, "zero-bin pairs": int(O.sum()), "expected": rnd(E.sum(), 2),
            "pages": len(rows), "page re-draw standard error": rnd(d.std()), "null": summarise(d), "p": p,
            "95% range": [rnd(lo), rnd(hi)], "direction right": bool(R < mark), "weak side": bool(lo > mark),
            "floor met": bool(n >= 1000), "floor": "1,000 look-alike pairs"}


# ----------------------------------------------------------------------------------------------- P8 / S3: labels
# From src/labelref_run.py (words_of, match through one_edit, section_test, page_test), near matches. The yardstick
# (labels dealt at random among sections, or among pages of the same section) is worked out exactly as the mean over
# the allowed keys, the value labelref_run's random draws estimate.
def kinds_words(p, kinds):
    return [g for l in p.lines if l.kind and l.kind[0] in kinds for g in gtuples(l.words)]


def variants(w, alphabet):
    out = {w}
    for i in range(len(w)):
        out.add(w[:i] + w[i + 1:])
        for s in alphabet:
            out.add(w[:i] + (s,) + w[i + 1:])
    for i in range(len(w) + 1):
        for s in alphabet:
            out.add(w[:i] + (s,) + w[i:])
    return out


class LabelData:
    def __init__(self, pages):
        self.pages = [p for p in pages]
        self.ctx = [set(kinds_words(p, ("P", "C", "R"))) for p in self.pages]
        self.labels = [kinds_words(p, ("L",)) for p in self.pages]
        self.section = [p.section for p in self.pages]
        alphabet = sorted({s for v in self.ctx for w in v for s in w})
        self.U = sorted({w for ls in self.labels for w in ls})
        uid = {w: i for i, w in enumerate(self.U)}
        self.near = np.zeros((len(self.U), len(self.pages)), dtype=bool)
        for i, w in enumerate(self.U):
            var = variants(w, alphabet)
            for q, v in enumerate(self.ctx):
                if v and not var.isdisjoint(v):
                    self.near[i, q] = True
        self.tok = np.zeros((len(self.pages), len(self.U)))
        for q, ls in enumerate(self.labels):
            for w in ls:
                self.tok[q, uid[w]] += 1


def section_rates(D, pick=None):
    """(observed near rate, yardstick rate, label tokens, sections). pick: page indexes (with repeats) to use."""
    qs = list(range(len(D.pages))) if pick is None else list(pick)
    secs = sorted({D.section[q] for q in qs if D.ctx[q]})
    if not secs:
        return float("nan"), float("nan"), 0, 0
    sidx = {s: j for j, s in enumerate(secs)}
    ctx = np.zeros((len(D.U), len(secs)), dtype=bool)
    for q in set(qs):
        if D.ctx[q]:
            ctx[:, sidx[D.section[q]]] |= D.near[:, q]
    mean_s = ctx.mean(1)
    obs = null = ntok = 0.0
    sec_with_labels = set()
    for q in qs:
        if D.section[q] not in sidx:
            continue
        t = D.tok[q]
        if t.sum() == 0:
            continue
        sec_with_labels.add(D.section[q])
        obs += float(t @ ctx[:, sidx[D.section[q]]])
        null += float(t @ mean_s)
        ntok += float(t.sum())
    if ntok == 0:
        return float("nan"), float("nan"), 0, 0
    return obs / ntok, null / ntok, int(ntok), len(sec_with_labels)


def stat_labels(pages, n_draw, rng, mark=LABEL_MARK, D=None):
    D = LabelData(pages) if D is None else D
    o, nmean, ntok, nsec = section_rates(D)
    if ntok == 0:
        return {"floor met": False, "label tokens": 0}
    R = o / nmean if nmean else float("nan")
    by_sec = defaultdict(list)
    for q, s in enumerate(D.section):
        by_sec[s].append(q)
    d = []
    for _ in range(n_draw):
        pick = [g[i] for g in by_sec.values() for i in rng.integers(0, len(g), size=len(g))]
        oo, nn, _t, _s = section_rates(D, pick)
        if nn and not math.isnan(nn):
            d.append(oo / nn)
    d = np.array(d)
    p = emp_p(d, mark, "high")
    lo, hi = float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))
    return {"statistic": "near-match rate of labels in their own section's other writing / rate with labels dealt "
                         "at random among sections; claim: below the mark", "mark": mark,
            "value": rnd(R, 3), "observed rate": rnd(o), "yardstick rate": rnd(nmean), "label tokens": ntok,
            "sections with labels": nsec, "null": summarise(d), "p": p, "95% range": [rnd(lo, 3), rnd(hi, 3)],
            "direction right": bool(R < mark), "weak side": bool(lo > mark),
            "floor met": bool(ntok >= 150 and nsec >= 3), "floor": "150 label words in at least 3 sections"}


def stat_label_page(pages, n_draw, rng, D=None):
    D = LabelData(pages) if D is None else D
    has = [q for q in range(len(D.pages)) if D.ctx[q]]
    by_sec = defaultdict(list)
    for q in has:
        by_sec[D.section[q]].append(q)
    toks, keys = [], []
    for q in has:
        for u in np.flatnonzero(D.tok[q]):
            toks += [u] * int(D.tok[q, u])
            keys += [q] * int(D.tok[q, u])
    if not toks:
        return {"label tokens": 0}
    toks, keys = np.array(toks), np.array(keys)
    obs = float(D.near[toks, keys].mean())
    allowed = [np.array(by_sec[D.section[q]]) for q in keys]
    exp = float(np.mean([D.near[u, a].mean() for u, a in zip(toks, allowed)]))
    null = []
    for _ in range(n_draw):
        pick = np.array([a[rng.integers(0, len(a))] for a in allowed])
        null.append(D.near[toks, pick].mean())
    null = np.array(null)
    return {"label tokens": int(len(toks)), "observed near rate": rnd(obs), "yardstick rate": rnd(exp),
            "ratio": rnd(obs / exp, 3) if exp else None, "z": rnd((obs - null.mean()) / null.std(), 2)
            if null.std() > 0 else None, "p (high)": emp_p(null, obs, "high")}


# ----------------------------------------------------------------------------------------------- secondary helpers
def stat_qokedy(pages, n_shuf, rng, word="qokedy"):
    """S1, from src/altlines_common.py (from_pages, present, lag_stats M2 and C, run_stats with page strata)."""
    words, page, para = [], [], []
    pc = 0
    for gi, p in enumerate([p for p in pages if p.section == "balneological"]):
        first = True
        for l in para_lines(p):
            if l.starts_paragraph and not first:
                pc += 1
            first = False
            words.append(l.words)
            page.append(gi)
            para.append(pc)
        pc += 1
    if len(words) < 10:
        return {"lines": len(words), "note": "too few bathing lines"}
    page, para = np.array(page), np.array(para)
    x = np.array([float(word in ws) for ws in words])
    pairs = {}
    for k in (1, 2, 3):
        a = np.arange(len(x) - k)
        b = a + k
        ok = para[a] == para[b]
        pairs[k] = (a[ok], b[ok])
    a2, b2 = pairs[2]
    here = x[a2] == 1
    cond = {"two below if here": rnd(x[b2][here].mean()) if here.any() else None,
            "two below if not": rnd(x[b2][~here].mean()) if (~here).any() else None}
    if x.std() == 0:
        return {"lines": len(x), "lines with the word": int(x.sum()), **cond}
    z = (x - x.mean()) / x.std()

    def M(V, ab):
        return (V[:, ab[0]] * V[:, ab[1]]).mean(1) if len(ab[0]) else np.full(V.shape[0], np.nan)

    def C(V):
        return M(V, pairs[2]) - (M(V, pairs[1]) + M(V, pairs[3])) / 2
    obs2, obsc = float(M(z[None, :], pairs[2])[0]), float(C(z[None, :])[0])
    n2, nc = [], []
    slots = np.argsort(page, kind="stable")
    for s in batches(n_shuf):
        idx = group_perms(page, rng, s)
        V = np.empty((s, len(z)))
        V[:, slots] = z[idx]
        n2.append(M(V, pairs[2]))
        nc.append(C(V))
    n2, nc = np.concatenate(n2), np.concatenate(nc)
    return {"lines": len(x), "lines with the word": int(x.sum()), **cond,
            "gap 2 p (high)": emp_p(n2, obs2, "high"), "alternation p (high)": emp_p(nc, obsc, "high")}


def stat_linebreak(pages, rng, subs=200, s_sub=100, s_cross=1000):
    """S2, from src/linebreak_matched.py (word layer): I(word; next first sign) - I(last sign; next first sign), above
    its own shuffle (next first sign shuffled inside last-sign x page groups), across line breaks against within-line
    pairs cut to the same number."""
    within, cross = [], []
    for p in pages:
        if p.language != "B":
            continue
        lines = [gtuples(l.words) for l in para_lines(p)]
        lines = [l for l in lines if l]
        for line in lines:
            within += [(line[i], line[i + 1], p.name) for i in range(len(line) - 1)]
        cross += [(lines[i][-1], lines[i + 1][0], p.name) for i in range(len(lines) - 1)]
    if len(cross) < 30:
        return {"cross pairs": len(cross)}
    wid, sid, pid = {}, {}, {}

    def enc(rows):
        w = np.array([wid.setdefault(r[0], len(wid)) for r in rows])
        l1 = np.array([sid.setdefault(r[0][-1], len(sid)) for r in rows])
        f = np.array([sid.setdefault(r[1][0], len(sid)) for r in rows])
        pg = np.array([pid.setdefault(r[2], len(pid)) for r in rows])
        return w, l1, f, pg
    W, C = enc(within), enc(cross)
    K = len(sid)

    def mi(a, f, ka):
        return mi_codes(a, f, ka, K)

    def above(w, l1, f, pg, shuffles):
        kw = int(w.max()) + 1
        obs = mi(w, f, kw) - mi(l1, f, K)
        g = gid(l1, pg)
        slots = np.argsort(g, kind="stable")
        null = []
        for _ in range(shuffles):
            idx = np.argsort(g + rng.random(len(g)), kind="stable")
            ff = np.empty_like(f)
            ff[slots] = f[idx]
            null.append(mi(w, ff, kw) - mi(l1, ff, K))
        null = np.array(null)
        return obs - null.mean()
    c_val = above(*C, s_cross)
    n = len(cross)
    vals = []
    for _ in range(subs):
        pick = rng.choice(len(within), size=n, replace=False)
        vals.append(above(*(arr[pick] for arr in W), s_sub))
    vals = np.sort(np.array(vals))
    mean = float(vals.mean())
    return {"cross pairs": n, "within pairs": len(within), "cross above shuffle": rnd(c_val),
            "within at the same size, mean": rnd(mean), "ratio cross / within": rnd(c_val / mean, 3) if mean else None,
            "share of within draws at or below cross": rnd(float((vals <= c_val).mean()), 3)}


GALLOWS = {"t", "k", "p", "f", "cth", "ckh", "cph", "cfh"}


def stat_openers(pages, rng, draws=200):
    """S4, from src/opener_run.py (collect, run_hand): paragraph openers starting with a tall sign; residue after
    taking off the first sign found elsewhere, against random words of the same length."""
    out = {}
    for lang in ("B", "A"):
        corpus, openers = [], []
        for p in pages:
            ws_page, op_page = [], []
            for l in para_lines(p):
                if (l.language or p.language) != lang:
                    continue
                ws_page += l.words
                if l.starts_paragraph:
                    op_page.append(l.words[0])
            if op_page:
                corpus += ws_page
                openers += op_page
        if not openers:
            out[lang] = {"openers": 0}
            continue
        types = set(corpus)
        g0 = lambda w: glyphs(w)
        tall = sum(1 for w in openers if g0(w) and g0(w)[0] in GALLOWS) / len(openers)
        strip = lambda w: "".join(glyphs(w)[1:]) if len(glyphs(w)) > 1 else ""
        att = sum(1 for w in openers if strip(w) and strip(w) in types) / len(openers)
        bylen = defaultdict(list)
        for w in corpus:
            bylen[len(glyphs(w))].append(w)
        m = []
        for _ in range(draws):
            picks = [bylen[len(glyphs(w))][rng.integers(0, len(bylen[len(glyphs(w))]))] for w in openers]
            m.append(sum(1 for w in picks if strip(w) and strip(w) in types) / len(openers))
        out[lang] = {"openers": len(openers), "start with a tall sign": rnd(tall, 3),
                     "residue found elsewhere": rnd(att, 3), "same for random words of the same length": rnd(np.mean(m), 3)}
    return out


PTYPE = {"p", "f", "cph", "cfh"}
TKTYPE = {"t", "k", "cth", "ckh"}


def stat_firstline(pages):
    """S5, from src/swap_run.py (page_data, tall signs per word): first lines of paragraphs against other lines, the
    first word of every line left out."""
    out = {}
    for lang in ("B", "A"):
        c = {"first": [0, 0, 0], "body": [0, 0, 0]}
        for p in pages:
            if p.language != lang:
                continue
            first, body = [], []
            for l in p.lines:
                if l.kind[:1] != "P" or len(l.words) < 2:
                    continue
                ws = gtuples(l.words[1:])
                (first if l.starts_paragraph else body).extend(ws)
            if first and body:
                for where, ws in (("first", first), ("body", body)):
                    for w in ws:
                        c[where][0] += 1
                        c[where][1] += sum(g in PTYPE for g in w)
                        c[where][2] += sum(g in TKTYPE for g in w)
        out[lang] = {f"{where}: {k}": (rnd(c[where][i] / c[where][0]) if c[where][0] else None)
                     for where in ("first", "body") for i, k in ((1, "p-type per word"), (2, "t/k-type per word"))}
    return out


def stat_nearcopy(pages, n_shuf, rng, back=3, min_len=2):
    """S7, from src/nearcopy_run.py (scan, shuffled_hits): words with a one-sign twin (not the same word) within the
    three lines above, against the page's words shuffled into the same line slots."""
    out = {}
    for lang in ("B", "A"):
        obs = den = 0
        null = np.zeros(n_shuf)
        for p in pages:
            if p.language != lang:
                continue
            lines = [gtuples(l.words) for l in para_lines(p)]
            lines = [l for l in lines if l]
            if len(lines) < 2:
                continue
            flat = [w for l in lines for w in l]
            lineof = np.array([i for i, l in enumerate(lines) for _ in l])
            vocab = sorted(set(flat))
            vid = {w: i for i, w in enumerate(vocab)}
            ids = np.array([vid[w] for w in flat])
            longw = np.array([len(w) >= min_len for w in vocab])
            near = np.zeros((len(vocab), len(vocab)), dtype=bool)
            for i, a in enumerate(vocab):
                for j in range(i + 1, len(vocab)):
                    if one_sign(a, vocab[j]):
                        near[i, j] = near[j, i] = True
            near &= longw[:, None] & longw[None, :]
            d = lineof[:, None] - lineof[None, :]
            reach = (d >= 1) & (d <= back)
            has_above = reach.any(1)

            def hits(idv):
                return int((near[idv[:, None], idv[None, :]] & reach).any(1)[longw[idv] & has_above].sum())
            den += int((longw[ids] & has_above).sum())
            obs += hits(ids)
            for t in range(n_shuf):
                # words shuffled across the page's slots; the slot structure (reach) stays
                null[t] += hits(ids[rng.permutation(len(ids))])
        out[lang] = {"words in reach": den, "near twins": obs, "rate": rnd(obs / den) if den else None,
                     "ratio": rnd(obs / null.mean(), 3) if null.mean() else None,
                     "z": rnd((obs - null.mean()) / null.std(), 2) if null.std() > 0 else None,
                     "p (high)": emp_p(null, obs, "high")}
    return out


def stat_m3(pages, seed):
    """S8: M3 for A and for B, and A as a share of B."""
    out = {}
    for lang in ("A", "B"):
        P = [p for p in pages if p.language == lang and para_lines(p)]
        if len(P) < 2:
            out[lang] = None
            continue
        out[lang] = rnd(TieText(P).m3_m4(seed)[0])
    if out.get("A") is not None and out.get("B"):
        out["A / B"] = rnd(out["A"] / out["B"], 3)
    return out


def stat_together(pages, lang, names, n_shuf, rng):
    """S6 and S10: do stems on a page lean together (pagetail_run.together)?"""
    out = {}
    for name in names:
        res, _z, _zs = switch_test(pages, lang, name, n_shuf, rng)
        out[name] = {k: res.get(k) for k in ("tokens", "pages used", "stems move together (r)", "cells", "together z",
                                             "together p (high)")}
    return out


def stat_mgap_herbal(pages, n_draw, rng):
    """S9: the m line-end gap (claim 6) inside the herbal section only, no floor, no mark."""
    herb = [p for p in pages if p.section == "herbal"]
    r = stat_mgap(herb, n_draw, rng, floor=(0, 0))
    return {k: r.get(k) for k in ("value", "B share", "A share", "m words A", "m words B", "95% range", "p")}


# ----------------------------------------------------------------------------------------------- the claims
TITLES = {
    "P1": "sh early, t late in the line (Currier B)",
    "P2": "the tie is cut at the line end (Currier B)",
    "P3": "a line avoids the first sign of the line above (A and B pooled)",
    "P4": "Currier B pages have spelling settings",
    "P5": "Currier B repeats the word just before more than real prose (above 0.73 of chance)",
    "P6": "m-final words end their line more often in B than in A",
    "P7": "near copies do not sit directly under their source (ratio against own third below the mark)",
    "P8": "labels do not name their section (ratio below 1.10)",
    "S1": "qokedy two lines down (bathing pages)",
    "S2": "word-level tie across the line break (Currier B)",
    "S3": "label words on their own page",
    "S4": "paragraph openers: tall sign and residue",
    "S5": "first-line p: tall signs per word, first lines against other lines",
    "S6": "no page ending setting in Currier A (-ain/-aiin together)",
    "S7": "near copies from the three lines above, B and A",
    "S8": "the tie in A against B (M3)",
    "S9": "the m gap inside the herbal section",
    "S10": "stems on a B page lean together",
    "S11": "sh early, t late in Currier A",
    "S12": "claim 7 moved here: near copies directly under their source (ratio against own third; mark 1.13 kept "
           "only as a reference)",
}


def rng_for(cid):
    return np.random.default_rng(SEED + 1000 * SEEDS[cid])


def run_primary(cid, pages, cache=None):
    n = SHUFFLES
    if cid == "P1":
        return stat_place(pages, "B", n, rng_for(cid))
    if cid == "P2":
        return stat_tie(pages, SEEDS["P2"])
    if cid == "P3":
        return stat_linestarts(pages, n, rng_for(cid))
    if cid == "P4":
        return stat_pagetail(pages, n, rng_for(cid))
    if cid == "P5":
        return stat_repeats(pages, n, rng_for(cid))
    if cid == "P6":
        return stat_mgap(pages, n, rng_for(cid))
    if cid == "P7":
        return stat_under(pages, n, rng_for(cid))
    if cid == "P8":
        return stat_labels(pages, n, rng_for(cid), D=(cache or {}).get("labels"))
    raise ValueError(cid)


def run_secondary(cid, pages, cache=None):
    n = SEC_SHUFFLES
    r = rng_for(cid)
    if cid == "S1":
        return stat_qokedy(pages, n, r)
    if cid == "S2":
        return stat_linebreak(pages, r)
    if cid == "S3":
        return stat_label_page(pages, n, r, D=(cache or {}).get("labels"))
    if cid == "S4":
        return stat_openers(pages, r)
    if cid == "S5":
        return stat_firstline(pages)
    if cid == "S6":
        return stat_together(pages, "A", ["-ain / -aiin"], n, r)
    if cid == "S7":
        return stat_nearcopy(pages, 200, r)
    if cid == "S8":
        return stat_m3(pages, SEEDS["S8"])
    if cid == "S9":
        return stat_mgap_herbal(pages, n, r)
    if cid == "S10":
        return stat_together(pages, "B", list(SWITCHES), n, r)
    if cid == "S11":
        res = stat_place(pages, "A", n, r, half=(-0.055, 0.05))
        return {k: res.get(k) for k in ("value", "parts", "p")}
    if cid == "S12":                         # claim 7 as an exploratory number, if it leaves the primary list
        return strip_null(run_primary("P7", pages, cache))
    if cid == "S13":                         # claim 8 as an exploratory number, if it leaves the primary list
        return strip_null(run_primary("P8", pages, cache))
    raise ValueError(cid)


def strip_null(r):
    return {k: v for k, v in r.items() if k not in ("direction right", "weak side")}


MARK_CLAIMS = {"P2", "P7", "P8"}   # claims judged against a fixed mark: "not confirmed" only by the 95% range


def verdict(r, p_holm, cid=None):
    if not r.get("floor met"):
        return "cannot tell"
    if r.get("direction right") and p_holm <= ALPHA:
        return "confirmed"
    if r.get("weak side") or (cid not in MARK_CLAIMS and not r.get("direction right")):
        return "not confirmed"
    return "cannot tell"


def decide(results, primary=None):
    """Holm across the primary claims, then the verdicts. A claim below its floor enters Holm with p = 1."""
    primary = PRIMARY if primary is None else primary
    ps = [results[c]["p"] if results[c].get("floor met") and results[c].get("p") is not None else 1.0 for c in primary]
    adj = holm(ps)
    table = []
    for c, p, a in zip(primary, ps, adj):
        v = verdict(results[c], a, c)
        table.append({"claim": c, "title": TITLES[c], "p": p, "p Holm": a, "verdict": v})
    return table


def describe_pages(pages):
    out = []
    for p in pages:
        out.append({"page": p.name, "leaf": p.leaf, "section": p.section, "language": p.language, "hand": p.hand,
                    "paragraph words": sum(len(l.words) for l in para_lines(p)),
                    "label words": sum(len(l.words) for l in p.lines if l.kind and l.kind[0] == "L")})
    return out


def run_all(pages, secondary=True, primary=None, null_pages=None):
    """Every primary (and the secondary list) on one set. null_pages: {claim: pages} to use instead, per claim."""
    primary = PRIMARY if primary is None else primary
    cache = {"labels": LabelData(pages)}
    res = {}
    for c in primary:
        pg = (null_pages or {}).get(c, pages)
        cc = cache if pg is pages else None
        res[c] = run_primary(c, pg, cc)
    table = decide(res, primary)
    for row in table:                                   # each claim carries its own Holm p and verdict too
        res[row["claim"]]["title"] = row["title"]
        res[row["claim"]]["p Holm"] = row["p Holm"]
        res[row["claim"]]["verdict"] = row["verdict"]
    out = {"primary": res, "holm": table}
    if secondary:
        out["secondary"] = {c: run_secondary(c, pages, cache) for c in SECONDARY}
    return out


def jsonable(x):
    if isinstance(x, dict):
        return {k: jsonable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [jsonable(v) for v in x]
    if isinstance(x, (np.floating, float)):
        return None if math.isnan(float(x)) else float(x)
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, np.bool_):
        return bool(x)
    if isinstance(x, np.ndarray):
        return jsonable(x.tolist())
    return x


# ----------------------------------------------------------------------------------------------- reproduction
def reproduce():
    """The published open-page numbers, recomputed by this file on the same open pages."""
    pages = load()                                            # open pages only
    split = json.loads((ROOT / "data/tie_split.json").read_text(encoding="utf-8"))
    first = [p for p in pages if p.leaf in set(split["explore"])]
    got = {}
    rng = np.random.default_rng(SEED)
    pl = stat_place(pages, "B", 1000, rng)
    got["P1 r ch/sh, all open B"] = pl["parts"]["ch / sh"]["r seen"]
    got["P1 r k/t, all open B"] = pl["parts"]["k / t"]["r seen"]
    got["P1 z ch/sh, all open B"] = pl["parts"]["ch / sh"]["z"]
    got["P1 z k/t, all open B"] = pl["parts"]["k / t"]["z"]
    B = [p for p in pages if p.language == "B" and para_lines(p)]
    m3, m4, _ = TieText(B).m3_m4(1)
    got["P2 M3, all open B"], got["P2 M4, all open B"] = rnd(m3, 5), rnd(m4, 5)
    for lang in ("A", "B"):
        got[f"P3 ratio, all open {lang}"] = stat_linestarts(pages, 200, rng, langs=(lang,))["value"]
    pooled = stat_linestarts(pages, 200, rng)
    for name in SWITCHES:
        out, z, _ = switch_test(pages, "B", name, 1000, rng)
        got[f"P4 page-rate sd {name.replace(' / ', '/')}, all open B"] = out["spread of page rates (sd)"]
        got[f"P4 spread z {name.replace(' / ', '/')}"] = out["spread z"]
    rp = stat_repeats(first, 1000, rng)
    got["P5 repeats, first-half B"], got["P5 ratio, first-half B"] = rp["repeats"], rp["value"]
    mg = stat_mgap(pages, 1000, rng)
    got["P6 m last share B, all open"], got["P6 m last share A, all open"] = mg["B share"], mg["A share"]
    u1 = stat_under(first, 2000, rng)
    got["P7 zero-bin pairs, first-half pooled"] = u1["zero-bin pairs"]
    got["P7 ratio against own third, first-half pooled"] = u1["value"]
    D = LabelData(pages)
    lb = stat_labels(pages, 200, rng, D=D)
    got["P8 near rate own section, all open"], got["P8 ratio, all open"] = lb["observed rate"], lb["value"]
    bath_first = [p for p in first if p.section == "balneological"]
    q = stat_qokedy(bath_first, 2000, rng)
    got["S1 qokedy two below if here, first-half bathing"] = q["two below if here"]
    got["S1 qokedy two below if not, first-half bathing"] = q["two below if not"]
    lbk = stat_linebreak(pages, rng)
    got["S2 word layer cross / matched within, all open B"] = lbk["ratio cross / within"]
    lp = stat_label_page(pages, 2000, rng, D=D)
    got["S3 page near rate, all open"], got["S3 page ratio, all open"] = lp["observed near rate"], lp["ratio"]
    op = stat_openers(pages, rng)
    got["S4 openers start with a tall sign, B"] = op["B"]["start with a tall sign"]
    got["S4 openers start with a tall sign, A"] = op["A"]["start with a tall sign"]
    fl = stat_firstline(pages)
    got["S5 p-type signs per word, first lines B"] = fl["B"]["first: p-type per word"]
    got["S5 p-type signs per word, body lines B"] = fl["B"]["body: p-type per word"]
    got["S6 -ain/-aiin together r, A"] = stat_together(pages, "A", ["-ain / -aiin"], 1000, rng)["-ain / -aiin"][
        "stems move together (r)"]
    nc = stat_nearcopy(pages, 50, rng)
    got["S7 near-copy ratio B"], got["S7 near-copy ratio A"] = nc["B"]["ratio"], nc["A"]["ratio"]
    got["S8 M3, all open A"] = stat_m3(pages, 1)["A"]
    tg = stat_together(pages, "B", ["-ain / -aiin", "ch / sh"], 1000, rng)
    got["S10 together r -ain/-aiin, B"] = tg["-ain / -aiin"]["stems move together (r)"]
    got["S10 together r ch/sh, B"] = tg["ch / sh"]["stems move together (r)"]
    pa = stat_place(pages, "A", 1000, rng)
    got["S11 r ch/sh, all open A"] = pa["parts"]["ch / sh"]["r seen"]
    got["S11 r k/t, all open A"] = pa["parts"]["k / t"]["r seen"]
    table = []
    for k, (pub, src) in PUBLISHED.items():
        new = got.get(k)
        table.append({"number": k, "published": pub, "new code": rnd(new, 5), "source": src,
                      "difference": rnd(new - pub, 5) if new is not None else None})
    # the open-page basis of claim 7's mark: all open pages, A and B
    u_all = stat_under(pages, SHUFFLES, np.random.default_rng(SEED + 7))
    extra = {"P3 pooled A and B, all open": pooled["value"],
             "P7 all open pages": {k: u_all[k] for k in ("value", "pairs", "zero-bin pairs", "expected",
                                                         "page re-draw standard error", "95% range")},
             "P7 mark from the open pages: value + 1.96 x standard error":
                 rnd(u_all["value"] + 1.96 * u_all["page re-draw standard error"]),
             "S9 herbal only, all open": stat_mgap_herbal(pages, 1000, rng),
             "P8 label tokens, all open": lb["label tokens"]}
    return table, extra


# ----------------------------------------------------------------------------------------------- the real run
def access_log_lines():
    log = ROOT / "logs/heldback_access.log"
    return len(log.read_text(encoding="utf-8").splitlines()) if log.exists() else 0


def real_guards(args, me):
    problems = []
    if not args.open_heldback_once:
        problems.append("the flag --open-heldback-once was not given")
    if not GO.exists():
        problems.append("results/heldback_go.txt does not exist")
    if problems:                                  # stop here: no other file is even read
        return problems
    if STARTED.exists() or REAL_OUT.exists():
        problems.append("a real run was already started (results/heldback_run_started.txt or heldback_results.json)")
    if not PLAN.exists() or me not in PLAN.read_text(encoding="utf-8"):
        problems.append("this file's SHA-256 is not written in HELDBACK-PLAN.md")
    if sha256(HOLDOUT) != HOLDOUT_SHA:
        problems.append("data/holdout.json differs from the frozen checksum")
    if sha256(ZL) != ZL_SHA:
        problems.append("the transliteration file differs from the frozen checksum")
    if access_log_lines() != SETUP_LOG_LINES:
        problems.append("logs/heldback_access.log does not have exactly the 7 setup lines")
    if not RESERVE_FILE.exists():
        problems.append("results/heldback_reserve.json is missing")
    return problems


def real_run(args):
    me = sha256(__file__)
    problems = real_guards(args, me)
    if problems:
        raise SystemExit("refused, nothing loaded:\n- " + "\n- ".join(problems))
    start = now()
    STARTED.write_text(f"start {start}\nscript sha256 {me}\n", encoding="utf-8", newline="\n")
    reserve = set(json.loads(RESERVE_FILE.read_text(encoding="utf-8"))["reserve leaves"])
    pages = load(which="heldback", reason=REAL_REASON.format(sha=me))
    pages = [p for p in pages if p.leaf not in reserve]       # reserve leaves dropped before any statistic
    body = run_all(pages)
    out = {"what": "HELDBACK-PLAN.md one-time run on the 21 opened held-back leaves", "mode": "real",
           "start time": start, "end time": now(), "script sha256": me, "plan sha256": sha256(PLAN),
           "holdout sha256": sha256(HOLDOUT), "transliteration sha256": sha256(ZL),
           "reserve leaves (dropped before any statistic)": sorted(reserve), "settings": settings(),
           "pages": describe_pages(pages), **body}
    REAL_OUT.write_text(json.dumps(jsonable(out), indent=1) + "\n", encoding="utf-8", newline="\n")
    print("done")


def settings():
    return {"alpha": ALPHA, "shuffles": SHUFFLES, "secondary shuffles": SEC_SHUFFLES, "seed": SEED, "seeds": SEEDS,
            "primary": PRIMARY, "secondary": SECONDARY, "claim 7 mark": UNDER_MARK, "claim 8 mark": LABEL_MARK,
            "verdict rules": RULES}


# ----------------------------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", choices=("open", "fake", "real"), required=True)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--open-heldback-once", action="store_true")
    args = ap.parse_args()
    if args.set == "real":
        try:
            real_run(args)
        except SystemExit:
            raise
        except Exception as e:                                # no data in the message
            tb = traceback.extract_tb(e.__traceback__)[-1]
            print(f"error {type(e).__name__} at line {tb.lineno}")
            raise SystemExit(1)
        return
    if args.set == "open":
        start = now()
        table, extra = reproduce()
        out = {"what": "published open-page numbers against this file's code on the same open pages",
               "start time": start, "end time": now(), "script sha256": sha256(__file__), "table": table,
               "extra": extra}
        (RESULTS / "heldback_repro.json").write_text(json.dumps(jsonable(out), indent=1) + "\n", encoding="utf-8")
        for r in table:
            print(f"{r['number']:<55} published {r['published']!s:>9}   new {r['new code']!s:>9}")
        print(json.dumps(jsonable(extra), indent=1))
        return
    import heldback_fake as hf                                # fake sets are drawn from open pages only
    pages = hf.fake_set(args.seed)
    start = now()
    body = run_all(pages)
    out = {"what": "fake held-back set drawn from OPEN pages", "mode": "fake", "seed": args.seed,
           "start time": start, "end time": now(), "script sha256": sha256(__file__), "settings": settings(),
           "pages": describe_pages(pages), **body}
    path = RESULTS / f"heldback_fake_{args.seed}.json"
    path.write_text(json.dumps(jsonable(out), indent=1) + "\n", encoding="utf-8")
    for row in out["holm"]:
        print(row["claim"], f"{row['p']:.5f}", f"{row['p Holm']:.5f}", row["verdict"])


if __name__ == "__main__":
    main()
