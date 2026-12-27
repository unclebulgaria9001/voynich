"""Zodiac crib test: the fixed choices and the search. Used by the planted proof and by the one real run.

The question: is there ONE sign-for-letter table, the same on every open zodiac page, under which many pages contain
a name tied to their own sign (sign name, month, ruling planet) among their words, more than when the pages are
given the wrong signs?

A page "matches" a name if one of its words has exactly the same pattern of repeated signs as the name has of
repeated letters (same length, same places repeat). Each such word-name pair fixes part of a table (sign -> letter).
Two pairs agree if no sign gets two letters and no letter gets two signs. The score is the largest set of pages, one
pair per SIGN, that all agree (K signs, at most 5: the two Aries pages count as one sign, matched if either page
matches), with ties broken first by whether the second Aries page matches too, then by the letters fixed. Each name may be used once only, so one common word
cannot match the same planet name on three pages for free. That is a largest "clique" in a graph whose points are
word-name pairs, one point per sign at most.

Families:
  a  plain substitution: one sign for one letter, fixed across all pages.
  b  the same, but vowels (a e i o u y) are not written: names are matched by their consonants only.
  c  the same as a, but one class of letters may share one sign (eight fixed classes, the search picks the best).
"""
import random
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from zodiac_cribs import (LANGUAGES, MERGE_CLASSES, OPEN_PAGES, PLANET_TWIN, SIGNS, family_names)

SEED = 20261227
FAMILIES = ("a", "b", "c")
UNITS = ("labels", "all")          # labels only; labels plus ring text
N_WORD_SHUFFLES = 4000             # real run, the MAIN null: words moved between pages (same length only)
N_SIGN_SHUFFLES = 1000             # real run, the CHECK: pages given the wrong signs
ALPHA = 0.05                       # Holm, across every counted run, on the main null's p
SIGN_CHECK = 0.05                  # the wrong-sign p must also be at most this
MIN_SIGNS = 3                      # the best table must fit at least 3 of the 5 signs (so at least 3 pages)
POWER_NEEDED = 0.6                 # planted power with names on all pages, below this = "cannot tell"
N_RUNS = len(LANGUAGES) * len(FAMILIES) * len(UNITS)
SLOTS = tuple(dict.fromkeys(OPEN_PAGES.values()))       # the 5 signs on open pages, in page order
PAGES = tuple(OPEN_PAGES)


def pattern(seq):
    first = {}
    return tuple(first.setdefault(x, len(first)) for x in seq)


def units_of(page, unit):
    """page: {"labels": [[word, ...] per label line], "ring": [word, ...]}; a word is a tuple of signs.
    Label unit: every label word, plus each label line of 2 or more words joined into one."""
    out = []
    for line in page["labels"]:
        out.extend(line)
        if len(line) > 1:
            out.append(tuple(s for w in line for s in w))
    if unit == "all":
        out.extend(page["ring"])
    return out


