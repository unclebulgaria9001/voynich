"""Round 17 wheel search (WHEEL-PLAN.md): the frozen search, chance tests and reading rules.

Families searched (kept after the planted proof decides; see the plan):
  A  folio 67r2, two sets of 12 labels round the wheel; candidate lists = month and zodiac names (24 lists)
  C  folio 68r1 (29 labels) and 68r2 (24 labels); candidate lists = number words, numerals and weekday names (25)

Mapping types (fixed):
  T1  simple substitution: one sign (from a declared inventory) always stands for one letter and back. Score = the
      largest set of labels that can all be read as their aligned list words under ONE such code (a clique of
      pairwise-consistent matches), plus 0.001 for each sign the code fixes (tie-break).
  T2  pattern form: labels whose aligned words share a first letter share a first sign, the same for last letter,
      and label length ranks follow word length ranks. Score = mean of (phi first, phi last, Spearman length).
  T4  NOT USED since the first proof (results/wheel_v1/): it gave false leads on ordinary runs of labels, because
      neighbouring labels in this book are often alike anyway. Was: numbering form (family C only, no list): ring neighbours share a stem (a common start or end) more than the
      label set's pairs do on average. Score = mean neighbour likeness minus mean likeness of all pairs.

Alignments: label at ring position p (0..N-1, typed order) gets list item (w + i) mod L, where i = d*(p - s) mod N
counts from the start s in direction d (+1 or -1). Cycle and run lists use w = 0; weekday lists (L = 7) also try
the 7 values of w.

Inventories: I1 = the loader's signs (ch, sh, cth, ckh, cph, cfh one sign each); I2 = I1 plus runs of 1 to 3 i
closed by n or r as one sign. Readings: a label line's words joined, or its first word only (only if the set has a
line of two or more words).

Chance test (null 1): the whole search is repeated on decoy label sets: each label line replaced by a random label
line from other open pages with the same number of words and the same joined length (rules in draw_decoys). The
best score of each mapping type is turned into a chance value against the decoys; the family's statistic is the
smallest of these (min-p), itself judged against the decoys' own min-p (so the choice of type is paid for too).
Check (null 2): the real labels with their order shuffled within each set (the same as shuffling every candidate
list), whole search redone.

No word or sign-for-letter table is ever written out by this module.
"""
import json
import math
import re
import unicodedata
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
LISTS_PATH = ROOT / "data/wheels/lists.json"

INVENTORIES = {"I1": re.compile(r"cth|ckh|cph|cfh|ch|sh|.", re.S),
               "I2": re.compile(r"cth|ckh|cph|cfh|ch|sh|i{1,3}[nr]|.", re.S)}

FAMILIES = {
    "A": {"sets": ["A_rim", "A_moon"], "types": ["T1", "T2"], "lists": "family_A"},
    "C": {"sets": ["C_29", "C_24"], "types": ["T1", "T2"], "lists": "family_C"},
}
NOT_RUN = {
    "B": "zodiac pages: already searched by ZODIAC-PLAN.md (names, months, planets; result nothing, 48 tests) and "
         "CYCLES.md tests C and F (same place, running count; nothing); ring order of labels not known",
    "D": "single-sign strings and columns: no fixed prediction for the ordered-alphabet reading; strings hold "
         "rare-sign codes; too few items on 75v and 76r",
}
POWER_BAR = 0.6
FALSE_BAR = 0.05                 # most false leads allowed in null_decoy and in null_like, or the family is not run
ALPHA = 0.05
CHECK_MARK = 0.05


# ------------------------------------------------------------------ lists
def norm(word):
    """Lower case, accents off, letters a-z only, j -> i, v -> u; spaces and hyphens removed."""
    s = unicodedata.normalize("NFKD", word.lower())
    s = "".join(c for c in s if not unicodedata.combining(c)).replace("ß", "ss")
    s = s.replace("j", "i").replace("v", "u")
    return "".join(c for c in s if "a" <= c <= "z")


