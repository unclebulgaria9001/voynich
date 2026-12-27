"""Sheet test (SHEET-PLAN.md): the shared machinery. Which leaf pairs are used, the word-mix measures, the three
counted tests, their shuffle nulls, Holm and the fixed reading rules.

Used by the planted proof on fake leaves (src/sheet_plant.py) and by the one real run (src/sheet_real.py). Nothing in
this file loads any page: it works on whatever leaf facts and words it is given.

THE QUESTION (no meaning read into any word): are the two leaves of one folded sheet (conjugate leaves) more alike in
their mix of words than two leaves of the same gathering that are on different sheets, with section, Currier style and
scribe held fixed?

UNITS (fixed before any real statistic):
  * A leaf is one piece of parchment, both pages together (f33r + f33v). Its words are the words on its paragraph lines
    (line kind starting "P"); labels, circle and radius text are left out.
  * A leaf is USABLE when: it is open (held-back leaves are never loaded); it is not a fold-out (foldout in
    data/structure/bifolios.tsv); all its pages have one section, and that section is not "text only"; all its pages
    have one Currier style, A or B; every paragraph word carries the same scribe (hand) tag; it has 1 or more words.
  * A BLOCK is a set of usable leaves with the same gathering (quire), section, style and scribe.
  * A CONJUGATE PAIR is two usable leaves of one sheet in the same block (the sheet table's "conjugate" column).
  * Distance between two leaves = difference of their positions in the gathering as first made (lost leaves counted).

WORD-MIX MEASURES. Each pair of leaves is compared on equal numbers of words, so long leaves get no advantage:
  n(type) = the smallest word count among usable leaves of the same section, style and scribe, capped at CAP = 400.
  For each leaf, R = 20 random samples of n of its words (without replacement) are drawn once with a fixed seed. Sample
  r of leaf a is compared with sample r of leaf b, and the pair's value is the mean over the 20.
  Primary measures (general, chosen before looking; none is a relay reader's measure):
    start   1 - Jensen-Shannon divergence (base 2) between the two samples' shares of FIRST signs of words
    end     the same for LAST signs of words
    signs   the same for ALL signs in the words (each sign counted where it occurs)
    vocab   word types in common: |A and B| / |A or B| over the two samples' sets of distinct words (Jaccard)
  Signs as in loader.glyphs (ch, sh, cth, ckh, cph, cfh one sign each). Each measure is turned into a standard score
  over all pairs of leaves in the same block (mean 0, spread 1), and the PRIMARY value of a pair is the mean of its
  four standard scores. Within-block shuffles keep this set of pair values, so the scaling is the same in every
  shuffle.
  Secondary measures (a fixed, declared family taken from the relay readers' leads 12, 13, 22 and 3/23, which were
  chosen AFTER looking at these pages): the leaf's share of words that contain "e", that end in "m", that contain
  "ed", and that end in "al" or "ar" (full leaf, not samples). Pair value = minus the absolute difference of the two
  shares, standard-scored over the same pairs, then averaged over the four.

THE THREE COUNTED TESTS (all one-sided: "conjugate leaves more alike"):
  C1  Same sheet against other sheets of the same block. For every conjugate pair in a block with 3 or more usable
      leaves: its primary value minus the mean primary value of all the block's pairs that are not on one sheet.
      Statistic: the mean over these conjugate pairs.
  C2  Same sheet against pairs the same distance apart. For every conjugate pair at distance d: comparison pairs are
      the block's other pairs (not on one sheet) at distance d or d - 1 (never further apart than the conjugate
      pair, so plain nearness can only favour the comparison pairs); if there are none, the pair is left out.
      Statistic: the mean over conjugate pairs of (its primary value minus the mean of its comparison pairs).
  S1  As C1, on the secondary value.
  NULL (all three): the leaves of each block are shuffled among the block's places (positions in the gathering stay,
  the words move with their leaf), 10,000 times in the real run, from a fixed seed. Gathering, section, style, scribe
  and every distance are kept; only which leaf sits where in the block changes. p = (1 + shuffles at or above the
  real value) / (1 + shuffles).
  C3 (does the kind of drawing do the same job?) is fixed at "cannot tell" before any run: see SHEET-PLAN.md.

PASS MARKS: Holm at 0.05 across the 3 counted tests. Power bar 0.6 at the medium planted sheet effect: a question
under the bar can only be "cannot tell". Reports: "lead", "nothing" or "cannot tell".
"""
import numpy as np

ALPHA = 0.05
POWER_GATE = 0.6
CAP = 400
R = 20
TESTS = ["C1", "C2", "S1"]
PRIMARY = ["start", "end", "signs", "vocab"]
SECONDARY = ["has_e", "ends_m", "has_ed", "ends_al_ar"]
EXCLUDED_SECTIONS = {"text only", "mixed", ""}


# ------------------------------------------------------------------------------------------------ design
def usable(leaf):
    return (leaf.get("status") == "open" and not leaf.get("foldout") and "pages" in leaf
            and leaf.get("section") not in EXCLUDED_SECTIONS and leaf.get("language") in ("A", "B")
            and leaf.get("hand") not in ("", "mixed", None) and leaf.get("paragraph_words", 0) > 0)