class Graph:
    """All word-name pairs for one language, family, unit and merge class, over all 12 signs' lists."""

    def __init__(self, page_words, lang, family, merge=None):
        self.signs_of = {}                      # name -> set of signs whose list holds it
        for s in SIGNS:
            for n in family_names(lang, s, family, merge):
                self.signs_of.setdefault(n, set()).add(s)
        by_pat = {}
        for n in self.signs_of:
            by_pat.setdefault(pattern(n), []).append(n)
        vocab = sorted({w for ws in page_words.values() for w in ws}, key=lambda w: (len(w), w))
        sign_id, nodes = {}, []
        self.word_sign_bits = {}                # word -> {sign: bitset of its nodes}
        for w in vocab:
            for n in by_pat.get(pattern(w), ()):
                pairs = sorted({(sign_id.setdefault(a, len(sign_id)), ord(b) - 97) for a, b in zip(w, n)})
                idx = len(nodes)
                nodes.append((w, n, tuple(pairs)))
                d = self.word_sign_bits.setdefault(w, {})
                for s in self.signs_of[n]:
                    d[s] = d.get(s, 0) | (1 << idx)
        self.nodes = nodes
        self.weight = [1000 + len(p) for _w, _n, p in nodes]
        self.adj, self.adj_full, self.name_bits = self._adjacency(nodes, len(sign_id))

    @staticmethod
    def _adjacency(nodes, n_signs):
        """adj: agree AND different names (each name used once). adj_full: agree only (used for the second page
        of the same sign, which may repeat the first page's name). name_bits: name -> bitset of its nodes."""
        n = len(nodes)
        if n == 0:
            return [], [], {}
        names = {}
        name_id = np.array([names.setdefault(nm, len(names)) for _w, nm, _p in nodes])
        name_bits = {}
        for i, (_w, nm, _p) in enumerate(nodes):
            name_bits[nm] = name_bits.get(nm, 0) | (1 << i)
        S = np.zeros((n, n_signs), np.float32)
        L = np.zeros((n, 26), np.float32)
        P = np.zeros((n, n_signs * 26), np.float32)
        for i, (_w, _n, pairs) in enumerate(nodes):
            for a, b in pairs:
                S[i, a] = 1
                L[i, b] = 1
                P[i, a * 26 + b] = 1
        adj, adj_full = [], []
        for lo in range(0, n, 800):
            hi = min(n, lo + 800)
            ps = P[lo:hi] @ P.T
            ok = ((S[lo:hi] @ S.T) == ps) & ((L[lo:hi] @ L.T) == ps)
            packed = np.packbits(ok, axis=1, bitorder="little")
            adj_full.extend(int.from_bytes(row.tobytes(), "little") for row in packed)
            ok &= name_id[lo:hi, None] != name_id[None, :]          # each name used once only
            packed = np.packbits(ok, axis=1, bitorder="little")
            adj.extend(int.from_bytes(row.tobytes(), "little") for row in packed)
        return adj, adj_full, name_bits

    def groups(self, page_words, assignment):
        """assignment: page -> sign. Returns one bitset per PAGE, in PAGES order: the pairs that page may use,
        from its words and the names of the sign it is given."""
        out = []
        for p in PAGES:
            s = assignment[p]
            g = 0
            for w in page_words[p]:
                d = self.word_sign_bits.get(w)
                if d:
                    g |= d.get(s, 0)
            out.append(g)
        return out


def _bits(x):
    while x:
        b = x & -x
        yield b.bit_length() - 1
        x ^= b


SECOND_PAGE = 100       # score for matching the second page of a sign already matched (the two Aries pages)