def load_lists(path=LISTS_PATH):
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    out = {}
    for fam, spec in FAMILIES.items():
        out[fam] = {}
        for name, d in raw[spec["lists"]].items():
            words = [tuple(norm(w)) if d["normalise"] else tuple(w) for w in d["words"]]
            out[fam][name] = {"kind": d["kind"], "words": words}
    return out


def list_for_n(entry, n):
    """The words a list offers to a wheel of n labels (run lists are cut to 1..n)."""
    if entry["kind"] == "run":
        return entry["words"][:n] if len(entry["words"]) >= n else None
    if entry["kind"] == "cycle":
        return entry["words"] if len(entry["words"]) == n else None
    return entry["words"]                                  # week: 7 words, repeating


def alignments(kind, n, L):
    """Array (K, n) of list indices for each label position, and the (s, d, w) of each row."""
    rows, keys = [], []
    ws = range(7) if kind == "week" else [0]
    p = np.arange(n)
    for d in (1, -1):
        for s in range(n):
            i = (d * (p - s)) % n
            for w in ws:
                rows.append((w + i) % L)
                keys.append((s, d, w))
    return np.array(rows, dtype=np.int16), keys


# ------------------------------------------------------------------ helpers
def split(word, inv):
    return tuple(INVENTORIES[inv].findall(word))


def signature(seq):
    first, out = {}, []
    for x in seq:
        out.append(first.setdefault(x, len(first)))
    return tuple(out)


def rankdata(x):
    x = np.asarray(x, dtype=float)
    order = np.argsort(x, kind="mergesort")
    ranks = np.empty(len(x))
    ranks[order] = np.arange(len(x), dtype=float)
    _, inv, counts = np.unique(x, return_inverse=True, return_counts=True)
    sums = np.bincount(inv, weights=ranks)
    return sums[inv] / counts[inv]


def standardise(v):
    v = np.asarray(v, dtype=float)
    sd = v.std()
    return (v - v.mean()) / sd if sd > 0 else np.zeros_like(v)


def readings_for(word_counts):
    return ("joined", "first") if max(word_counts) > 1 else ("joined",)


def units_of(lines, reading, inv):
    if reading == "joined":
        return [tuple(s for w in line for s in split(w, inv)) for line in lines]
    return [split(line[0], inv) for line in lines]


