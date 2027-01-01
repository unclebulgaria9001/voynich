"""Round 72, widened: every combination of the cutting choices (the grid), keys on all of them in three stages, and luck paid in full
(each twin goes through the whole grid; the book's best over ALL chunkings is compared with each twin's best over all chunkings).
Made-up books and the Borg cipher only. Reads NO manuscript text (round72_chunks' guard is in force).

    python -X utf8 -I src/round72_grid.py count            # how many chunkings the grid gives on a made-up book, after pruning
    python -X utf8 -I src/round72_grid.py time             # the time of each stage on one made-up book
    python -X utf8 -I src/round72_grid.py run SET          # SET: gmark, gjudge, gborg -> work/par/r72/grid/SET/NAME.json.gz
    python -X utf8 -I src/round72_grid.py show             # counts against work/par/r72/GRID-RULE.txt -> work/par/r72/GRID-RESULT.txt

The axes (fixed here before any real use; the plan draft lists them):
  stream axes (a new stream of signs is made, then cut):
    fuse     none / the main session's list (FUSE in round72_chunks; empty for made-up books, so pruned)
    subset   all words / the hardest half, third, quarter by the sign rule / the easiest half / runs of hard words
    order    words in each line as on the page / reversed / neighbouring pairs swapped / every repeating order of 3, 4 or 5 words
             (the orders other than "as on the page" are crossed with subset "all" and first "kept" only: see ORDER_ONLY_WITH_ALL)
    first    kept / the first sign of each line dropped / the first line of each paragraph (page) dropped / both
    style    both / each declared style alone
  cut axes (on each stream):
    spaces   removed / kept / only the ones not forced (2 strengths) / only the wide gaps (3 strengths, when widths are given)
    source   none / after marker sign X, marker kept / after X, dropped / before X / the same for pairs of marker signs /
             before or after each sign of the declared class / least foreseeable points (3) / best-predictability cut (3) /
             fixed length 1, 2, 3 at each offset / single signs
    lines    a line end breaks a unit / lines run on
  Combinations giving the same stream of units are pruned (a fingerprint of the unit stream).
"""
import ctypes
import gzip
import itertools
import json
import math
import random
import sys
import time
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np  # noqa: E402
import round72_chunks as c  # noqa: E402  (its guard against the manuscript's files is installed on import)

P, v, N = c.P, c.v, c.N
OUT = c.OUT / "grid"
SUBSETS = ("all", "hard 1/2", "hard 1/3", "hard 1/4", "easy 1/2", "hard runs")
FIRSTS = ("kept", "line first sign dropped", "first line dropped", "both dropped")
ORDER_ONLY_WITH_ALL = True
STAGE2_NEAR = 0.25              # stage 2 on every chunking whose stage-1 score is within this many bits of the book's best ...
STAGE2_MAX = 120                # ... at most this many (best first) ...
STAGE2_RANDOM = 0.10            # ... and on a random tenth of the rest (at most STAGE2_RANDOM_MAX), so the filter is checked
STAGE2_RANDOM_MAX = 40
STAGE3_TOP = 10
FAST = {"restarts": 1, "iters": 1, "moves": 20000}


def orders():
    o = {"page": None, "reversed": lambda n: list(range(n))[::-1], "pairs swapped": lambda n: block(n, (1, 0))}
    for p in (3, 4, 5):
        for perm in itertools.permutations(range(p)):
            if perm != tuple(range(p)):
                o[f"period {p} {''.join(map(str, perm))}"] = (lambda n, perm=perm: block(n, perm))
    return o


def block(n, perm):
    p, out = len(perm), []
    for s in range(0, n, p):
        out.extend(s + i for i in perm) if s + p <= n else out.extend(range(s, n))
    return out


# ---------------------------------------------------------------- stream axes, applied to a book whose words carry their first sign's place
def tag(book):
    """book with each word replaced by (signs, first place in the original sign order); places follow round72_chunks.Stream's order."""
    i, pages = 0, []
    for lines in book["pages"]:
        pl = []
        for ws in lines:
            ln = []
            for w in ws:
                g = c.signs_of(w)
                ln.append((g, i)); i += len(g)
            pl.append(ln)
        pages.append(pl)
    return pages, i


def hardness(book):
    """for each word (page, line, word): mean bits per sign under the two-signs-back sign table counted on odd pages (the sign rule)."""
    st = c.Stream(book)
    x = c.surprisal(st)
    out, i = {}, 0
    for p, lines in enumerate(book["pages"]):
        for li, ws in enumerate(lines):
            for wi, w in enumerate(ws):
                n = len(c.signs_of(w))
                out[(p, li, wi)] = float(x[i:i + n].mean()) if n else 0.0
                i += n
    c._MEMO.clear()
    return out


