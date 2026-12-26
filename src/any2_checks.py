"""Second version of the generic mystery-text checks (SKILLS-FIX.md). Every check here works on sign LABELS that
mean nothing: no check compares a raw sign spelling with a word list or a letter. Language statistics come from
the leak-free shelf (any2_lang.py, data/shelf3).

A text is `lines`: pages -> lines -> words, each word a string with one character per sign.

New checks (item numbers from the task in SKILLS-FIX.md):
1. codebook_split()      a small set of signs used only in a small set of frequent short words (code words), with
                         the rest of the text left to read on its own.
2. verbose_units() /     each letter written as one of several multi-sign groups: learn a unit inventory by
   verbose_read()        minimum description length (hard EM on a unigram unit model, spaces as soft hints), merge
                         units that stand in for the same letter (mutual-information merging, as in Brown
                         clustering), then read the merged stream as a substitution without spaces.
3. lag_coincidence() /   repeating key with the sign order unknown: how often a sign equals the sign d places on
   period_check()        (inside a page only, so held-back pages do not break the key's rhythm), Kasiski repeat
                         spacing, and the coincidence of each column once the pages are lined up.
5. change_point()        one break in page order for several page measures, against page-order shuffles.
6. random_check(),       random needs flat sign counts, no order, no repeated words and no sign of letters shuffled
   judge_read()          inside words; "reads" needs found words, real long words, word order, and long words
                         that repeat (letter-chain gibberish makes up long words that never come back).
Also: solve_hom(), a substitution solver for one or several signs per letter that uses the full likelihood
(letter triples plus the cost of spreading one letter over several signs), so it cannot cheat by sending many
signs to a few common letters.
"""
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import any_cipher_checks as cc  # noqa: E402  (unchanged)
from any2_lang import LANGS, by_line, flat, lang  # noqa: E402


# =============================== basic measures ===============================

def entropy(counts):
    return cc.entropy(counts)


def order_excess(lines, rng, shuffles=3):
    """Mutual information between neighbouring signs inside words (word gaps counted as a symbol), minus the same
    with all signs shuffled over the text. Near 0: no sign order."""
    def mi(seq_lines):
        pairs = []
        for line in seq_lines:
            prev = "_"
            for w in line:
                for ch in w:
                    pairs.append((prev, ch))
                    prev = ch
                pairs.append((prev, "_"))
                prev = "_"
        return cc.mutual_info(pairs)
    L = by_line(lines)
    real = mi(L)
    allsigns = [ch for line in L for w in line for ch in w]
    base = []
    for _ in range(shuffles):
        s = list(allsigns)
        rng.shuffle(s)
        it = iter(s)
        base.append(mi([["".join(next(it) for _ in w) for w in line] for line in L]))
    return real - float(np.mean(base))


def hapax_share(words):
    c = Counter(words)
    return sum(1 for v in c.values() if v == 1) / max(1, len(c))


def long_repeat(words, k=7):
    """Share of different words of k+ signs that occur at least twice. Real text repeats its long words; a
    letter chain makes up long words that seldom come back."""
    c = Counter(w for w in words if len(w) >= k)
    return sum(1 for v in c.values() if v >= 2) / max(1, len(c)), len(c)


def _one_edit(a, b):
    la, lb = len(a), len(b)
    if abs(la - lb) > 1 or a == b:
        return False
    if la == lb:
        return sum(x != y for x, y in zip(a, b)) == 1
    if la > lb:
        a, b, la, lb = b, a, lb, la
    i = 0
    while i < la and a[i] == b[i]:
        i += 1
    return a[i:] == b[i + 1:]


def near_copy(words, rng, window=10, sample=6000):
    """Share of words (3+ signs) one sign away from one of the `window` words before, minus the same with the
    words shuffled. Copy-and-change makers score high."""
    def share(ws):
        hit = n = 0
        for i, w in enumerate(ws):
            if len(w) < 3:
                continue
            n += 1
            if any(_one_edit(w, v) for v in ws[max(0, i - window):i]):
                hit += 1
        return hit / max(1, n)
    ws = words[:sample]
    sh = list(ws)
    rng.shuffle(sh)
    return share(ws) - share(sh)


def basic(lines, rng):
    words = flat(lines)
    b = cc.basic(lines)
    b["gap_pred"] = cc.gap_pred(lines)
    b["anagram ratio"] = cc.anagram_ratio(words)
    b["order excess (bits)"] = order_excess(lines, rng)
    b["hapax share"] = hapax_share(words)
    b["long repeat"], b["long types"] = long_repeat(words)
    return b


def random_check(b, M):
    """Random signs: no order, near-flat counts, almost every word once, and NOT letters shuffled inside words
    (a shuffle keeps a language's uneven counts and makes sorted-letter twins)."""
    tests = {"no order": b["order excess (bits)"] < M["random_order"],
             "flat counts": b["ioc times flat"] <= M["random_ioc_flat"],
             "words seldom repeat": b["hapax share"] >= M["random_hapax"],
             "not an in-word shuffle": b["anagram ratio"] >= M["random_anagram_min"]}
    return all(tests.values()), tests