def build_design(leaves):
    """Structure records (results/sheet_structure.json 'leaves') -> the fixed design. No word is needed."""
    use = [l for l in leaves if usable(l)]
    idx = {l["leaf"]: i for i, l in enumerate(use)}
    types = {}
    for l in use:
        types.setdefault((l["section"], l["language"], l["hand"]), []).append(l["leaf"])
    blocks = {}
    for l in use:
        blocks.setdefault((l["quire"], l["section"], l["language"], l["hand"]), []).append(l["leaf"])
    block_of = {name: b for b, names in blocks.items() for name in names}
    conj = []
    for l in use:
        c = l["conjugate"]
        if c in idx and idx[l["leaf"]] < idx[c] and block_of[l["leaf"]] == block_of[c]:
            conj.append((l["leaf"], c))
    pos = {l["leaf"]: l["position_in_quire"] for l in use}
    sheet = {l["leaf"]: l["sheet"] for l in use}
    words = {l["leaf"]: l["paragraph_words"] for l in use}
    n_type = {"/".join(t): min(CAP, min(words[x] for x in names)) for t, names in types.items()}
    type_of = {l["leaf"]: "/".join((l["section"], l["language"], l["hand"])) for l in use}

    def other_pairs(block_names):
        out = []
        for i, a in enumerate(block_names):
            for b in block_names[i + 1:]:
                if sheet[a] != sheet[b]:
                    out.append((a, b))
        return out

    c1, c2 = [], []
    for a, b in conj:
        names = blocks[block_of[a]]
        if len(names) >= 3:
            c1.append({"pair": [a, b], "block": "/".join(map(str, block_of[a])),
                       "others": [list(p) for p in other_pairs(names)]})
        d = abs(pos[a] - pos[b])
        comp = [p for p in other_pairs(names) if abs(pos[p[0]] - pos[p[1]]) in (d, d - 1)]
        if comp:
            c2.append({"pair": [a, b], "distance": d,
                       "comparison distances": sorted({abs(pos[x] - pos[y]) for x, y in comp}),
                       "comparisons": [list(p) for p in comp]})
    all_pairs = sorted({tuple(p) for b, names in blocks.items() if len(names) >= 2
                        for p in [(x, y) for i, x in enumerate(names) for y in names[i + 1:]]})
    return {"usable leaves": [l["leaf"] for l in use],
            "blocks": {"/".join(map(str, b)): names for b, names in blocks.items()},
            "conjugate pairs": [list(p) for p in conj],
            "C1 pairs": c1, "C2 pairs": c2,
            "n per type": n_type, "type of leaf": type_of,
            "words per leaf": words, "position": pos, "sheet": sheet,
            "within-block pairs": [list(p) for p in all_pairs]}


def design_shape(design):
    """What the real run must find again before it computes anything."""
    return {"usable leaves": design["usable leaves"], "words per leaf": design["words per leaf"],
            "conjugate pairs": design["conjugate pairs"],
            "C1 pairs": [c["pair"] for c in design["C1 pairs"]],
            "C2 pairs": [[c["pair"], c["comparison distances"], len(c["comparisons"])] for c in design["C2 pairs"]],
            "n per type": design["n per type"]}


# ----------------------------------------------------------------------------------------------- measures
def word_features(w):
    """w: tuple of signs -> (first, last, signs, secondary flags)."""
    s = "".join(w)
    return (w[0], w[-1], w,
            ("e" in s, s.endswith("m"), "ed" in s, s.endswith("al") or s.endswith("ar")))


def jsd_sim(P, Q):
    """1 - Jensen-Shannon divergence (base 2), rows of P against rows of Q (same shape, rows sum to 1)."""
    M = 0.5 * (P + Q)
    with np.errstate(divide="ignore", invalid="ignore"):
        a = np.where(P > 0, P * np.log2(P / M), 0.0).sum(-1)
        b = np.where(Q > 0, Q * np.log2(Q / M), 0.0).sum(-1)
    return 1.0 - 0.5 * (a + b)


