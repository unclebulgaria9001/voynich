"""ENDSHAPE: the measures. Was the text fixed before it was written (a copyist), or shaped on the page?

A "book" here is a list of pages; a page is a list of paragraphs in reading order; a paragraph is a list of
lines; a line is a list of word widths (in signs, a space counting as one sign, as in src/paraend_core.py).

The question. The manuscript's paragraphs rarely end on a one-word line AND rarely end on a full line
(PARAEND-RESULT.md). A copyist cannot change how many words a paragraph has. To move where it ends, a copyist can
only pack the lines tighter or looser (or abbreviate, which in sign units is the same thing: more words in the
same room). A writer who shapes the text can just stop, or add or drop a word, without touching the lines above.

Measures (each computed the same way on made-up books and, once, on the manuscript):

  M1  length gradient. A copyist steering by packing has little room in a short paragraph and much room in a
      long one, so bad endings (one word, or full) should be rarer, relative to a free pour, in long paragraphs
      than in short ones. G = (bad / expected bad) in short paragraphs (3-4 lines) minus the same in long ones
      (6 or more lines). Also G1 (one-word endings only) and G3 (full endings only), reported.
  M2  packing link. If a copyist loosened a paragraph to push words down onto a too-short last line, or
      tightened it to pull words up off a too-full one, then how tight the paragraph's lines are (against the
      other paragraphs on the same page) is tied to where its last line ends. P = rank correlation between
      tightness T = log(median body width / median body width of the page's other paragraphs) and the last
      line's fill (last width / median body width), minus the same correlation in free pours of the same book.
  M3  late packing link. The same, for a copyist who only adjusts the last lines before the end:
      rank correlation between the second-last line's excess D = log(second-last width / median of the lines
      before it) and the last line's fill, minus the free-pour value.
  Reported only: P_pagefill (fill measured against the page's typical width), P_words (tightness in words per
      line), Q_low (tightness of the lowest third of fills minus the middle third).
  M4  unmarked endings (reported, see the plan): full-ending ratio in short minus long paragraphs (G3). A
      transcriber who misses breaks after full last lines makes long paragraphs out of short ones, whose ends are
      ordinary, so the full-ending shortage is smaller in long paragraphs (G3 below zero). A steering copyist
      gives the opposite sign.

Expected values come from free pours: the book's own non-final word widths poured into the same paragraphs
(each keeps its line count; each line's room is what is written on it plus part of one more word; the last line
gets the room of the line above and a length drawn evenly between nothing and that room) - exactly
src/paraend_sim.py pour_cond, the method of PARAEND-PLAN.md.
"""
import math
import random
import statistics as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paraend_core import SP, Stream, line_width  # noqa: E402
from paraend_sim import pour_cond  # noqa: E402

FULL = 0.9            # a last line at least this share of the paragraph's middle body width is "full"
SHORT_BAND = (3, 4)   # line counts of a "short" paragraph
LONG_FROM = 6         # line count from which a paragraph is "long"


# ---------------------------------------------------------------- one paragraph

def ending(lines):
    """(words on the last line, fill). fill = last line width / median width of the other lines."""
    body = [line_width(l) for l in lines[:-1]]
    med = st.median(body) if body else 0.0
    return len(lines[-1]), (line_width(lines[-1]) / med if med else 0.0)


def is_bad(k, fill):
    return k == 1 or fill >= FULL


def band(n):
    if SHORT_BAND[0] <= n <= SHORT_BAND[1]:
        return "short"
    if n >= LONG_FROM:
        return "long"
    return "middle"


# ---------------------------------------------------------------- statistics

def ranks(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        for t in range(i, j + 1):
            r[order[t]] = (i + j) / 2.0
        i = j + 1
    return r


def spearman(xs, ys):
    if len(xs) < 5:
        return 0.0
    a, b = ranks(xs), ranks(ys)
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    den = math.sqrt(sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))
    return num / den if den else 0.0