# =============================== solver ===============================

def solve_hom(seqs, L, rng, gaps=True, restarts=4, steps=8000, temp=1.0, max_tokens=None):
    """Signs -> letters, one or several signs per letter. seqs: list of sign strings (words if gaps=True, else
    one or more unspaced streams). Score = letter-triple log-likelihood + sum_c n_c log(n_c / N_letter(c)), the
    exact likelihood of a homophonic cipher with fitted sign choice. Returns (key dict, score per token)."""
    if max_tokens:
        out, n = [], 0
        for q in seqs:
            if n >= max_tokens:
                break
            out.append(q[:max_tokens - n])
            n += len(out[-1])
        seqs = out
    syms = [s for s, _ in Counter(x for q in seqs for x in q).most_common()]
    sid = {s: i for i, s in enumerate(syms)}
    n, m = len(syms), L.m
    if n == 0:
        return {}, -math.inf
    tri = Counter()
    for q in seqs:
        ids = [sid[x] + 1 for x in q]
        s = ([0, 0] + ids + [0]) if gaps else ids
        tri.update(zip(s, s[1:], s[2:]))
    if not tri:
        return {}, -math.inf
    keys = np.array(list(tri.keys()), dtype=np.int64)
    cnt = np.array(list(tri.values()), dtype=float)
    a, b, c = keys[:, 0], keys[:, 1], keys[:, 2]
    lp = L.logp if gaps else L.logp_ng
    nc = np.zeros(n)
    for q in seqs:
        for x in q:
            nc[sid[x]] += 1
    ent = float((nc * np.log(nc)).sum())

    def score(key):
        kk = np.concatenate([[0], key + 1])
        Nl = np.bincount(key, weights=nc, minlength=m)
        Nl = Nl[Nl > 0]
        return float((cnt * lp[kk[a], kk[b], kk[c]]).sum()) + ent - float((Nl * np.log(Nl)).sum())

    tot = cnt.sum()
    best_key, best = None, -math.inf
    for r in range(restarts):
        if r == 0:
            key = np.array([i % m for i in range(n)], dtype=np.int64)
        elif n > m:
            key = rng.integers(0, m, n)
        else:
            key = rng.permutation(m)[:n].astype(np.int64)
        cur = score(key)
        T0 = temp * tot / 2000.0
        for st in range(steps):
            T = T0 * (1 - st / steps)
            new = key.copy()
            i = rng.integers(n)
            if rng.random() < 0.5:
                new[i] = rng.integers(m)
            else:
                j = rng.integers(n)
                new[i], new[j] = new[j], new[i]
            s = score(new)
            if s >= cur or (T > 0 and rng.random() < math.exp((s - cur) / T)):
                key, cur = new, s
        if cur > best:
            best_key, best = key.copy(), cur
    return {s: L.letters[best_key[sid[s]]] for s in syms}, best / tot


def shuffled_signs(words, rng):
    return cc.shuffled_signs(words, rng)


def decode_words(words, key):
    return ["".join(key.get(ch, "?") for ch in w) for w in words]


# =============================== reading checks ===============================

_CTRL = {}


def markov_text(L, nchars, seed=1, order=3):
    """Letter-chain gibberish from the shelf of L (spaces are letters too)."""
    rng = np.random.default_rng(seed)
    train = " ".join(L.words[:60000])
    table = defaultdict(Counter)
    for i in range(len(train) - order):
        table[train[i:i + order]][train[i + order]] += 1
    tab = {k: (list(v), np.array(list(v.values()), dtype=float) / sum(v.values())) for k, v in table.items()}
    state, out = train[:order], []
    while len(out) < nchars:
        nxt = tab.get(state)
        if not nxt:
            state = train[:order]
            continue
        ch = nxt[0][rng.choice(len(nxt[0]), p=nxt[1])]
        out.append(ch)
        state = state[1:] + ch
    return "".join(out)


def lang_controls(L):
    """Per-language control values, made once from the shelf with fixed seeds: a letter chain (gibberish) read as
    if perfectly decoded, and its unspaced coverage."""
    if L.name in _CTRL:
        return _CTRL[L.name]
    g = markov_text(L, 40000, seed=7)
    gw = g.split()
    c = {"markov found": cc.found_share(gw, L.vocab), "markov types5": cc.type_found(gw, L),
         "markov long repeat": long_repeat(gw)[0],
         "markov cover": cc.coverage(g.replace(" ", "")[:6000], L)[0],
         "markov cover6": cc.coverage(g.replace(" ", "")[:6000], L, long_from=6)[0],
         "markov function share": sum(w in set(L.top) for w in gw) / max(1, len(gw)),
         "own function share": sum(w in set(L.top) for w in L.words[:20000]) / 20000}
    _CTRL[L.name] = c
    return c


