"""Approach B: learn a dictionary of sign groups from the sign stream alone, with no language model.

This is the classic unsupervised word-cutting problem, solved by shortest total description (minimum description
length): the cost of writing down the dictionary plus the cost of writing the stream with it.

  1. Start with every run of 1 to `maxlen` signs that occurs at least twice, weighted by how often it occurs.
  2. Repeat: cut the stream by dynamic programming so the product of group chances is highest (Viterbi); re-count
     the groups from that cut; drop groups that are never used.
  3. Then drop groups whose dictionary cost (times the penalty `lam`) is more than the extra text cost of writing
     their uses with other groups. Go back to 2 until nothing more is dropped.
  4. Do this for a few penalty settings and keep the result with the shortest TRUE description (penalty 1).
     The choice never looks at any language or at the answer.

Single signs are always kept, so any stream can be cut.
"""
import collections, math

INF = float("inf")


def _viterbi(seq, cost, maxlen):
    """cost: group -> bits. Returns the cheapest cut as a list of groups."""
    n = len(seq)
    best = [0.0] + [INF] * n
    back = [0] * (n + 1)
    for j in range(1, n + 1):
        bj = INF; bl = 0
        for L in range(1, min(maxlen, j) + 1):
            c = cost.get(tuple(seq[j - L:j]))
            if c is None:
                continue
            v = best[j - L] + c
            if v < bj:
                bj = v; bl = L
        best[j] = bj; back[j] = bl
    out = []; j = n
    while j > 0:
        L = back[j]; out.append(tuple(seq[j - L:j])); j -= L
    out.reverse()
    return out


def _costs(counts):
    n = sum(counts.values())
    return {w: -math.log2(c / n) for w, c in counts.items() if c > 0}


def entry_bits(w, nsigns, ntokens, maxlen):
    """Bits to write one dictionary entry: its signs, its length, and its chance (half log2 N, the usual rule)."""
    return len(w) * math.log2(nsigns) + math.log2(maxlen) + 0.5 * math.log2(max(ntokens, 2))


def description_length(cut, nsigns, maxlen, lam=1.0):
    counts = collections.Counter(cut)
    n = len(cut)
    text = -sum(c * math.log2(c / n) for c in counts.values())
    dic = sum(entry_bits(w, nsigns, n, maxlen) for w in counts)
    return lam * dic + text, dic, text


def _cut_all(seqs, cost, maxlen):
    """Cut each piece (word) on its own with the same costs; returns one flat list of groups."""
    out = []
    for s in seqs:
        out.extend(_viterbi(s, cost, maxlen))
    return out


def _hard_em(seqs, counts, maxlen, singles, rounds=30):
    cut = None
    for _ in range(rounds):
        cost = _costs(counts)
        for s in singles:                          # single signs always available (rare ones cost a lot)
            cost.setdefault(s, -math.log2(0.5 / max(sum(counts.values()), 1)))
        new = _cut_all(seqs, cost, maxlen)
        if new == cut:
            break
        cut = new
        counts = collections.Counter(cut)
    return cut, counts


def _learn(seqs, maxlen, lam, init, singles, nsigns, max_passes=60, batch=0.25):
    counts = collections.Counter(init)
    cut, counts = _hard_em(seqs, counts, maxlen, singles)
    for _ in range(max_passes):
        n = len(cut)
        cost = _costs(counts)
        for s in singles:
            cost.setdefault(s, -math.log2(0.5 / n))
        gains = []
        for w, c in counts.items():
            if len(w) == 1:
                continue
            alt = dict(cost); del alt[w]
            sub = _viterbi(list(w), alt, maxlen)            # best way to write w with the other groups
            extra = c * (sum(alt[u] for u in sub) - cost[w])
            g = lam * entry_bits(w, nsigns, n, maxlen) - extra
            if g > 0:
                gains.append((g, w))
        if not gains:
            break
        gains.sort(reverse=True)
        drop = [w for _, w in gains[:max(1, int(len(gains) * batch))]]
        for w in drop:
            del counts[w]
        cut, counts = _hard_em(seqs, counts, maxlen, singles)
    return cut


def segment(seq, maxlen=3, lams=(0.5, 1.0, 2.0, 4.0), min_count=2, info=None):
    """Cut a sign stream into groups of 1..maxlen signs. Returns a list of tuples.

    If `info` is a dict, it is filled with the description length and dictionary size for each penalty setting and
    the chosen one."""
    return _segment_pieces([list(seq)], maxlen, lams, min_count, info)