def best_clique(graph, groups, target=None):
    """Best agreeing set. Score: 1000 + letters for each SIGN matched (on either of its pages), plus 100 when the
    second page of the same sign is matched too (it may repeat the first page's name). Each name is otherwise used
    once. Returns (score, chosen node per page in PAGES order, or None).
    With target: stop as soon as a set scoring >= target is found; the score returned is then only good for
    'reached or not'."""
    adj, full_adj, wt, nb, nodes = graph.adj, graph.adj_full, graph.weight, graph.name_bits, graph.nodes
    gmax = [max((wt[i] for i in _bits(g)), default=0) for g in groups]
    slot_of = [SLOTS.index(OPEN_PAGES[p]) for p in PAGES]
    # visit order: slots by fewest pairs, the two pages of a slot one after the other
    slot_size = {}
    for i, g in enumerate(groups):
        slot_size[slot_of[i]] = slot_size.get(slot_of[i], 0) + bin(g).count("1")
    order = sorted(range(len(PAGES)), key=lambda i: (slot_size[slot_of[i]], slot_of[i], i))
    n = len(order)
    best = [0, [None] * n]
    chosen = [None] * n
    everything = (1 << len(wt)) - 1

    def rec(k, alive, score, done_slots, last):
        # last: (slot, node, alive before that node) for the page just before, if it was the slot's first page
        if target is not None and best[0] >= target:
            return
        if k == n:
            if score > best[0]:
                best[0], best[1] = score, chosen.copy()
            return
        ub = score
        seen = set(done_slots)
        for j in order[k:]:
            if slot_of[j] in seen:
                ub += SECOND_PAGE
            elif groups[j] & alive or (last and last[0] == slot_of[j]):
                ub += gmax[j]
                seen.add(slot_of[j])
        if ub <= best[0] or (target is not None and ub < target):
            return
        i = order[k]
        sl = slot_of[i]
        if sl in done_slots:                        # second page of a sign already matched
            cand = groups[i] & alive
            if last and last[0] == sl:
                v, before = last[1], last[2]
                cand |= groups[i] & before & full_adj[v] & nb[nodes[v][1]]
            for u in _bits(cand):
                chosen[i] = u
                rec(k + 1, alive & adj[u], score + SECOND_PAGE, done_slots, None)
                if target is not None and best[0] >= target:
                    return
            chosen[i] = None
            rec(k + 1, alive, score, done_slots, None)
            return
        cand = groups[i] & alive
        for v in sorted(_bits(cand), key=lambda v: -wt[v]):
            chosen[i] = v
            rec(k + 1, alive & adj[v], score + wt[v], done_slots | {sl}, (sl, v, alive))
            if target is not None and best[0] >= target:
                return
        chosen[i] = None
        rec(k + 1, alive, score, done_slots, None)

    rec(0, everything, 0, frozenset(), None)
    return best[0], best[1]


class Run:
    """One counted run: a language, a family and a unit, on a set of six pages (real or planted)."""

    def __init__(self, pages, lang, family, unit):
        self.pages, self.lang, self.family, self.unit = pages, lang, family, unit
        self.page_words = {p: units_of(pages[p], unit) for p in PAGES}
        merges = MERGE_CLASSES if family == "c" else (None,)
        self.graphs = [Graph(self.page_words, lang, family, m) for m in merges]
        self.true = dict(OPEN_PAGES)

    def score(self, assignment, page_words=None, target=None):
        pw = page_words or self.page_words
        top, top_choice, top_g = 0, None, None
        for g in self.graphs:
            groups = g.groups(pw, assignment)
            sc, ch = best_clique(g, groups, target)
            if sc > top:
                top, top_choice, top_g = sc, ch, g
            if target is not None and top >= target:
                break
        return top, top_choice, top_g

    def describe(self, assignment, page_words=None):
        """Counts only: score, pages matched, signs covered, letters fixed. Never the table or the words."""
        sc, ch, g = self.score(assignment, page_words)
        if not sc:
            return {"score": 0, "signs matched": 0, "pages matched": 0, "matched pages": [], "letters fixed": 0}
        matched, pairs, slots = [], set(), set()
        for p, v in zip(PAGES, ch):
            if v is None:
                continue
            pairs.update(g.nodes[v][2])
            matched.append(p)
            slots.add(OPEN_PAGES[p])
        return {"score": sc, "signs matched": len(slots), "pages matched": len(matched),
                "matched pages": matched, "letters fixed": len(pairs)}


def wrong_assignments(rng, n):
    """n random ways to give each open sign a WRONG sign (not itself, not its planet twin), distinct signs."""
    out = []
    while len(out) < n:
        pick = rng.sample(SIGNS, len(SLOTS))
        if all(s != t and s != PLANET_TWIN[t] for s, t in zip(pick, SLOTS)):
            m = dict(zip(SLOTS, pick))
            out.append({p: m[OPEN_PAGES[p]] for p in PAGES})
    return out


def length_class(w):
    return min(max(len(w), 2), 8)