def make_stream(book, tagged, hard, subset, order, first, style, ofn):
    """a transformed book (words as sign lists) and the original place of each of its signs, or None if empty."""
    pages_t, _n = tagged
    sty = book.get("style") or "A" * len(book["pages"])
    keep_pages = [p for p in range(len(pages_t)) if style == "both" or sty[p] == style]
    thr = None
    if subset != "all":
        vals = np.array(list(hard.values()))
        q = {"hard 1/2": 0.5, "hard 1/3": 2 / 3, "hard 1/4": 0.75, "easy 1/2": 0.5, "hard runs": 0.5}[subset]
        thr = float(np.quantile(vals, q))
    pages, places, gaps = [], [], []
    g_in = book.get("gaps")
    for p in keep_pages:
        lines, pl_gaps = [], []
        for li, ln in enumerate(pages_t[p]):
            if first in ("first line dropped", "both dropped") and li == 0:
                continue
            idx = list(range(len(ln)))
            if subset != "all":
                h = [hard[(p, li, wi)] for wi in idx]
                if subset == "easy 1/2":
                    idx = [wi for wi in idx if h[wi] < thr]
                elif subset == "hard runs":
                    hot = [x >= thr for x in h]
                    idx = [wi for wi in idx if hot[wi] and ((wi > 0 and hot[wi - 1]) or (wi + 1 < len(idx) and hot[wi + 1]))]
                else:
                    idx = [wi for wi in idx if h[wi] >= thr]
            if ofn is not None:
                o = ofn(len(idx))
                idx = [idx[j] for j in o]
            words = [list(ln[wi][0]) for wi in idx]
            pls = [list(range(ln[wi][1], ln[wi][1] + len(ln[wi][0]))) for wi in idx]
            if first in ("line first sign dropped", "both dropped") and words:
                words[0], pls[0] = words[0][1:], pls[0][1:]
                if not words[0]:
                    words, pls, idx = words[1:], pls[1:], idx[1:]
            if not words:
                continue
            lines.append(words)
            places.extend(x for w in pls for x in w)
            if g_in:
                pl_gaps.append([g_in[p][li][wi - 1] if wi > 0 else 1.0 for wi in idx[1:]])
        if lines:
            pages.append(lines); gaps.append(pl_gaps)
    if sum(len(w) for lines in pages for ws in lines for w in ws) < 2000 or len(pages) < 4:
        return None
    d = {"pages": pages, "class": book.get("class"), "style": "".join(sty[p] for p in keep_pages if True)[:len(pages)]}
    if g_in:
        d["gaps"] = gaps
    return d, np.array(places, np.int64)


def stream_list(book):
    """[(name, subset, order, first, style)] after the ORDER_ONLY_WITH_ALL rule."""
    sty = sorted(set(book.get("style") or "A"))
    styles = ["both"] + (sty if len(sty) > 1 else [])
    out = []
    for s in styles:
        for sub in SUBSETS:
            for f in FIRSTS:
                out.append((s, sub, "page", f))
        for o in orders():
            if o != "page":
                out.append((s, "all", o, "kept"))
    return out


# ---------------------------------------------------------------- cut axes on one stream, stage 1 in Rust
def lsp_of(st):
    sp = np.bincount(st.sign[st.odd], minlength=st.k) + 0.5
    return P(np.log2(sp / sp.sum()), np.float64)