def read_numbers(plain, L, rng):
    ctrl = lang_controls(L)
    return {"found": cc.found_share(plain, L.vocab), "types5": cc.type_found(plain, L),
            "pair gain": cc.pair_gain(plain, L, rng)[0],
            "function share": sum(w in set(L.top) for w in plain) / max(1, len(plain)),
            "markov found": ctrl["markov found"], "markov types5": ctrl["markov types5"]}


def judge_read(nums, null_found, long_rep, M):
    """Status of a decoded word list. 'reads': real words in a meaningful order. 'word salad': real words, order
    flat. 'gibberish': made-up long words (the reading looks like a language letter by letter only). 'partial':
    clearly above the null but short of reading. 'no'."""
    f, t5, pg = nums["found"], nums["types5"], nums["pair gain"]
    above_null = f - null_found
    real_words = t5 >= max(M["read_types5"], nums["markov types5"] + M["types5_over_markov"])
    made_up = t5 < nums["markov types5"] + M["gibberish_types5_margin"] and long_rep < M["gibberish_long_repeat"]
    if f >= M["read_found"] and above_null >= M["read_margin"]:
        if made_up:
            return "gibberish"
        if real_words and pg >= M["pair_gain"]:
            return "reads"
        if real_words and pg < M["pair_gain_none"]:
            return "word salad"
        if not real_words and long_rep >= M["natural_long_repeat"]:
            return "unconfirmed"      # a language letter by letter, natural word repeats, word list too different
        return "partial"
    if f >= M["partial_found"] and above_null >= M["partial_margin"]:
        return "gibberish" if made_up else "partial"
    return "no"