def segment_words(words, maxlen=3, lams=(0.5, 1.0, 2.0, 4.0), min_count=2, info=None, noise=False, **noise_opts):
    """Like segment, but for text with word gaps: `words` is a list of words, each a list of signs. Each word is cut
    on its own (no group crosses a word gap) with ONE dictionary shared by all words. Returns a list of words, each
    a list of group tuples.

    noise=True adds a copying-error stage (see _noisy_phase): a stretch of signs may be read as a dictionary group
    that differs from it in one sign, at a cost in bits set by an error rate learned from the text. The returned
    groups are then the dictionary groups READ (the corrected ones), which have the same lengths as the stretches.
    noise=False (the default) gives exactly the old behaviour."""
    words = [list(w) for w in words if len(w)]
    flat = _segment_pieces(words, maxlen, lams, min_count, info, noise, noise_opts)
    return _split_back(flat, words)


def _split_back(flat, words):
    out, k = [], 0
    for w in words:
        gw, n = [], 0
        while n < len(w):
            gw.append(flat[k]); n += len(flat[k]); k += 1
        out.append(gw)
    return out


def _segment_pieces(seqs, maxlen, lams, min_count, info, noise=False, noise_opts=None):
    singles = {(s,) for seq in seqs for s in seq}
    nsigns = len(singles)
    grams = collections.Counter()
    for seq in seqs:
        for L in range(1, maxlen + 1):
            for i in range(len(seq) - L + 1):
                grams[tuple(seq[i:i + L])] += 1
    init = {w: c for w, c in grams.items() if c >= min_count or len(w) == 1}
    results = []
    noise_opts = dict(noise_opts or {})
    cross = noise_opts.pop("cross_starts", False)
    base_cuts = [(lam, _learn(seqs, maxlen, lam, init, singles, nsigns)) for lam in lams]
    for lam, cut in base_cuts:
        if noise:
            # restarts: with cross_starts, the error stage at this penalty also starts from every other penalty's cut
            starts = base_cuts if cross else [(lam, cut)]
            best_run = None
            for _, c0 in starts:
                run = _noisy_phase(seqs, c0, maxlen, lam, singles, nsigns, **noise_opts)
                if best_run is None or run[1] < best_run[1]:
                    best_run = run
            cut, dl, dic, text, perr = best_run
            if info is not None:
                info.setdefault("error_rate", {})[lam] = perr
        else:
            dl, dic, text = description_length(cut, nsigns, maxlen)
        results.append((dl, lam, cut, dic, text))
    best = min(results, key=lambda r: r[0])
    if info is not None:
        info["settings"] = [dict(lam=r[1], dl=round(r[0]), dict_bits=round(r[3]), text_bits=round(r[4]),
                                 dict_size=len(set(r[2]))) for r in results]
        info["chosen_lam"] = best[1]
        info["dict_size"] = len(set(best[2]))
    return best[2]


# ---- copying-error stage ------------------------------------------------------------------------------------------

def _mismatch_bits(p, nsigns):
    """Extra bits to say 'this sign was miscopied as that one' instead of 'copied right'."""
    return math.log2((1 - p) * max(nsigns - 1, 1) / p)


def _span_table(spans, cost, maxlen, ebits, max_mis):
    """For each distinct stretch of signs: the cheapest reading (bits, group read, mismatches). Exact entries first;
    for stretches of 2+ signs, also any entry of the same length that differs in at most max_mis signs."""
    by_len = collections.defaultdict(list)
    for g, c in cost.items():
        by_len[len(g)].append((g, c))
    table = {}
    for sp in spans:
        c = cost.get(sp)
        best = (c, sp, 0) if c is not None else (INF, None, 0)
        if len(sp) >= 2:
            for g, cg in by_len[len(sp)]:
                m = sum(a != b for a, b in zip(g, sp))
                if 0 < m <= max_mis:
                    v = cg + m * ebits
                    if v < best[0]:
                        best = (v, g, m)
        if best[1] is not None:
            table[sp] = best
    return table


def _viterbi_table(seq, table, maxlen):
    n = len(seq)
    best = [0.0] + [INF] * n
    back = [None] * (n + 1)
    for j in range(1, n + 1):
        bj = INF; bb = None
        for L in range(1, min(maxlen, j) + 1):
            t = table.get(tuple(seq[j - L:j]))
            if t is None:
                continue
            v = best[j - L] + t[0]
            if v < bj:
                bj = v; bb = (L, t[1], t[2])
        best[j] = bj; back[j] = bb
    out = []; mis = 0; j = n
    while j > 0:
        L, g, m = back[j]; out.append(g); mis += m; j -= L
    out.reverse()
    return out, mis