def sources(st, book):
    """[(name, start mask, drop mask)] for one stream: the boundary sources other than the spaces."""
    odd_count = Counter(st.sign[st.odd].tolist())
    if c.MARKERS_MANUSCRIPT is not None and book.get("manuscript"):
        top = [st.names.index(x) for x in c.MARKERS_MANUSCRIPT if x in st.names]
    else:
        top = [s for s, _n in odd_count.most_common(c.TOP_MARKERS)]
    rank = {s: i + 1 for i, s in enumerate(top)}
    z = np.zeros(st.n, bool)
    out = [("none", z, z), ("single signs", np.ones(st.n, bool), z)]
    idx = np.arange(st.n)
    first = np.maximum.accumulate(np.where(st.ps, idx, 0))
    for n in (1, 2, 3):
        for o in range(n):
            if n > 1 or o == 0:
                out.append((f"fixed {n} at {o}", (idx - first - o) % n == 0, z))
    groups = [(f"sign {rank[s]}", (s,)) for s in top]
    t5 = top[:c.TOP_PAIRS]
    groups += [(f"signs {rank[a]}+{rank[b]}", (a, b)) for i, a in enumerate(t5) for b in t5[i + 1:]]
    for nm, g in groups:
        after = np.isin(st.prev, g)
        at = np.isin(st.sign, g)
        out += [(f"end {nm} kept", after, z), (f"end {nm} dropped", after, at), (f"start {nm}", at, z)]
    if st.cls is not None:
        cl = st.cls
        out += [("class starts", cl, z), ("class ends", np.r_[False, cl[:-1]], z)]
    x = c.surprisal(st)
    for q in c.SURPRISE:
        out.append((f"surprise {q}", x >= np.quantile(x[st.odd], 1 - q), z))
    for cost in c.LEARNED:
        f = np.zeros(st.n, np.uint8)
        c.lib().lexcut(N(st.n), v(st.sign), v(st.page), v(P(st.odd, np.uint8)), N(4), ctypes.c_double(cost), N(6), N(2), ctypes.c_double(5.0), v(f))
        out.append((f"learned {cost:+.0f}", f.astype(bool), z))
    return out


def space_variants(st):
    out = [("spaces removed", np.zeros(st.n, bool)), ("spaces kept", st.spb.copy())]
    share = c.space_share(st)
    for t in c.UNFORCED:
        out.append((f"unforced spaces {t}", st.spb & (share < t)))
    if np.isfinite(st.gap).any():
        for q in c.GAPKEEP:
            thr = np.nanquantile(st.gap[st.odd & st.spb], 1 - q)
            out.append((f"gaps widest {q}", st.spb & (st.gap >= thr)))
    return out


def stage1_stream(st, book, truth_starts=None, places=None):
    """every cut on one stream: [(name, flags-maker args, bits per sign, units, kinds, fingerprint, agreement or None)]"""
    lsp = lsp_of(st)
    out = []
    o3, hh = np.zeros(3), np.zeros(1, np.uint64)
    srcs, spv = sources(st, book), space_variants(st)
    ts = None
    if truth_starts is not None:
        ts = truth_starts[places]
    for sn, smask in spv:
        for on, omask, dmask in srcs:
            if on == "single signs" and sn != "spaces removed":
                continue
            for lines in (True, False):
                start = st.ps | smask | omask | (st.ls if lines else False)
                flags = P(start.astype(np.uint8) | (dmask.astype(np.uint8) << 1), np.uint8)
                c.lib().chunk_pairs(N(st.n), v(st.sign), v(flags), v(st.page), N(st.k), v(lsp), ctypes.c_double(5.0), ctypes.c_double(2.0), v(o3), v(hh))
                ag = None
                if ts is not None:
                    a = start & ~st.ps
                    tt = ts & ~st.ps
                    prec = (a & tt).sum() / max(a.sum(), 1)
                    rec = (a & tt).sum() / max(tt.sum(), 1)
                    ag = round(float(min(prec, rec)), 3)
                out.append((f"{sn} | {on} | {'lines break' if lines else 'lines run on'}", (sn, on, lines), float(o3[0]), int(o3[1]), int(o3[2]),
                            int(hh[0]), ag))
    return out, srcs, spv


def flags_for(st, srcs, spv, how):
    sn, on, lines = how
    smask = dict(spv)[sn]
    _n, omask, dmask = next(x for x in srcs if x[0] == on)
    start = st.ps | smask | omask | (st.ls if lines else False)
    return P(start.astype(np.uint8) | (dmask.astype(np.uint8) << 1), np.uint8)


# ---------------------------------------------------------------- stage 2: fast key fits (Rust), stage 3: the full fits
def pooled(st, un):
    seg = P(un.page, np.int32)
    odd = un.page % 2 == 1
    oc = np.bincount(un.id[odd], minlength=len(un.count))
    top = int(max(1, min(c.UNIT_TOP, (oc >= c.RUNKEY["minc"]).sum())))
    sym = P(np.minimum(un.id, top), np.int32)
    return seg, odd, sym, top, c.rare_bits(st, un, odd, top), float((~st.odd).sum())


