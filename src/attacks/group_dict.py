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


def segment_words(words, maxlen=3, lams=(0.5, 1.0, 2.0, 4.0), min_count=2, info=None):
    """Like segment, but for text with word gaps: `words` is a list of words, each a list of signs. Each word is cut
    on its own (no group crosses a word gap) with ONE dictionary shared by all words. Returns a list of words, each
    a list of group tuples."""
    words = [list(w) for w in words if len(w)]
    flat = _segment_pieces(words, maxlen, lams, min_count, info)
    return _split_back(flat, words)


def _split_back(flat, words):
    out, k = [], 0
    for w in words:
        gw, n = [], 0
        while n < len(w):
            gw.append(flat[k]); n += len(flat[k]); k += 1
        out.append(gw)
    return out


def _segment_pieces(seqs, maxlen, lams, min_count, info):
    singles = {(s,) for seq in seqs for s in seq}
    nsigns = len(singles)
    grams = collections.Counter()
    for seq in seqs:
        for L in range(1, maxlen + 1):
            for i in range(len(seq) - L + 1):
                grams[tuple(seq[i:i + L])] += 1
    init = {w: c for w, c in grams.items() if c >= min_count or len(w) == 1}
    results = []
    for lam in lams:
        cut = _learn(seqs, maxlen, lam, init, singles, nsigns)
        dl, dic, text = description_length(cut, nsigns, maxlen)
        results.append((dl, lam, cut, dic, text))
    best = min(results, key=lambda r: r[0])
    if info is not None:
        info["settings"] = [dict(lam=r[1], dl=round(r[0]), dict_bits=round(r[3]), text_bits=round(r[4]),
                                 dict_size=len(set(r[2]))) for r in results]
        info["chosen_lam"] = best[1]
        info["dict_size"] = len(set(best[2]))
    return best[2]


def boundaries(units):
    out, k = set(), 0
    for u in units:
        k += len(u); out.add(k)
    return out