# ------------------------------------------------------------------ the search
class Prepared:
    """Everything about one family that does not depend on the labels: list rows, alignment tables, T2 matrices."""

    def __init__(self, fam, lists, structure):
        self.fam = fam
        self.types = FAMILIES[fam]["types"]
        self.sets = FAMILIES[fam]["sets"]
        self.n = {s: structure[s]["labels"] for s in self.sets}
        self.readings = {s: readings_for(structure[s]["words per label line"]) for s in self.sets}
        self.by_n = {}
        for n in sorted(set(self.n.values())):
            entries, blocks_f, blocks_l, blocks_r = [], [], [], []
            iu, ju = np.triu_indices(n, 1)
            for name, entry in lists.items():
                words = list_for_n(entry, n)
                if words is None:
                    continue
                L = len(words)
                perms, keys = alignments(entry["kind"], n, L)
                sigs = {}
                for a, w in enumerate(words):
                    sigs.setdefault(signature(w), []).append(a)
                first = np.array([w[0] for w in words])
                last = np.array([w[-1] for w in words])
                lens = np.array([len(w) for w in words], dtype=float)
                eqf = first[:, None] == first[None, :]
                eql = last[:, None] == last[None, :]
                blocks_f.append(eqf[perms[:, iu], perms[:, ju]])
                blocks_l.append(eql[perms[:, iu], perms[:, ju]])
                blocks_r.append(np.array([standardise(rankdata(lens[row])) for row in perms]))
                entries.append({"name": name, "words": words, "perms": perms, "keys": keys, "sigs": sigs,
                                "fwd": [None] * L})
            Wf = np.vstack(blocks_f).astype(np.float32)
            Wl = np.vstack(blocks_l).astype(np.float32)
            Rw = np.vstack(blocks_r).astype(np.float32)
            rowref = [(e_i, k) for e_i, e in enumerate(entries) for k in range(len(e["keys"]))]
            self.by_n[n] = {"entries": entries, "Wf": Wf, "Wl": Wl, "Rw": Rw, "sf": Wf.sum(1), "sl": Wl.sum(1),
                            "iu": iu, "ju": ju, "rowref": rowref, "M": len(iu)}

    # -------------------------------------------------- hypothesis count (for the ledger)
    def hypotheses(self):
        out = {"T1": 0, "T2": 0, "T4": 0}
        for s in self.sets:
            n = self.n[s]
            rows = sum(len(e["keys"]) for e in self.by_n[n]["entries"])
            units = len(self.readings[s]) * len(INVENTORIES)
            out["T1"] += units * rows
            out["T2"] += units * rows
            if "T4" in self.types:
                out["T4"] += units
        out = {t: v for t, v in out.items() if t in self.types}
        out["total"] = sum(out.values())
        return out

    # -------------------------------------------------- one evaluation
    def evaluate(self, labelsets, want_best=False):
        """labelsets: {set name: list of label lines (each a list of EVA words)}. -> {type: best score}."""
        best = {t: -math.inf for t in self.types}
        where = {t: None for t in self.types}
        for s in self.sets:
            lines = labelsets[s]
            n = self.n[s]
            assert len(lines) == n
            P = self.by_n[n]
            for reading in self.readings[s]:
                for inv in INVENTORIES:
                    units = units_of(lines, reading, inv)
                    if any(len(u) == 0 for u in units):
                        units = [u if u else ("?",) for u in units]
                    t1, w1 = self._t1(units, P)
                    if t1 > best["T1"]:
                        best["T1"], where["T1"] = t1, (s, reading, inv) + w1
                    t2, w2 = self._t2(units, P)
                    if t2 > best["T2"]:
                        best["T2"], where["T2"] = t2, (s, reading, inv) + w2
                    if "T4" in self.types:
                        t4 = self._t4(units)
                        if t4 > best["T4"]:
                            best["T4"], where["T4"] = t4, (s, reading, inv)
        return (best, where) if want_best else best

    @staticmethod
    def _t4(units):
        n = len(units)
        sim = np.zeros((n, n))
        for a in range(n):
            ua = units[a]
            for b in range(a + 1, n):
                ub = units[b]
                if ua == ub:
                    continue
                m = min(len(ua), len(ub))
                lcp = 0
                while lcp < m and ua[lcp] == ub[lcp]:
                    lcp += 1
                lcs = 0
                while lcs < m and ua[-1 - lcs] == ub[-1 - lcs]:
                    lcs += 1
                sim[a, b] = sim[b, a] = max(lcp, lcs) / m
        adj = np.mean([sim[p, (p + 1) % n] for p in range(n)])
        allp = sim[np.triu_indices(n, 1)].mean()
        return float(adj - allp)

    @staticmethod
    def _t2(units, P):
        iu, ju, M = P["iu"], P["ju"], P["M"]
        first = np.array([u[0] for u in units], dtype=object)
        last = np.array([u[-1] for u in units], dtype=object)
        xf = (first[iu] == first[ju]).astype(np.float32)
        xl = (last[iu] == last[ju]).astype(np.float32)
        r = standardise(rankdata([len(u) for u in units])).astype(np.float32)

        def phi(W, sw, x):
            sx = float(x.sum())
            a = W @ x
            den = np.sqrt(sx * (M - sx) * sw * (M - sw))
            with np.errstate(invalid="ignore", divide="ignore"):
                v = np.where(den > 0, (M * a - sx * sw) / den, 0.0)
            return v

        score = (phi(P["Wf"], P["sf"], xf) + phi(P["Wl"], P["sl"], xl) + (P["Rw"] @ r) / len(units)) / 3.0
        k = int(np.argmax(score))
        e_i, row = P["rowref"][k]
        e = P["entries"][e_i]
        return float(score[k]), (e["name"],) + tuple(e["keys"][row])

    @staticmethod
    def _t1(units, P):
        n = len(units)
        lab_sigs = [signature(u) for u in units]
        best, where = 0.0, ("", 0, 0, 0)
        for e in P["entries"]:
            words = e["words"]
            F = np.zeros((n, len(words)), dtype=bool)
            for p, sg in enumerate(lab_sigs):
                for a in e["sigs"].get(sg, ()):
                    F[p, a] = True
            if not F.any():
                continue
            perms = e["perms"]
            mask = F[np.arange(n)[None, :], perms]
            counts = mask.sum(1)
            # single matches: score 1 plus the signs that one label fixes
            if best < 2:
                ps = np.nonzero(F.any(1))[0]
                sc = 1 + 0.001 * max(len(set(units[p])) for p in ps)
                if sc > best:
                    p0 = max(ps, key=lambda p: len(set(units[p])))
                    row = int(np.nonzero(mask[:, p0])[0][0])
                    best, where = sc, (e["name"],) + tuple(e["keys"][row])
            floor = max(2, math.floor(best))
            keep = np.nonzero(counts >= floor)[0]
            if len(keep) == 0:
                continue
            masked = np.where(mask[keep], perms[keep] + 1, 0)
            _, first_rows = np.unique(masked, axis=0, return_index=True)
            rows = keep[first_rows]
            for row in rows[np.argsort(-counts[rows], kind="stable")]:
                if counts[row] < max(2, math.floor(best)):
                    break
                nodes = tuple((int(p), int(perms[row, p])) for p in np.nonzero(mask[row])[0])
                size, fixed = clique(nodes, units, words)
                sc = size + 0.001 * fixed
                if sc > best:
                    best, where = sc, (e["name"],) + tuple(e["keys"][row])
        return best, where