def shuffled_words(rng, pages, unit):
    """Move words between the six pages, but only between places holding a word of the SAME length (in signs;
    lengths of 8 or more count as one length, and 1 counts with 2, so a long name can still move), and labels only
    with labels, ring words only with ring words. Every page keeps its label lines, its counts and
    its exact mix of word lengths; only which word of each length sits where changes. Joined label lines are
    rebuilt from the moved words."""
    lab_pos, ring_pos = {}, {}
    for p in PAGES:
        for li, line in enumerate(pages[p]["labels"]):
            for wi, w in enumerate(line):
                lab_pos.setdefault(length_class(w), []).append((p, li, wi))
        if unit == "all":
            for wi, w in enumerate(pages[p]["ring"]):
                ring_pos.setdefault(length_class(w), []).append((p, wi))
    new = {p: {"labels": [list(l) for l in pages[p]["labels"]], "ring": list(pages[p]["ring"])} for p in PAGES}
    for pos in lab_pos.values():
        words = [pages[p]["labels"][li][wi] for p, li, wi in pos]
        rng.shuffle(words)
        for (p, li, wi), w in zip(pos, words):
            new[p]["labels"][li][wi] = w
    for pos in ring_pos.values():
        words = [pages[p]["ring"][wi] for p, wi in pos]
        rng.shuffle(words)
        for (p, wi), w in zip(pos, words):
            new[p]["ring"][wi] = w
    return {p: units_of(new[p], unit) for p in PAGES}


def p_sign(run, real_score, n, rng, stop_after=None):
    """Share of wrong-sign shuffles scoring at least the real score, (1 + count) / (1 + n).
    stop_after: stop early once count exceeds this (the answer is then only 'above the mark')."""
    count = done = 0
    for a in wrong_assignments(rng, n):
        sc, _c, _g = run.score(a, target=real_score)
        done += 1
        if sc >= real_score:
            count += 1
            if stop_after is not None and count > stop_after:
                break
    return (1 + count) / (1 + n), count, done


def p_word(run, real_score, n, rng, stop_after=None):
    count = done = 0
    for _ in range(n):
        pw = shuffled_words(rng, run.pages, run.unit)
        sc, _c, _g = run.score(run.true, page_words=pw, target=real_score)
        done += 1
        if sc >= real_score:
            count += 1
            if stop_after is not None and count > stop_after:
                break
    return (1 + count) / (1 + n), count, done


def holm(pvals, alpha=ALPHA):
    """pvals: {name: p}. Returns {name: passes}, Holm step-down."""
    names = sorted(pvals, key=lambda k: pvals[k])
    m = len(names)
    res = {k: False for k in names}
    for i, k in enumerate(names):
        if pvals[k] <= alpha / (m - i):
            res[k] = True
        else:
            break
    return res


def real_pages():
    """The six open zodiac pages as sign tuples. Used ONLY by the real run (zodiac_real.py)."""
    from loader import glyphs, load
    out = {}
    for p in load():
        if p.name in OPEN_PAGES:
            out[p.name] = {"labels": [tuple(tuple(glyphs(w)) for w in l.words)
                                      for l in p.lines if l.kind[:1] == "L" and l.words],
                           "ring": [tuple(glyphs(w)) for l in p.lines if l.kind[:1] != "L" for w in l.words]}
    for p in out:
        out[p]["labels"] = [list(l) for l in out[p]["labels"]]
    assert set(out) == set(OPEN_PAGES), sorted(out)
    return out


def real_shape():
    """Structure only, for the planted proof: per page, label lines as lists of word lengths, ring word lengths."""
    from loader import glyphs, load
    out = {}
    for p in load():
        if p.name in OPEN_PAGES:
            out[p.name] = {"labels": [[len(glyphs(w)) for w in l.words] for l in p.lines
                                      if l.kind[:1] == "L" and l.words],
                           "ring": [len(glyphs(w)) for l in p.lines if l.kind[:1] != "L" for w in l.words]}
    assert set(out) == set(OPEN_PAGES)
    return out