class LeafSamples:
    """R fixed samples of n words for each leaf, kept as sign-count profiles and word-type sets."""

    def __init__(self, leaf_words, design, seed):
        rng = np.random.default_rng(seed)
        signs = sorted({g for ws in leaf_words.values() for w in ws for g in w})
        si = {g: i for i, g in enumerate(signs)}
        K = len(signs)
        self.prof = {}
        self.types = {}
        self.second = {}
        for name in design["usable leaves"]:
            ws = leaf_words[name]
            n = design["n per type"][design["type of leaf"][name]]
            st, en, al, ty = np.zeros((R, K)), np.zeros((R, K)), np.zeros((R, K)), []
            for r in range(R):
                pick = rng.choice(len(ws), size=n, replace=False)
                tset = set()
                for k in pick:
                    w = ws[k]
                    st[r, si[w[0]]] += 1
                    en[r, si[w[-1]]] += 1
                    for g in w:
                        al[r, si[g]] += 1
                    tset.add(w)
                ty.append(tset)
            self.prof[name] = {"start": st / st.sum(1, keepdims=True), "end": en / en.sum(1, keepdims=True),
                               "signs": al / al.sum(1, keepdims=True)}
            self.types[name] = ty
            f = np.array([word_features(w)[3] for w in ws], dtype=float)
            self.second[name] = f.mean(0)

    def pair_values(self, a, b):
        out = {m: float(jsd_sim(self.prof[a][m], self.prof[b][m]).mean()) for m in ("start", "end", "signs")}
        out["vocab"] = float(np.mean([len(x & y) / len(x | y) for x, y in zip(self.types[a], self.types[b])]))
        d = -np.abs(self.second[a] - self.second[b])
        out.update({m: float(d[i]) for i, m in enumerate(SECONDARY)})
        return out


def pair_matrices(samples, design):
    """Leaf x leaf matrices of the primary and secondary values (standard-scored within-block pairs)."""
    names = design["usable leaves"]
    ix = {n: i for i, n in enumerate(names)}
    L = len(names)
    pairs = design["within-block pairs"]
    raw = {m: [] for m in PRIMARY + SECONDARY}
    for a, b in pairs:
        v = samples.pair_values(a, b)
        for m in raw:
            raw[m].append(v[m])
    out = {}
    for fam, ms in (("primary", PRIMARY), ("secondary", SECONDARY)):
        z = np.zeros(len(pairs))
        for m in ms:
            x = np.array(raw[m])
            sd = x.std()
            z += (x - x.mean()) / sd if sd > 0 else 0.0
        z /= len(ms)
        M = np.full((L, L), np.nan)
        for (a, b), v in zip(pairs, z):
            M[ix[a], ix[b]] = M[ix[b], ix[a]] = v
        out[fam] = M
    return out, raw


# ----------------------------------------------------------------------------------------------- tests
class Tester:
    """Statistics and the within-block shuffle null, vectorised over shuffles."""

    def __init__(self, design):
        names = design["usable leaves"]
        self.ix = {n: i for i, n in enumerate(names)}
        self.L = len(names)
        self.blocks = [[self.ix[n] for n in ns] for ns in design["blocks"].values()]
        ix = self.ix
        self.c1 = [((ix[c["pair"][0]], ix[c["pair"][1]]), np.array([[ix[a], ix[b]] for a, b in c["others"]]))
                   for c in design["C1 pairs"]]
        self.c2 = [((ix[c["pair"][0]], ix[c["pair"][1]]), np.array([[ix[a], ix[b]] for a, b in c["comparisons"]]))
                   for c in design["C2 pairs"]]

    def perms(self, n, rng):
        """n x L arrays: perm[k, place] = leaf placed there. Row 0 is the identity (the real arrangement)."""
        P = np.tile(np.arange(self.L), (n + 1, 1))
        for b in self.blocks:
            if len(b) < 2:
                continue
            b = np.array(b)
            for k in range(1, n + 1):
                P[k, b] = b[rng.permutation(len(b))]
        return P

    @staticmethod
    def _stat(M, P, items):
        if not items:
            return np.full(P.shape[0], np.nan)
        tot = np.zeros(P.shape[0])
        for (i, j), comp in items:
            v = M[P[:, i], P[:, j]]
            base = M[P[:, comp[:, 0]], P[:, comp[:, 1]]].mean(1)
            tot += v - base
        return tot / len(items)

    def run(self, mats, n_shuf, seed):
        rng = np.random.default_rng(seed)
        P = self.perms(n_shuf, rng)
        out = {}
        for t, M, items in (("C1", mats["primary"], self.c1), ("C2", mats["primary"], self.c2),
                            ("S1", mats["secondary"], self.c1)):
            s = self._stat(M, P, items)
            obs, null = s[0], s[1:]
            out[t] = {"observed": float(obs), "null_mean": float(null.mean()), "null_sd": float(null.std()),
                      "p": float((1 + np.sum(null >= obs - 1e-12)) / (1 + n_shuf)), "pairs": len(items)}
        return out


def holm(pvals, alpha=ALPHA):
    keys = sorted(pvals, key=lambda k: pvals[k])
    m = len(keys)
    passed = {k: False for k in keys}
    for r, k in enumerate(keys):
        if pvals[k] <= alpha / (m - r):
            passed[k] = True
        else:
            break
    return passed


def verdicts(res, power):
    """Fixed reading rules. power: test -> planted power at the MEDIUM sheet effect (from the proof)."""
    passed = holm({t: res[t]["p"] for t in TESTS})
    v = {}
    for t in TESTS:
        if power.get(t, 0.0) < POWER_GATE:
            v[t] = "cannot tell"
        else:
            v[t] = "lead" if passed[t] else "nothing"
    v["C3"] = "cannot tell"
    return {"passes_holm": passed, "verdicts": v}