def mapping(unit, word):
    fwd, inv = {}, {}
    for s, l in zip(unit, word):
        fwd[s] = l
        inv[l] = s
    return fwd, inv


def compatible(m1, m2):
    f1, i1 = m1
    f2, i2 = m2
    for s, l in f1.items():
        if f2.get(s, l) != l:
            return False
    for l, s in i1.items():
        if i2.get(l, s) != s:
            return False
    return True


def clique(nodes, units, words):
    """Largest set of (label, word) matches that agree on one code. -> (size, signs fixed by that code)."""
    k = len(nodes)
    maps = [mapping(units[p], words[a]) for p, a in nodes]
    if k == 1:
        return 1, len(maps[0][0])
    adj = [0] * k
    for x in range(k):
        for y in range(x + 1, k):
            if compatible(maps[x], maps[y]):
                adj[x] |= 1 << y
                adj[y] |= 1 << x
    best = [0, 0]

    def expand(size, chosen, cand):
        if cand == 0:
            if size > best[0]:
                best[0], best[1] = size, chosen
            return
        while cand:
            if size + bin(cand).count("1") <= best[0]:
                return
            v = (cand & -cand).bit_length() - 1
            expand(size + 1, chosen | (1 << v), cand & adj[v])
            cand &= ~(1 << v)

    expand(0, 0, (1 << k) - 1)
    signs = set()
    for x in range(k):
        if best[1] >> x & 1:
            signs.update(maps[x][0])
    return best[0], len(signs)


# ------------------------------------------------------------------ decoys and shuffles
def build_pool(pages, glyphs, exclude):
    pool = []
    for p in pages:
        if p.name in exclude:
            continue
        idx = 0
        for l in p.lines:
            if l.kind[:1] == "L" and l.words:
                pool.append({"page": p.name, "idx": idx, "words": list(l.words), "wc": len(l.words),
                             "jl": sum(len(glyphs(w)) for w in l.words)})
                idx += 1
    return pool


def decoy_candidates(pool, wc, jl):
    """The fixed length-matching rule for one label line (word count wc, joined length jl in I1 signs)."""
    for rule in ((lambda r: r["wc"] == wc and r["jl"] == jl),
                 (lambda r: r["wc"] == wc and abs(r["jl"] - jl) <= 1),
                 (lambda r: r["jl"] == jl),
                 (lambda r: abs(r["jl"] - jl) <= 1)):
        c = [i for i, r in enumerate(pool) if rule(r)]
        if len(c) >= 3:
            return c
    d = sorted(range(len(pool)), key=lambda i: abs(pool[i]["jl"] - jl))
    return d[:10]