def fit_bits(st, pre, J, p, seed, maxrun, fast=True):
    seg, odd, sym, top, extra, signs_even = pre
    keep = dict(c.RUNKEY)
    if fast:
        c.RUNKEY.update(FAST)
    try:
        key = c.runkey_fit(st, seg, odd, J, p, seed, sym=sym, k=top + 1, maxrun=maxrun)
    finally:
        c.RUNKEY.clear(); c.RUNKEY.update(keep)
    b, _n = c.runkey_bits(st, seg, ~odd, key)
    return (b + extra) / signs_even, key


def stage2(st, un, yard, seed):
    """run-cipher fit (a letter = a run of 1 to 3 units) and one-unit-a-letter fit, each language and its scrambled control; odd fitted,
    even scored. Returns the best saving over the yardstick, its language and fit, and its margin over the scrambled control."""
    pre = pooled(st, un)
    res = {}
    for maxrun, nm in ((3, "runs"), (1, "one unit")):
        for g in c.LANGS:
            _l, J, p = c.table(g)
            b, _k = fit_bits(st, pre, J, p, seed ^ c.number(g) ^ maxrun, maxrun)
            Js = c.scramble(J, p, seed ^ c.number(g) ^ 2)
            bs, _k = fit_bits(st, pre, Js, Js.sum(1), seed ^ c.number(g) ^ 3 ^ maxrun, maxrun)
            res[(nm, g)] = (b, bs)
    best = min(res, key=lambda x: res[x][0])
    b, bs = res[best]
    return {"fit": best[0], "language": best[1], "saving": round(yard - b, 4), "over scrambled": round(bs - b, 4),
            "bits": {f"{a} {g}": round(x[0], 4) for (a, g), x in res.items()}}


def stage3(st, un, yard, seed, fit, lang, truth_units=None, keysearch=True):
    """the full run-cipher fit in the named fit and language: odd and even keys (agreement), scrambled control; and the frozen key search."""
    pre = pooled(st, un)
    maxrun = 3 if fit == "runs" else 1
    _l, J, p = c.table(lang)
    b, k_odd = fit_bits(st, pre, J, p, seed ^ 11, maxrun, fast=False)
    seg, odd, sym, top, extra, se = pre
    k_even = c.runkey_fit(st, seg, ~odd, J, p, seed ^ 12, sym=sym, k=top + 1, maxrun=maxrun)
    Js = c.scramble(J, p, seed ^ c.number(lang) ^ 2)
    bs, _k = fit_bits(st, pre, Js, Js.sum(1), seed ^ 13, maxrun, fast=False)
    out = {"saving": round(yard - b, 4), "agree": round(c.key_agree(k_odd, k_even), 4), "over scrambled": round(bs - b, 4)}
    if keysearch:
        out["keysearch"] = c.keysearch(st, un, truth_units=truth_units)
    return out, k_odd