def raw(book):
    """Counts and correlations of one book (made-up or real). Paragraphs of 3+ lines are measured; paragraphs
    of 2+ lines help make the page norm."""
    n = {"short": 0, "middle": 0, "long": 0}
    bad = {"short": 0, "middle": 0, "long": 0}
    one = {"short": 0, "middle": 0, "long": 0}
    full = {"short": 0, "middle": 0, "long": 0}
    two = 0
    T, F, D, F3, FP, TW = [], [], [], [], [], []
    for page in book:
        meds = [st.median([line_width(l) for l in P[:-1]]) if len(P) >= 2 else None for P in page]
        wmeds = [st.median([len(l) for l in P[:-1]]) if len(P) >= 2 else None for P in page]
        for i, P in enumerate(page):
            if len(P) < 3:
                continue
            k, fill = ending(P)
            b = band(len(P))
            n[b] += 1
            bad[b] += is_bad(k, fill)
            one[b] += k == 1
            full[b] += fill >= FULL
            two += k == 2
            others = [m for j, m in enumerate(meds) if j != i and m]
            if others and meds[i]:
                ref = st.median(others)
                T.append(math.log(meds[i] / ref))
                F.append(fill)
                FP.append(line_width(P[-1]) / ref)
                wo = [m for j, m in enumerate(wmeds) if j != i and m]
                TW.append(math.log(wmeds[i] / st.median(wo)))
            w = [line_width(l) for l in P]
            ref = st.median(w[:-2])
            if ref:
                D.append(math.log(max(w[-2], 1e-3) / ref))
                F3.append(fill)
    N = sum(n.values())
    return {"n": n, "bad": bad, "one": one, "full": full, "N": N,
            "share_one": sum(one.values()) / N, "share_two": two / N, "share_full": sum(full.values()) / N,
            "rho_pack": spearman(T, F), "rho_late": spearman(D, F3), "n_pack": len(T),
            "rho_pack_pagefill": spearman(T, FP), "rho_pack_words": spearman(TW, F),
            "low_contrast": low_contrast(T, F)}


def low_contrast(T, F):
    """Mean tightness of the paragraphs whose last line is in the lowest third of fills, minus that of the
    middle third (a repacking copyist who rescues too-short endings loosens them, and they land low)."""
    if len(T) < 9:
        return 0.0
    order = sorted(range(len(F)), key=lambda i: F[i])
    a, b = len(order) // 3, 2 * len(order) // 3
    low = [T[i] for i in order[:a]]
    mid = [T[i] for i in order[a:b]]
    return st.mean(low) - st.mean(mid)


def free_book(book, rng, words=None):
    """One free pour of a book's own non-final words into the same paragraphs (pour_cond)."""
    if words is None:
        words = [w for page in book for P in page for l in P[:-1] for w in l]
    slot = sum(words) / len(words) + SP
    stream = Stream(words, rng)
    out = []
    for page in book:
        newp = []
        for P in page:
            if len(P) < 2:
                newp.append(P)
                continue
            caps = [line_width(l) + rng.random() * slot for l in P[:-1]]
            caps.append(caps[-1])
            newp.append(pour_cond(caps, len(P), stream, 1.0, rng))
        out.append(newp)
    return out


def expectation(book, reps, seed):
    """Mean counts and correlations over `reps` free pours of the same book."""
    words = [w for page in book for P in page for l in P[:-1] for w in l]
    runs = [raw(free_book(book, random.Random(seed * 7919 + r), words)) for r in range(reps)]
    E = {key: {b: st.mean(r[key][b] for r in runs) for b in ("short", "middle", "long")}
         for key in ("n", "bad", "one", "full")}
    for key in ("share_one", "share_two", "share_full", "rho_pack", "rho_late", "rho_pack_pagefill",
                "rho_pack_words", "low_contrast"):
        E[key] = st.mean(r[key] for r in runs)
        E[key + "_sd"] = st.pstdev([r[key] for r in runs])
    return E


def ratio(obs, exp, key, b):
    """Observed count over expected count in one band (expected rescaled to the observed number of paragraphs,
    since a copyist's packing or a transcriber's merging can move a paragraph between bands)."""
    if not obs["n"][b] or not exp["n"][b]:
        return float("nan")
    e = exp[key][b] / exp["n"][b] * obs["n"][b]
    return obs[key][b] / e if e else float("nan")


def measures(book, reps=20, seed=0):
    """All measures of one book, against its own free pours."""
    o = raw(book)
    e = expectation(book, reps, seed)
    out = {
        "paragraphs": o["N"], "short_n": o["n"]["short"], "long_n": o["n"]["long"],
        "share_one": o["share_one"], "share_two": o["share_two"], "share_full": o["share_full"],
        "exp_share_one": e["share_one"], "exp_share_full": e["share_full"],
        "G": ratio(o, e, "bad", "short") - ratio(o, e, "bad", "long"),
        "G1": ratio(o, e, "one", "short") - ratio(o, e, "one", "long"),
        "G3": ratio(o, e, "full", "short") - ratio(o, e, "full", "long"),
        "bad_ratio_short": ratio(o, e, "bad", "short"), "bad_ratio_long": ratio(o, e, "bad", "long"),
        "P": o["rho_pack"] - e["rho_pack"], "rho_pack": o["rho_pack"], "rho_pack_free": e["rho_pack"],
        "L": o["rho_late"] - e["rho_late"], "rho_late": o["rho_late"], "rho_late_free": e["rho_late"],
        "n_pack": o["n_pack"],
        "P_pagefill": o["rho_pack_pagefill"] - e["rho_pack_pagefill"],
        "P_words": o["rho_pack_words"] - e["rho_pack_words"],
        "Q_low": o["low_contrast"] - e["low_contrast"],
    }
    return out