def _noisy_cut(seqs, counts, singles, maxlen, p, nsigns, spans, max_mis, rounds=15, p_floor=1e-3):
    read = None; mis = 0
    total = sum(len(s) for s in seqs)
    for _ in range(rounds):
        cost = _costs(counts)
        for s in singles:
            cost.setdefault(s, -math.log2(0.5 / max(sum(counts.values()), 1)))
        table = _span_table(spans, cost, maxlen, _mismatch_bits(p, nsigns), max_mis)
        new = []; mis = 0
        for s in seqs:
            r, m = _viterbi_table(s, table, maxlen); new.extend(r); mis += m
        p = min(max(mis / total, p_floor), 0.2)
        if new == read:
            break
        read = new
        counts = collections.Counter(read)
    return read, counts, p, mis


def noisy_description_length(read, mis, total_signs, p, nsigns, maxlen, lam=1.0):
    dl, dic, text = description_length(read, nsigns, maxlen, lam)
    noise = mis * _mismatch_bits(p, nsigns) - total_signs * math.log2(1 - p)
    return dl + noise, dic, text + noise


def _compounds(counts, min_part):
    """Groups that are two other groups joined end to end, where both parts are also used on their own at least
    min_part times. In a code where no group is the start of another (prefix-free), a real group is never like this,
    so such a group is most likely two real groups that often stand side by side."""
    out = []
    for w in counts:
        for k in range(1, len(w)):
            u, v = w[:k], w[k:]
            if counts.get(u, 0) >= min_part and counts.get(v, 0) >= min_part:
                out.append(w); break
    return out


def _noisy_phase(seqs, cut, maxlen, lam, singles, nsigns, p0=0.01, max_mis=1, max_passes=40, batch=0.25,
                 min_keep=1, split_compounds=0, p_floor=1e-3):
    """Start from a cut, then alternate (a) re-reading every word allowing one miscopied sign per group, with the
    error rate re-estimated from the reading, and (b) dropping dictionary groups whose entry costs (times lam) more
    than reading their uses another way (other groups, or a near-identical group with a miscopied sign) would cost.
    Returns (reading, description length at penalty 1, dictionary bits, text bits incl. errors, error rate)."""
    spans = {tuple(s[i:i + L]) for s in seqs for L in range(1, maxlen + 1) for i in range(len(s) - L + 1)}
    total = sum(len(s) for s in seqs)
    counts = collections.Counter(g for g in cut)
    counts = collections.Counter({g: c for g, c in counts.items() if c >= min_keep or len(g) == 1})
    read, counts, p, mis = _noisy_cut(seqs, counts, singles, maxlen, p0, nsigns, spans, max_mis, p_floor=p_floor)
    for _ in range(max_passes):
        n = len(read)
        cost = _costs(counts)
        for s in singles:
            cost.setdefault(s, -math.log2(0.5 / n))
        ebits = _mismatch_bits(p, nsigns)
        gains = []
        for w, c in counts.items():
            if len(w) == 1:
                continue
            alt = dict(cost); del alt[w]
            sub_table = _span_table({tuple(w[i:i + L]) for L in range(1, maxlen + 1) for i in range(len(w) - L + 1)},
                                    alt, maxlen, ebits, max_mis)
            alt_bits = _reading_bits(list(w), sub_table, maxlen)   # best other way to write w
            extra = c * (alt_bits - cost[w])
            g = lam * entry_bits(w, nsigns, n, maxlen) - extra
            if g > 0:
                gains.append((g, w))
        if not gains:
            comp = _compounds(counts, split_compounds) if split_compounds else []
            if not comp:
                break
            for w in comp:
                del counts[w]
            read, counts, p, mis = _noisy_cut(seqs, counts, singles, maxlen, p, nsigns, spans, max_mis, p_floor=p_floor)
            continue
        gains.sort(reverse=True)
        for _, w in gains[:max(1, int(len(gains) * batch))]:
            del counts[w]
        read, counts, p, mis = _noisy_cut(seqs, counts, singles, maxlen, p, nsigns, spans, max_mis, p_floor=p_floor)
    dl, dic, text = noisy_description_length(read, mis, total, p, nsigns, maxlen)
    return read, dl, dic, text, p


def _reading_bits(seq, table, maxlen):
    n = len(seq)
    best = [0.0] + [INF] * n
    for j in range(1, n + 1):
        for L in range(1, min(maxlen, j) + 1):
            t = table.get(tuple(seq[j - L:j]))
            if t is not None and best[j - L] + t[0] < best[j]:
                best[j] = best[j - L] + t[0]
    return best[n]


def boundaries(units):
    out, k = set(), 0
    for u in units:
        k += len(u); out.add(k)
    return out