# ---------------------------------------------------------------- one book through the grid
def grid_book(book, seed, truth=None, do_stage3=True, keysearch=True, log=None):
    """truth: {"cuts": true unit starts in the original sign order, "order": name of the order that undoes the hiding (or None), ...}.
    Returns the grid's figures: best stage-1 and stage-2 scores over all chunkings, the top chunkings, and times."""
    T = {"stage 1": 0.0, "stage 2": 0.0, "stage 3": 0.0, "streams": 0.0}
    t0 = time.time()
    tagged = tag(book)
    hard = hardness(book)
    ofns = orders()
    ts = None
    if truth is not None:
        ts = np.zeros(tagged[1] + 1, bool)
        ts[:len(truth["cuts"])] = truth["cuts"]
    rows, seen, streams = [], {}, {}
    pruned = 0
    T["streams"] += time.time() - t0
    for si, (style, sub, order, first) in enumerate(stream_list(book)):
        t1 = time.time()
        made = make_stream(book, tagged, hard, sub, order, first, style, ofns[order])
        if made is None:
            continue
        tb, places = made
        st = c.Stream(tb)
        yard = c.drift_best(st, "removed", st.odd)
        T["streams"] += time.time() - t1
        t1 = time.time()
        res, _s, _v = stage1_stream(st, tb, ts, places)
        for name, how, bits, m, kinds, h, ag in res:
            key = (h, m, style)
            if key in seen:
                pruned += 1
                continue
            seen[key] = len(rows)
            rows.append({"stream": si, "name": f"{style} | {sub} | {order} | {first} | {name}", "how": how, "score": round(yard - bits, 4),
                         "units": m, "kinds": kinds, "agreement": ag})
        streams[si] = (style, sub, order, first)
        c._MEMO.clear()
        T["stage 1"] += time.time() - t1
        c.guard()
    order_ix = sorted(range(len(rows)), key=lambda i: -rows[i]["score"])
    best1 = rows[order_ix[0]]["score"]
    near = [i for i in order_ix if rows[i]["score"] >= best1 - STAGE2_NEAR][:STAGE2_MAX]
    rest = [i for i in order_ix if i not in set(near)]
    rng = random.Random(seed)
    extra = rng.sample(rest, min(STAGE2_RANDOM_MAX, int(round(STAGE2_RANDOM * len(rest)))))
    t1 = time.time()
    by_stream = {}
    for i in near + extra:
        by_stream.setdefault(rows[i]["stream"], []).append(i)
    sl = stream_list(book)
    for si, ids in by_stream.items():
        style, sub, order, first = sl[si]
        tb, places = make_stream(book, tagged, hard, sub, order, first, style, ofns[order])
        st = c.Stream(tb)
        yard = c.drift_best(st, "removed", st.odd)
        _r, srcs, spv = None, sources(st, tb), space_variants(st)
        for i in ids:
            un = c.Units(st, flags_for(st, srcs, spv, rows[i]["how"]))
            rows[i]["stage 2"] = stage2(st, un, yard, seed ^ i)
            rows[i]["filtered in"] = i in near
        c._MEMO.clear()
        c.guard()
    T["stage 2"] = time.time() - t1
    done2 = [i for i in near + extra if "stage 2" in rows[i]]
    top2 = sorted(done2, key=lambda i: -rows[i]["stage 2"]["saving"])[:STAGE3_TOP]
    t1 = time.time()
    if do_stage3:
        for i in top2:
            style, sub, order, first = sl[rows[i]["stream"]]
            tb, places = make_stream(book, tagged, hard, sub, order, first, style, ofns[order])
            st = c.Stream(tb)
            yard = c.drift_best(st, "removed", st.odd)
            un = c.Units(st, flags_for(st, sources(st, tb), space_variants(st), rows[i]["how"]))
            tu = None
            if truth is not None and truth.get("key") and keysearch:
                tu = c.truth_unit_map(st, un, truth)
            s2 = rows[i]["stage 2"]
            r3, key = stage3(st, un, yard, seed ^ i, s2["fit"], s2["language"], tu, keysearch=keysearch and i == top2[0])
            if truth is not None and truth.get("key") and s2["fit"] == "runs" and rows[i]["how"][1] == "single signs":
                r3["true runs found"] = c.true_runs_found(st, key, truth["key"], s2["language"])
            rows[i]["stage 3"] = r3
            c._MEMO.clear()
            c.guard()
    T["stage 3"] = time.time() - t1
    top1 = order_ix[:10]
    out = {"chunkings": len(rows), "pruned same stream": pruned, "streams": len(streams),
           "best stage 1": best1, "best stage 2 saving": max(rows[i]["stage 2"]["saving"] for i in done2),
           "best stage 2 over scrambled": max(rows[i]["stage 2"]["over scrambled"] for i in done2),
           "stage 2 run on": len(done2), "stage 2 filtered in": len(near),
           "stage 2 best from the random tenth": max((rows[i]["stage 2"]["saving"] for i in extra), default=None),
           "top stage 1": [rows[i] for i in top1], "top stage 2": [rows[i] for i in sorted(done2, key=lambda i: -rows[i]["stage 2"]["saving"])[:10]],
           "seconds": {k: round(x, 1) for k, x in T.items()}}
    if truth is not None:
        good = [i for i in order_ix if (rows[i]["agreement"] or 0) >= 0.8 and (truth.get("order") is None or streams[rows[i]["stream"]][2] == truth["order"]
                                                                              or rows[i]["how"][1] == "single signs")]
        out["first true-like rank (stage 1)"] = order_ix.index(good[0]) if good else None
        r2 = sorted(done2, key=lambda i: -rows[i]["stage 2"]["saving"])
        g2 = [k for k, i in enumerate(r2) if i in set(good)]
        out["first true-like rank (stage 2)"] = g2[0] if g2 else None
        out["best agreement anywhere"] = max((r["agreement"] or 0) for r in rows)
    return out