def read_spaced(words, rng, M, langs=LANGS, restarts=3, steps=8000, max_words=4000, finalists=2):
    """Spaced substitution (one or several signs per letter). A quick solve in every language picks the
    `finalists` best (by words found); those get the full solve and a shuffled-sign null. The long-word repeat
    rate is measured on the DECODED words (homophones spell one word many ways in signs)."""
    ws = words[:max_words]
    nsig = len(set("".join(ws)))
    if nsig > 30:                       # several signs per letter: the quick solve needs longer, keep 3 finalists
        finalists, qsteps = max(finalists, 3), 7000
    else:
        qsteps = 3000
    quick = {}
    for name in langs:
        L = lang(name)
        key, per = solve_hom(ws, L, rng, gaps=True, restarts=1, steps=qsteps)
        quick[name] = cc.found_share(decode_words(ws, key), L.vocab)
    top = sorted(quick, key=quick.get, reverse=True)[:finalists]
    out = {}
    for name in langs:
        L = lang(name)
        if name not in top:
            out[name] = {"nums": {"found": quick[name], "status": "not a finalist", "quick only": True},
                         "key": {}, "plain": []}
            continue
        key, per = solve_hom(ws, L, rng, gaps=True, restarts=restarts, steps=steps)
        plain = decode_words(ws, key)
        sh = shuffled_signs(ws, rng)
        nkey, nper = solve_hom(sh, L, rng, gaps=True, restarts=1, steps=steps // 2)
        null_found = cc.found_share(decode_words(sh, nkey), L.vocab)
        nums = read_numbers(plain, L, rng)
        lr = long_repeat(plain)[0]
        wt = cc.mutual_info(zip(plain, plain[1:]))
        base = []
        for _ in range(3):
            pp = list(plain)
            rng.shuffle(pp)
            base.append(cc.mutual_info(zip(pp, pp[1:])))
        nums.update({"null found": null_found, "score": per, "null score": nper, "long repeat": lr,
                     "word tie": wt - float(np.mean(base))})
        nums["status"] = judge_read(nums, null_found, lr, M)
        out[name] = {"nums": nums, "key": key, "plain": plain}
    return out


def best_lang(res, key="found"):
    full = [k for k in res if not res[k]["nums"].get("quick only")]
    return max(full or res, key=lambda k: res[k]["nums"][key])


# =============================== unspaced reading ===============================

def read_unspaced(stream, rng, M, langs=LANGS, restarts=4, steps=8000, max_signs=12000, sample=6000):
    """Substitution on a stream with no word breaks, scored by splitting into shelf words, against the same
    language's letter chain and a shuffled-stream null."""
    st = list(stream[:max_signs])
    out = {}
    for name in langs:
        L = lang(name)
        key, per = solve_hom([st], L, rng, gaps=False, restarts=restarts, steps=steps)
        text = "".join(key[c] for c in st)
        sh = list(st)
        rng.shuffle(sh)
        nkey, _ = solve_hom([sh], L, rng, gaps=False, restarts=2, steps=steps // 2)
        ntext = "".join(nkey[c] for c in sh)
        ctrl = lang_controls(L)
        cov, split = cc.coverage(text[:sample], L)
        cov6, _ = cc.coverage(text[:sample], L, long_from=6)
        out[name] = {"nums": {"cover": cov, "cover6": cov6, "null cover": cc.coverage(ntext[:sample], L)[0],
                              "null cover6": cc.coverage(ntext[:sample], L, long_from=6)[0],
                              "markov cover": ctrl["markov cover"], "markov cover6": ctrl["markov cover6"],
                              "score": per},
                     "key": key, "split": split}
        n = out[name]["nums"]
        n["ratio6"] = n["cover6"] / max(1e-6, n["markov cover6"])
        n["reads"] = bool(n["cover6"] >= M["unspaced_vs_markov"] * n["markov cover6"] and
                          n["cover6"] - n["null cover6"] >= M["unspaced_margin"])
    return out


# =============================== 1. code book ===============================

def _iso(C, wc, signs):
    inC = sum(c * len(w) for w, c in wc.items() if set(w) <= C)
    return inC / max(1, sum(signs[s] for s in C))


def codebook_split(words, M, maxlen=3, seeds=8):
    """Find a small sign set C whose signs occur (almost) only in words made of C alone, those words being a
    small, frequent vocabulary of short words. Returns a dict with C and the numbers."""
    wc = Counter(words)
    signs = Counter("".join(words))
    cap = min(24, len(signs) // 2)
    if cap < 2:
        return {"found": False, "note": "too few signs"}
    starts = [w for w, _ in wc.most_common(300) if 2 <= len(set(w)) and len(w) <= maxlen][:seeds]
    best = None
    for start in starts:
        C = set(start)
        path = [(_iso(C, wc, signs), frozenset(C))]
        while len(C) < cap:
            cand = max((s for s in signs if s not in C), key=lambda s: _iso(C | {s}, wc, signs))
            C = C | {cand}
            path.append((_iso(C, wc, signs), frozenset(C)))
        top = max(v for v, _ in path)
        ok = [(v, c) for v, c in path if v >= M["code_isolation"]]
        if ok:       # the isolated set that covers most words
            iso, Cb = max(ok, key=lambda vc: sum(n for w, n in wc.items() if set(w) <= vc[1]))
        else:
            iso, Cb = next((v, c) for v, c in path if v >= top - 0.02)     # smallest set near the best
        cov = sum(n for w, n in wc.items() if set(w) <= Cb)
        if best is None or (iso >= M["code_isolation"], cov if iso >= M["code_isolation"] else iso) >                 (best[0] >= M["code_isolation"], best[2] if best[0] >= M["code_isolation"] else best[0]):
            best = (iso, Cb, cov)
    if best is None:
        return {"found": False, "note": "no short repeated words"}
    iso, C, _ = best
    code_tokens = [w for w in words if set(w) <= C]
    types = Counter(code_tokens)
    r = {"isolation": iso, "code signs": len(C), "code token share": len(code_tokens) / max(1, len(words)),
         "code types": len(types), "code mean length": float(np.mean([len(w) for w in code_tokens])) if code_tokens
         else 0.0, "signs": len(signs)}
    r["found"] = bool(iso >= M["code_isolation"] and r["code token share"] >= M["code_share_min"] and
                      r["code types"] <= M["code_types_max"] and r["code mean length"] <= M["code_len_max"])
    r["C"] = C
    return r


def strip_code(words, C):
    """The words left once code words are set aside; stray code signs inside other words are dropped."""
    out = []
    for w in words:
        if set(w) <= C:
            continue
        w2 = "".join(ch for ch in w if ch not in C)
        if w2:
            out.append(w2)
    return out


# =============================== 2. verbose ===============================

def _streams(lines):
    out = []
    for line in by_line(lines):
        s, sp = [], []
        for w in line:
            for j, ch in enumerate(w):
                s.append(ch)
                sp.append(j == 0)
        out.append(("".join(s), sp))
    return out


def _viterbi(st, sp, lp, K, bon_sp, bon_ns, floor):
    n = len(st)
    best = [0.0] + [-1e18] * n
    back = [0] * (n + 1)
    for i in range(1, n + 1):
        for ln in range(1, min(K, i) + 1):
            p = lp.get(st[i - ln:i])
            if p is None:
                if ln > 1:
                    continue
                p = floor
            bb = (bon_sp if sp[i - ln] else bon_ns) if i - ln > 0 else 0.0
            v = best[i - ln] + p + bb
            if v > best[i]:
                best[i], back[i] = v, i - ln
    segs, i = [], n
    while i > 0:
        segs.append((back[i], i))
        i = back[i]
    return segs[::-1]


def verbose_units(lines, K=3, alpha=20.0, iters=10):
    """Hard-EM unit inventory (pieces of 1..K signs) with a discount `alpha` that removes rare pieces (the
    lexicon-cost side of minimum description length). A space before a sign is a soft hint of a unit boundary;
    how strong a hint is learnt as it goes. Returns (units per line with None between lines, details)."""
    S = _streams(lines)
    cnt = Counter()
    for st, _ in S:
        for ln in range(1, K + 1):
            for i in range(len(st) - ln + 1):
                cnt[st[i:i + ln]] += 1
    cnt = Counter({k: v for k, v in cnt.items() if v >= 3})
    psb, pnb = 0.3, 0.1
    nsig = len({ch for st, _ in S for ch in st})
    for _ in range(iters):
        kept = {k: v - alpha for k, v in cnt.items() if v > alpha or len(k) == 1}
        kept = {k: max(v, 0.5) for k, v in kept.items()}
        tot = sum(kept.values())
        lp = {k: math.log(v / tot) for k, v in kept.items()}
        floor = math.log(0.1 / tot)
        bsp, bns = math.log(psb / pnb), math.log((1 - psb) / (1 - pnb))
        new = Counter()
        b1 = b0 = i1 = i0 = 0
        corpus = 0.0
        for st, sp in S:
            for a, b in _viterbi(st, sp, lp, K, bsp, bns, floor):
                u = st[a:b]
                new[u] += 1
                corpus -= lp.get(u, floor)
                if a > 0:
                    b1 += sp[a]
                    b0 += not sp[a]
                for j in range(a + 1, b):
                    i1 += sp[j]
                    i0 += not sp[j]
        psb, pnb = (b1 + 1) / (b1 + b0 + 2), (i1 + 1) / (i1 + i0 + 2)
        cnt = new
    lex = sum((len(k) + 1) * math.log(nsig + 1) for k in cnt)
    units = []
    tot = sum(cnt.values())
    lp = {k: math.log(v / tot) for k, v in cnt.items()}
    floor = math.log(0.1 / tot)
    for st, sp in S:
        segs = _viterbi(st, sp, lp, K, math.log(psb / pnb), math.log((1 - psb) / (1 - pnb)), floor)
        units.extend(st[a:b] for a, b in segs)
        units.append(None)
    # description length of the single-sign model, for comparison
    sc = Counter(ch for st, _ in S for ch in st)
    n1 = sum(sc.values())
    dl1 = -sum(v * math.log(v / n1) for v in sc.values())
    det = {"units": len(cnt), "multi-sign share of units": sum(v for k, v in cnt.items() if len(k) > 1) / max(1, tot),
           "space before a unit": psb, "space inside a unit": pnb, "dl units (nats)": corpus + lex,
           "dl signs (nats)": dl1, "lp": lp, "floor": floor, "K": K, "bonus": (math.log(psb / pnb),
                                                                          math.log((1 - psb) / (1 - pnb)))}
    return units, det


def brown_merge(units, sizes, top=60):
    """Greedy merging of units that keeps the most mutual information between neighbours (homophones of one
    letter are interchangeable, so merging them costs nothing). Returns {size: {unit: class index}}."""
    c = Counter(u for u in units if u)
    U = [u for u, _ in c.most_common(top)]
    ix = {u: i for i, u in enumerate(U)}
    n = len(U)
    other = n          # rarer units share one row (as do line ends)
    Mx = np.zeros((n + 1, n + 1))
    for a, b in zip(units, units[1:]):
        Mx[ix.get(a, other) if a else other, ix.get(b, other) if b else other] += 1

    def mi(Mm):
        P = Mm / Mm.sum()
        pr, pc = P.sum(1, keepdims=True), P.sum(0, keepdims=True)
        nz = P > 0
        return float((P[nz] * np.log2(P[nz] / (pr @ pc)[nz])).sum())
    groups = [[u] for u in U]
    out = {}
    want = sorted(set(sizes), reverse=True)
    while groups and len(groups) > min(want):
        if len(groups) in want:
            out[len(groups)] = {u: gi for gi, g in enumerate(groups) for u in g}
        best = None
        m = len(groups)
        for i in range(m):
            for j in range(i + 1, m):
                M2 = Mx.copy()
                M2[i] += M2[j]
                M2[:, i] += M2[:, j]
                M2 = np.delete(np.delete(M2, j, 0), j, 1)
                v = mi(M2)
                if best is None or v > best[0]:
                    best = (v, i, j, M2)
        _, i, j, Mx = best
        groups[i] += groups[j]
        del groups[j]
    out[len(groups)] = {u: gi for gi, g in enumerate(groups) for u in g}
    return out


def class_stream(units, part):
    out = []
    for u in units:
        if u is None:
            continue
        out.append(chr(0xF100 + part[u]) if u in part else u)
    return out


def verbose_read(lines, rng, M, langs=LANGS):
    units, det = verbose_units(lines, alpha=M["verbose_alpha"])
    sizes = sorted({lang(n).m + M["verbose_extra_classes"] for n in langs})
    parts = brown_merge(units, sizes)
    res = {}
    for name in langs:
        L = lang(name)
        size = L.m + M["verbose_extra_classes"]
        part = parts.get(size) or parts[min(parts, key=lambda s: abs(s - size))]
        cs = class_stream(units, part)
        r = read_unspaced(cs, rng, M, langs=[name], restarts=3, steps=8000)[name]
        r["part"] = part
        res[name] = r
    return units, det, res


# =============================== 3. repeating key ===============================

def page_streams(lines, spaces=False):
    out = []
    for page in lines:
        s = []
        for line in page:
            for w in line:
                s.extend(w)
                if spaces:
                    s.append(" ")
        out.append(s)
    return out


def lag_coincidence(lines, dmax=60, spaces=False):
    """kappa(d): share of positions where the sign equals the sign d places on, inside each page only."""
    hit = np.zeros(dmax + 1)
    tot = np.zeros(dmax + 1)
    for s in page_streams(lines, spaces):
        a = np.array([ord(c) for c in s])
        for d in range(1, dmax + 1):
            if len(a) > d:
                hit[d] += (a[d:] == a[:-d]).sum()
                tot[d] += len(a) - d
    return hit[1:] / np.maximum(1, tot[1:])


def kasiski(lines, p, n=3, spaces=False):
    """Share of distances between repeats of the same n-sign string (inside a page) that are multiples of p,
    over the 1/p expected by chance."""
    dists = []
    for s in page_streams(lines, spaces):
        last = {}
        for i in range(len(s) - n + 1):
            g = "".join(s[i:i + n])
            if g in last:
                dists.append(i - last[g])
            last[g] = i
    if not dists:
        return 0.0, 0
    return float(np.mean([d % p == 0 for d in dists]) * p), len(dists)


def period_from_kappa(k, pmax=30):
    base = float(np.median(k))
    scores = {}
    for p in range(2, min(pmax, len(k) // 2) + 1):
        mult = k[p - 1::p]
        rest = np.delete(k, np.arange(p - 1, len(k), p))
        scores[p] = float(mult.mean() / max(1e-9, rest.mean()))
    best = max(scores.values())
    p = min(q for q, v in scores.items() if v - 1 >= 0.9 * (best - 1)) if best > 1 else 1
    mult = k[p - 1::p]
    steady = float(np.mean(mult > base * (1 + 0.5 * (scores.get(p, 1) - 1)))) if p > 1 else 0.0
    return p, scores.get(p, 1.0), steady, base


def column_check(lines, p, spaces=False):
    """Columns of a candidate period, lined up page by page (each page's key phase is unknown), then: the
    coincidence of each column (times the number of signs) and the columns' mean sorted letter profile."""
    streams = page_streams(lines, spaces)
    signs = sorted({c for s in streams for c in s if c != " "})
    sx = {c: i for i, c in enumerate(signs)}
    n = len(signs)
    mats = []
    for s in streams:
        m = np.zeros((p, n))
        pos = 0
        for c in s:
            if c != " ":
                m[pos % p, sx[c]] += 1
            pos += 1
        mats.append(m)
    # line up: each page rotated to fit the running pool best
    order = sorted(range(len(mats)), key=lambda i: -mats[i].sum())
    pool = mats[order[0]].copy()
    rot = {order[0]: 0}
    for _ in range(2):
        for i in order[1:]:
            m = mats[i]
            best_r, best_v = 0, -1
            for r in range(p):
                mr = np.roll(m, r, axis=0)
                num = (mr * pool).sum(axis=1)
                den = np.linalg.norm(mr, axis=1) * np.linalg.norm(pool, axis=1) + 1e-9
                v = float((num / den).sum())
                if v > best_v:
                    best_v, best_r = v, r
            if i in rot:
                pool -= np.roll(m, rot[i], axis=0)
            rot[i] = best_r
            pool += np.roll(m, best_r, axis=0)
    cols = pool
    ioc = []
    for row in cols:
        t = row.sum()
        if t > 1:
            ioc.append(float((row * (row - 1)).sum() / (t * (t - 1))))
    # per-page columns (no lining up needed), unbiased
    pp = []
    for m in mats:
        for row in m:
            t = row.sum()
            if t > 5:
                pp.append(float((row * (row - 1)).sum() / (t * (t - 1))))
    prof = np.mean([cc.profile(["".join(signs[j] * int(v) for j, v in enumerate(row))]) for row in cols], axis=0)
    return {"column ioc times signs (lined up)": float(np.mean(ioc)) * n if ioc else 0.0,
            "column ioc times signs (inside pages)": float(np.mean(pp)) * n if pp else 0.0,
            "column ioc (inside pages)": float(np.mean(pp)) if pp else 0.0,
            "signs": n, "profile": prof}


def lang_guess(profile_vec, n_signs=None, wl=None):
    """Nearest shelf language by the sorted letter profile (label-free), word lengths if given, and the number of
    signs against the number of letters (soft)."""
    out = {}
    for name in LANGS:
        L = lang(name)
        d = float(np.abs(profile_vec - L.profile).sum())
        if wl is not None:
            d += float(np.abs(wl - L.wlen).sum())
        if n_signs is not None:
            d += 0.02 * abs(n_signs - L.n_letters)
        out[name] = d
    ranked = sorted(out, key=out.get)
    return {"distances": out, "best": ranked[0], "gap to second": out[ranked[1]] - out[ranked[0]]}


def period_check(lines, M):
    out = {}
    for spaces in (False, True):
        k = lag_coincidence(lines, spaces=spaces)
        p, ratio, steady, base = period_from_kappa(k)
        out["spaces counted" if spaces else "letters only"] = {"period": p, "ratio": ratio, "steady": steady,
                                                               "kappa": [round(float(x), 4) for x in k]}
    use = max(out, key=lambda kk: out[kk]["ratio"])
    p = out[use]["period"]
    spaces = use == "spaces counted"
    kr, kn = kasiski(lines, p, spaces=spaces) if p > 1 else (0.0, 0)
    res = {"by kind": out, "use": use, "period": p, "ratio": out[use]["ratio"], "steady": out[use]["steady"],
           "kasiski ratio": kr, "kasiski repeats": kn}
    if p > 1:
        col = column_check(lines, p, spaces)
        res["columns"] = {k: v for k, v in col.items() if k != "profile"}
        res["language guess"] = lang_guess(col["profile"], col["signs"])
    res["found"] = bool(p > 1 and res["ratio"] >= M["period_ratio"] and res["steady"] >= M["period_steady"]
                        and kr >= M["kasiski_ratio"])
    res["columns like a language"] = bool(res.get("columns") and
                                          res["columns"]["column ioc times signs (inside pages)"]
                                          >= M["column_lang_ioc"])
    return res


# =============================== 5. change point ===============================

def page_features(lines, key=None, L=None):
    """Per page: sign entropy, mean word length, share of words of 1-2 signs, once-only share inside the page,
    near copies inside the page, and (with a key) the share of decoded words (3+) found in the shelf."""
    rows = []
    rng = np.random.default_rng(3)
    for page in lines:
        ws = [w for line in page for w in line]
        if not ws:
            rows.append(None)
            continue
        sc = Counter("".join(ws))
        f = [entropy(sc.values()), float(np.mean([len(w) for w in ws])),
             float(np.mean([len(w) <= 2 for w in ws])), hapax_share(ws) * len(set(ws)) / len(ws),
             near_copy(ws, rng)]
        if key is not None and L is not None:
            f.append(cc.found_share(decode_words(ws, key), L.vocab))
        rows.append(f)
    return rows


def _split_stat(X):
    """Best single break: sum over features of squared two-sample t statistics."""
    P = len(X)
    best, at = 0.0, None
    for k in range(4, P - 3):
        a, b = X[:k], X[k:]
        sp = ((a - a.mean(axis=0)) ** 2).sum(axis=0) + ((b - b.mean(axis=0)) ** 2).sum(axis=0)
        sp = sp / (P - 2)                       # pooled variance: stable with short segments
        se = np.sqrt(sp * (1 / len(a) + 1 / len(b))) + 1e-9
        t = (a.mean(axis=0) - b.mean(axis=0)) / se
        s = float((np.minimum(np.abs(t), 12.0) ** 2).sum())
        if s > best:
            best, at = s, k
    return best, at


def change_point(rows, rng, shuffles=200):
    keep = [r for r in rows if r is not None]
    if len(keep) < 8:
        return {"pages": len(keep), "note": "too few pages"}
    raw = np.array(keep, dtype=float)
    X = (raw - raw.mean(axis=0)) / (raw.std(axis=0) + 1e-9)
    real, at = _split_stat(X)
    null = []
    for _ in range(shuffles):
        null.append(_split_stat(X[rng.permutation(len(X))])[0])
    null = np.array(null)
    a, b = X[:at], X[at:]
    return {"pages": len(X), "stat": real, "split after": at, "p": float((1 + (null >= real).sum()) / (1 + shuffles)),
            "z": float((real - null.mean()) / (null.std() + 1e-9)),
            "feature shift (sd units)": [round(float(v), 2) for v in (a.mean(axis=0) - b.mean(axis=0))],
            "feature shift (raw)": [round(float(v), 3) for v in (raw[:at].mean(axis=0) - raw[at:].mean(axis=0))]}


# =============================== numbers ===============================

def double_share(words):
    pairs = [(a, b) for w in words for a, b in zip(w, w[1:])]
    return sum(a == b for a, b in pairs) / max(1, len(pairs))


def inword_info(words):
    return cc.mutual_info((a, b) for w in words for a, b in zip(w, w[1:]))


def monotone_share(words):
    from itertools import combinations
    prec = Counter()
    for w in words:
        for i, j in combinations(range(len(w)), 2):
            if w[i] != w[j]:
                prec[(w[i], w[j])] += 1
    signs = {s for pair in prec for s in pair}
    wins = {s: sum(prec[(s, t)] - prec[(t, s)] for t in signs) for s in signs}
    rank = {s: r for r, s in enumerate(sorted(signs, key=wins.get, reverse=True))}
    agree = sum(c for (a, b), c in prec.items() if rank[a] < rank[b])
    total = sum(prec.values())
    return agree / total if total else 0.0


def _js(c1, c2):
    keys = set(c1) | set(c2)
    p = np.array([c1.get(k, 0) for k in keys], dtype=float) + 0.5
    q = np.array([c2.get(k, 0) for k in keys], dtype=float) + 0.5
    p, q = p / p.sum(), q / q.sum()
    mm = (p + q) / 2
    return float(0.5 * (p * np.log2(p / mm)).sum() + 0.5 * (q * np.log2(q / mm)).sum())


def numbers_check(words, M):
    signs = Counter("".join(words))
    total = sum(signs.values())
    run, n99 = 0, 0
    for _, c in signs.most_common():
        run += c
        n99 += 1
        if run >= 0.99 * total:
            break
    multi = [w for w in words if len(w) >= 2]
    r = {"signs covering 99%": n99, "monotone share": monotone_share(words[:6000]),
         "double share": double_share(words), "in-word info": inword_info(words),
         "first-sign skew": _js(Counter(w[0] for w in multi), Counter(c for w in multi for c in w[1:])),
         "hapax share": hapax_share(words)}
    additive = (r["monotone share"] >= M["numbers_monotone"] and r["double share"] >= M["numbers_double"]) or         (r["monotone share"] >= M["numbers_monotone_accounts"] and r["double share"] >= M["numbers_double_accounts"])
    place = r["in-word info"] <= M["numbers_inword_info"] and r["first-sign skew"] >= M["numbers_lead_js"]
    r["kind"] = "adding (signs in a fixed order)" if additive else "place-value (digits independent, no leading zero)" \
        if place else None
    r["found"] = bool(n99 <= M["numbers_max_signs"] and M["numbers_hapax"] <= r["hapax share"] <= M["numbers_hapax_max"]
                      and (additive or place))
    return r


# =============================== list ===============================

def list_check(plain, L, nums, M):
    """A list read in a language, without any catalogue word list (the only one in data/ is a benchmark source):
    the reading is clearly of the language letter by letter (words found well above the null), yet the language's
    commonest words are nearly absent and short words that are not in the word list come back again and again
    (abbreviations), and long words do repeat (a catalogue repeats its names; a letter chain does not)."""
    fs = nums["function share"]
    short_unknown = Counter(w for w in plain if 2 <= len(w) <= 5 and w not in L.wc)
    top_unknown = sum(v for _, v in short_unknown.most_common(15)) / max(1, len(plain))
    r = {"function share": fs, "own function share": lang_controls(L)["own function share"],
         "repeated unknown short words": top_unknown, "found": nums["found"], "null found": nums.get("null found"),
         "long repeat": nums.get("long repeat")}
    r["list"] = bool(fs <= M["list_function_max"] and top_unknown >= M["list_abbrev_min"] and
                     nums["found"] >= M["list_found_min"] and nums["found"] - nums.get("null found", 0) >=
                     M["list_margin"] and (nums.get("long repeat") or 0) >= M["list_long_repeat"])
    return r


# =============================== letters shuffled inside words ===============================

def anagram_solve(words, L, rng, restarts=2, steps=2500, max_words=3000):
    """As any_cipher_checks.anagram_solve (sorted-letter word types scored by the shelf's sorted-letter counts),
    but returns the key, so any part of the file can be read with it."""
    words = words[:max_words]
    signs, sid = cc.word_codes(words)
    types = Counter(tuple(sorted(sid[c] for c in w)) for w in words)
    tlist = list(types.items())
    n, m = len(signs), L.m
    letters, anag = L.letters, L.anag

    def score(key):
        tot = 0.0
        for t, c in tlist:
            tot += c * math.log1p(anag.get("".join(sorted(letters[key[i]] for i in t)), 0))
        return tot
    key, _ = cc._climb(n, m, score, rng, restarts, steps, n > m, [i % m for i in range(n)])
    kd = {s: letters[key[sid[s]]] for s in signs}
    return kd


def anagram_read(words, kd, L):
    sorted_plain = ["".join(sorted(kd.get(c, "?") for c in w)) for w in words]
    read = [L.anag_best.get(s, s) for s in sorted_plain]
    long = [(s, w) for s, w in zip(sorted_plain, words) if len(w) >= cc.MIN_LEN]
    found = sum(s in L.anag for s, _ in long) / max(1, len(long))
    return read, found


def verbose_decode(lines_start, det, part, key, L):
    """Read the start of a file with a verbose solution found on the explore pages (units, merged classes, key)."""
    units = []
    for st, sp in _streams(lines_start):
        segs = _viterbi(st, sp, det["lp"], det["K"], det["bonus"][0], det["bonus"][1], det["floor"])
        units.extend(st[a:b] for a, b in segs)
    cs = class_stream(units, part)
    text = "".join(key.get(c, "?") for c in cs)
    return cc.coverage(text, L)[1]