class DecoyMaker:
    def __init__(self, pool, structure, sets):
        self.pool = pool
        self.cands = {s: [decoy_candidates(pool, wc, jl) for wc, jl in
                          zip(structure[s]["words per label line"], structure[s]["joined length in signs"])]
                      for s in sets}

    def draw(self, rng):
        out = {}
        for s, cl in self.cands.items():
            used, lines = set(), []
            for c in cl:
                for _ in range(5):
                    i = c[rng.integers(len(c))]
                    if i not in used:
                        break
                used.add(i)
                lines.append(list(self.pool[i]["words"]))
            out[s] = lines
        return out


def order_shuffle(labelsets, rng):
    return {s: [lines[i] for i in rng.permutation(len(lines))] for s, lines in labelsets.items()}


# ------------------------------------------------------------------ chance values
def null_matrix(prep, maker, B, rng):
    """Scores of B decoy label sets: array (B, types)."""
    return np.array([[prep.evaluate(maker.draw(rng))[t] for t in prep.types] for _ in range(B)])


def minp_of(scores, D):
    """scores: (types,) -> smallest chance value over types against the decoy matrix D (B, types)."""
    B = D.shape[0]
    return min((1 + int((D[:, j] >= scores[j] - 1e-12).sum())) / (B + 1) for j in range(D.shape[1]))


def decoy_minps(D):
    B = D.shape[0]
    out = np.empty(B)
    for b in range(B):
        ps = [(int((D[:, j] >= D[b, j] - 1e-12).sum())) / B for j in range(D.shape[1])]
        out[b] = min(ps)
    return out


def family_p(scores, D, dmin=None):
    if dmin is None:
        dmin = decoy_minps(D)
    m = minp_of(scores, D)
    return m, (1 + int((dmin <= m + 1e-12).sum())) / (len(dmin) + 1)


def check_p(prep, labelsets, real_scores, R, rng):
    """Null 2: the same labels with their order shuffled within each set, R times, whole search redone. The real
    best scores are judged against the shuffles by the same min-p rule as null 1, with the shuffles as reference."""
    S = np.array([[prep.evaluate(order_shuffle(labelsets, rng))[t] for t in prep.types] for _ in range(R)])
    m, p = family_p(real_scores, S)
    return p


def holm(ps, alpha=ALPHA):
    """ps: {name: p}. -> {name: passes}."""
    order = sorted(ps, key=lambda k: ps[k])
    out, m, stop = {}, len(order), False
    for i, k in enumerate(order):
        if not stop and ps[k] <= alpha / (m - i):
            out[k] = True
        else:
            stop = True
            out[k] = False
    return out


HOLM_SET = ("A", "C", "E", "F")  # the counted tests of round 17; E and F are run by src/picword_real.py (PICWORD-PLAN.md).
                                 # A family not computed in this run enters Holm at p = 1, which can only make it stricter.


def verdicts(fam_p, chk_p, power):
    """fam_p, chk_p: {family: p or None}; power: {family: planted power at the reference setting}.
    Holm runs over the fixed set HOLM_SET; a family that is not computed enters it with p = 1, so it can only make
    the others stricter. Families under the power bar, or not run, are 'cannot tell'."""
    ps = {f: (fam_p.get(f) if (fam_p.get(f) is not None and power.get(f, 0) >= POWER_BAR) else 1.0)
          for f in HOLM_SET}
    passed = holm(ps)
    out = {}
    for f in sorted(set(NOT_RUN) | set(fam_p)):
        if f in NOT_RUN or power.get(f, 0) < POWER_BAR or fam_p.get(f) is None:
            out[f] = "cannot tell"
        elif passed.get(f) and chk_p.get(f) is not None and chk_p[f] <= CHECK_MARK:
            out[f] = "lead"
        elif passed.get(f):
            out[f] = "cannot tell"
        else:
            out[f] = "nothing"
    return out, passed