# ---------------------------------------------------------------- books for the widened proof
def filler_book(lang, which, setname, seed, share):
    """a run cipher (decoy spaces) whose message words are only `share` of the words; the rest filler words drawn from the two-signs-back
    table of the message words themselves. Truth cuts only on message words."""
    book, truth = c.run_book("run", lang, which, setname, seed)
    rng = np.random.default_rng(seed + 1)
    words = [(w, True) for lines in book["pages"] for ws in lines for w in ws]
    cuts, i, wcuts = truth["cuts"], 0, []
    for w, _m in words:
        wcuts.append(cuts[i:i + len(w)]); i += len(w)
    # the filler writer: a two-signs-back table of the message words, word ends included
    T = Counter()
    for w, _m in words:
        s = "^^" + w + "$"
        for j in range(2, len(s)):
            T[(s[j - 2:j], s[j])] += 1
    nxt = {}
    for (a, b), n in T.items():
        nxt.setdefault(a, []).append((b, n))

    def fill():
        s = "^^"
        while len(s) < 12:
            opts = nxt[s[-2:]]
            ch = random.Random(int(rng.integers(1 << 30))).choices([o[0] for o in opts], [o[1] for o in opts])[0]
            if ch == "$":
                break
            s += ch
        return s[2:] or "a"
    n_msg = int(len(words) * share)
    msg = words[:n_msg]
    mc = wcuts[:n_msg]
    out_w, out_c = [], []
    per = int(round(1 / share)) - 1
    for w, cw in zip(msg, mc):
        out_w.append(w[0]); out_c += cw
        for _ in range(per):
            f = fill()
            out_w.append(f); out_c += [False] * len(f)
    pages, _ = c.layout(out_w[:len(words)])
    n = sum(len(w) for w in out_w[:len(words)])
    truth = dict(truth, cuts=out_c[:n], kind=f"filler {share}")
    return {"pages": pages, "class": book["class"]}, truth


def hidden_order_book(lang, which, setname, seed):
    """a run cipher (decoy spaces) whose words in each line are put in a hidden repeating order (one of the grid's own orders)."""
    book, truth = c.run_book("run", lang, which, setname, seed)
    rng = np.random.default_rng(seed + 2)
    names = [o for o in orders() if o != "page"]
    hid = names[int(rng.integers(len(names)))]
    ofn = orders()[hid]
    pages = []
    pos = 0
    places = []
    for lines in book["pages"]:
        pl = []
        for ws in lines:
            starts = []
            for w in ws:
                starts.append(pos); pos += len(w)
            o = ofn(len(ws))
            pl.append([ws[j] for j in o])
            places += [list(range(starts[j], starts[j] + len(ws[j]))) for j in o]
        pages.append(pl)
    # the order that undoes it: the inverse permutation, which the grid also holds
    if hid == "reversed":
        undo = "reversed"
    else:
        per = 2 if hid == "pairs swapped" else int(hid.split()[1])
        perm = ofn(per)
        inv = [0] * per
        for i, x in enumerate(perm):
            inv[x] = i
        undo = "pairs swapped" if per == 2 else f"period {per} {''.join(map(str, inv))}"
    # cuts follow the signs as laid out; each sign keeps its true-start flag from the message order
    flat = [x for w in places for x in w]
    cuts = [truth["cuts"][x] for x in flat]
    return {"pages": pages, "class": book["class"]}, dict(truth, cuts=cuts, order=undo, kind="hidden order", hidden=hid)


def two_styles(book):
    """the made-up books' declared two-part split: first half of the pages style A, second half style B."""
    n = len(book["pages"])
    return dict(book, style="A" * (n // 2) + "B" * (n - n // 2))


def leaner_twin(book, seed):
    """Hook: Round 82's word-leaning no-message writer, if its module is finished and importable; else None."""
    try:
        import round82_leaner as r82
    except Exception:
        return None
    if not hasattr(r82, "leaner") or not hasattr(r82, "Fit"):
        return None
    model = [[["".join(c.signs_of(w)) for w in ws] for ws in lines] for lines in book["pages"]]
    pages = r82.leaner(model, 1.0, np.random.default_rng(seed))
    return dict(book, pages=pages, gaps=None)


GSEEDS = {"gmark": 724000, "gjudge": 725000, "gborg": 726000, "gdev": 727000}


def gplan(which):
    jobs = []
    base = GSEEDS[which]
    per = {"gdev": 1, "gmark": 1, "gjudge": 2}[which] if which != "gborg" else 0
    i = 0
    if which != "gborg":
        for kind in ("run", "marker", "gaps", "filler 0.5", "filler 0.25", "hidden order"):
            for lang in ("latin", "german"):
                for w in range(per):
                    seed = base + 10 * i
                    i += 1
                    if kind.startswith("filler"):
                        mk = (lambda lang=lang, w=w, seed=seed, sh=float(kind.split()[1]): filler_book(lang, w, "judge" if which == "gjudge" else "mark", seed, sh))
                    elif kind == "hidden order":
                        mk = (lambda lang=lang, w=w, seed=seed: hidden_order_book(lang, w, "judge" if which == "gjudge" else "mark", seed))
                    else:
                        mk = (lambda kind=kind, lang=lang, w=w, seed=seed: c.run_book(kind, lang, w, "judge" if which == "gjudge" else "mark", seed))
                    jobs.append((f"{which}_{kind.replace(' ', '')}_{lang}_{w}_{seed}", mk))
        for j in range({"gdev": 1, "gmark": 2, "gjudge": 4}[which]):
            seed = base + 500 + 10 * j
            mk = (lambda seed=seed: (c.walk_book(seed), None)) if j % 2 == 0 else (lambda seed=seed: (c.copy_book(seed), None))
            jobs.append((f"{which}_{'walk' if j % 2 == 0 else 'copy'}_{seed}", mk))
    else:
        for name, b, t in c.borg_books():
            if "as it stands" in name:
                continue
            jobs.append((name.replace(" ", "_"), lambda b=b, t=t: (b, dict(t, order=None))))
    return jobs


def run_set(which, twins):
    c.low()
    (OUT / which).mkdir(parents=True, exist_ok=True)
    for name, make in gplan(which):
        p = OUT / which / f"{name}.json.gz"
        if p.exists():
            continue
        t = time.time()
        book, truth = make()
        book = two_styles(book)
        seed = c.number(f"round 72 grid {name}") % 2 ** 62
        st = c.Stream(book)
        r = {"book": name, "truth kind": truth.get("kind") if truth else None, "lang": truth.get("lang") if truth else None}
        r["real"] = grid_book(book, seed, truth, do_stage3=True, keysearch=which == "gborg")
        r["twins"] = []
        for j in range(twins):
            tb = c.twin(book, st, seed + 1 + j)
            r["twins"].append(grid_book(two_styles(tb), seed + 1 + j, None, do_stage3=False))
            for x in ("top stage 1", "top stage 2"):
                r["twins"][-1].pop(x)
        lt = leaner_twin(book, seed + 99)
        r["leaner twin"] = "hook only (module not importable)" if lt is None else "made"
        p.write_bytes(gzip.compress(json.dumps(r).encode()))
        print(name, "seconds", round(time.time() - t), r["real"]["seconds"], flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "count"
    if cmd == "run":
        run_set(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 3)


# ---------------------------------------------------------------- the engine (src/round72_engine.rs): per-round comparison with twins, and the sanity books
def engine_compare(lines):
    """engine output lines -> per round: the book's best score against each twin's best (a twin that stopped early keeps its last round).
    Books are grouped by name: a name containing ' twin ' belongs to the book named before it."""
    rows = [json.loads(x) for x in lines if x.strip()]
    best = {}
    for r in rows:
        if r["type"] == "round":
            best.setdefault(r["book"], {})[r["round"]] = r["best score"]
    out = {}
    for b, rs in best.items():
        if " twin " in b or b.endswith(" twin"):
            continue
        twins = {t: v for t, v in best.items() if t.startswith(b + " ") and "twin" in t}
        last = max(rs)
        tab = []
        for k in range(max([last] + [max(v) for v in twins.values()] or [0]) + 1):
            mine = rs.get(k, rs[last])
            theirs = [v.get(k, v[max(v)]) for v in twins.values()]
            tab.append({"round": k, "book best": mine, "twins best": theirs, "twins beaten": sum(mine > x for x in theirs), "twins": len(theirs)})
        out[b] = tab
    return out


def sanity_books():
    """Borg (as is, spaces removed, decoy spaces) and six planted books (run cipher with decoy spaces, content in half the words, words
    reordered by a hidden rule; Latin and German each). Returns [(name, book, truth)]."""
    out = []
    for name, b, t in c.borg_books():
        out.append((name, b, t))
    for lang, s in (("latin", 0), ("german", 1)):
        b, t = c.run_book("run", lang, 0, "judge", 728000 + s); out.append((f"planted run {lang}", two_styles(b), t))
        b, t = filler_book(lang, 0, "judge", 728010 + s, 0.5); out.append((f"planted half filler {lang}", two_styles(b), t))
        b, t = hidden_order_book(lang, 0, "judge", 728020 + s); out.append((f"planted hidden order {lang}", two_styles(b), t))
    return out


def engine_sanity(threads=8, spec=None, twins=0):
    """run the engine on the sanity books (one engine call per book, twins after it); writes figures to work/par/r72/engine/sanity.jsonl"""
    import subprocess
    c.low()
    exe, tab = c.engine_build(), c.engine_tables()
    d = c.OUT / "engine"
    d.mkdir(parents=True, exist_ok=True)
    outp = d / "sanity.jsonl"
    done = set()
    if outp.exists():
        done = {json.loads(x)["book"] for x in outp.read_text().splitlines() if x.strip() and json.loads(x)["type"] == "book"}
    for name, b, t in sanity_books():
        if name in done:
            continue
        text = c.to_stream(b, name, t)
        if twins:
            text += c.engine_twins(text, twins, c.number(name) % 2 ** 31)
        args = [str(exe), "--tables", str(tab), "--threads", str(threads)] + (["--spec", spec] if spec else [])
        t0 = time.time()
        r = subprocess.run(args, input=text, capture_output=True, text=True)
        keep = [x for x in r.stdout.splitlines() if '"type":"round 0"' not in x]      # the round-0 lines are many: kept out of this file
        with outp.open("a") as f:
            f.write("\n".join(keep) + "\n")
        print(name, round(time.time() - t0), "s", r.stderr[-300:], flush=True)


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "sanity":
    engine_sanity(int(sys.argv[2]) if len(sys.argv) > 2 else 8, sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] != "-" else None,
                  int(sys.argv[4]) if len(sys.argv) > 4 else 0)
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "compare":
    print(json.dumps(engine_compare(sys.stdin.read().splitlines()), indent=1))


# ---------------------------------------------------------------- planted template books (a grille): content words only under the holes
LINE_WIDTH = 60


def template_book(kind, lang="latin", seed=729000):
    """kind: 'count' (content at every 3rd word from the 2nd in each line), 'grid' (content in column 2 of a 4 x 3 grid of the page),
    'count mixture' (3 count templates, the page's first word says which), 'grid cycle' (4 grid columns, one per page in a cycle).
    The rest are filler words from the two-signs-back table of the message words. Word places (x, y) are given as X lines."""
    book, truth = c.run_book("run", lang, 0, "judge", seed)
    words = [w for lines in book["pages"] for ws in lines for w in ws]
    cuts, i, wc = truth["cuts"], 0, []
    for w in words:
        wc.append(cuts[i:i + len(w)]); i += len(w)
    rng = np.random.default_rng(seed + 5)
    T = Counter()
    for w in words:
        s = "^^" + w + "$"
        for j in range(2, len(s)):
            T[(s[j - 2:j], s[j])] += 1
    nxt = {}
    for (a, b), n in T.items():
        nxt.setdefault(a, []).append((b, n))

    def fill():
        s = "^^"
        while len(s) < 12:
            opts = nxt[s[-2:]]
            p = np.array([o[1] for o in opts], float)
            ch = opts[int(rng.choice(len(opts), p=p / p.sum()))][0]
            if ch == "$":
                break
            s += ch
        return s[2:] or words[0]
    marks = [fill() for _ in range(3)]
    masks3 = [{1, 3, 5, 7}, {0, 2, 4, 6}, {0, 1, 6, 7}]
    pages, xy, tc, n_lines, k = [], [], [], 18, 0
    npages = 220
    for pg in range(npages):
        lines, pxy = [], []
        which = int(rng.integers(3))
        for li in range(n_lines):
            ln, lxy, pos = [], [], 0
            wi = 0
            while pos < LINE_WIDTH - 8 and k < len(words):
                if kind == "count mixture" and pg >= 0 and li == 0 and wi == 0:
                    w = marks[which]; content = False
                else:
                    if kind == "count":
                        content = wi % 3 == 1
                    elif kind == "count mixture":
                        content = wi in masks3[which]
                    else:
                        col = 1 if kind == "grid" else pg % 4
                        content = int((pos + 3) / LINE_WIDTH * 4) == col
                    w = words[k] if content else fill()
                if content:
                    tc += list(wc[k]); k += 1
                else:
                    tc += [False] * len(w)
                lxy.append(((pos + len(w) / 2) / LINE_WIDTH, (li + 0.5) / n_lines))
                ln.append(w); pos += len(w) + 1; wi += 1
            lines.append(ln); pxy.append(lxy)
        pages.append(lines); xy.append(pxy)
    b = {"pages": pages, "class": book["class"], "xy": xy}
    return b, dict(truth, cuts=tc, kind=f"template {kind}")
