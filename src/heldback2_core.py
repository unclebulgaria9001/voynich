"""HELDBACK2 (HELDBACK2-PLAN.md): the shared machinery for the second, separate confirmation run on held-back leaves.

Nothing in this file loads any page. It works on whatever pages it is given:
  fresh   the pages under test (in the real run: the 21 leaves opened by the first plan's run, loaded once through
          the loader's approved route by src/heldback2_real.py; in the proof: OPEN leaves set aside as a fake set),
  ref     the open pages used as background (in the real run: loader.load(), open pages only; in the proof: the open
          pages minus the fake set).
No word is given a meaning. Nothing here decodes anything.

THE CANDIDATE TESTS (each one-sided, one statistic, one chance test). Words with an unreadable sign ('?' or '*') are
dropped everywhere. "Label" = line kind starting L; "paragraph" = kind starting P; "ring" = kind starting C or R.
Signs are counted the loader's way (ch, sh, cth, ckh, cph, cfh one sign each).

  H1a  SHEET, fresh leaf against its open partner (round 15; SHEET-RESULT.md). For every fresh leaf h whose other
       leaf on the same folded sheet (the conjugate c, from data/structure/bifolios.tsv) is open, and whose block
       (same gathering, section, Currier style and scribe, usable as in SHEET-PLAN.md) holds at least 3 open usable
       leaves: h is compared with every open leaf o of its block on SHEET-PLAN's four word-mix measures (sheet_core:
       first signs, last signs, all signs, words in common; 20 equal-length samples of n words, n = the smallest of
       h and its block's open leaves, capped at 400). Each measure is standard-scored over h's pairs, the four are
       averaged, and the sheet's value is score(h, c) minus the mean score(h, o) over the other open leaves.
       Statistic: the mean over sheets. Chance: the partner is drawn at random among the block's open leaves,
       independently for every sheet. Predicted: above 0.
  H1b  SHEET, both leaves fresh (SHEET-PLAN.md's own C1 on fresh sheets). For every sheet with both leaves fresh and
       usable in one block of 3 or more usable leaves (open or fresh): pair score minus the mean score of the block's
       pairs that are not on one sheet; scores standard-scored over the block's pairs. Statistic: the mean over these
       sheets. Chance: the block's leaves shuffled among its places. Predicted: above 0.
  T2   Labels start with "o" (round 15 lead 6). Statistic: label words (2 or more signs) starting with "o".
       Chance: inside each cell (stratum x length in signs: 2, 3, 4, 5, 6, 7+), the label / paragraph tags are dealt
       again. Stratum: the label's own leaf if that leaf has 30 or more paragraph words; else all fresh leaves of the
       same section group if 30 or more; else the whole fresh set. Predicted: more than chance.
  T3   Labels almost never start with "q" (lead 34). As T2, counting "q". Predicted: fewer than chance.
  T4   Label words are rare (lead 9, first half). Each word's commonness = log(1 + how often the same word occurs in
       the OPEN paragraph text). Statistic: mean commonness of the label words. Chance: as T2. Predicted: lower.
  T5   Ring text begins like labels (lead 24). Ring words that also occur as a label on the same page are taken out
       first. Statistic: share of ring words starting with "o". Chance: whole lines dealt again between "ring" and
       "paragraph" inside each stratum (leaf if it has 3 or more ring lines and 3 or more paragraph lines; else section
       group; else whole set). Predicted: higher than chance.
  T6   (lead 39, a word ending in "m" ends its line): NOT a HELDBACK2 test. The first plan's claim 6 already tests it
       on the same leaves (B minus A share of m-final words last in their line).
  T7   "pol" opens paragraphs in Currier B (lead 35). On fresh Currier B pages: paragraph-first words starting with
       "pol". Chance: inside each page, the first words of its paragraph lines are dealt again among those lines.
       Predicted: more than chance. (Overlaps the known habit that p-type signs crowd paragraph first lines.)
  T8   Late plant pages lean to recipe pages (TWICE-RESULT.md), with a FRESH recipe reference. Recipe reference = the
       fresh recipe pages (pharmaceutical, Currier A, scribe 1). Plant reference = open early plant pages
       (herbal, A, scribe 1, leaf 1 to 57), a random sample the size of the recipe reference, 20 draws. No reference
       page within 5 leaves of the page scored. Word features: first two and last two signs (TWICE's "form").
       Page lean = mean over its features seen in either reference of log f_recipe - log f_plant (counts + 0.5).
       Units: folded sheets (open and fresh pages together): the 2 late sheets (f87+f90, f93+f96) and every early
       sheet. Statistic: late sheets' mean lean minus early sheets' mean lean. Chance: every choice of 2 sheets among
       all, each once. Predicted: above 0.
  T9   (stars against paragraphs): left out, a picture count, not a text test.

Holm at 0.05 across the KEPT tests. Verdicts: see verdict() below.
"""
import csv
import itertools
import math
import re
from collections import Counter, defaultdict

import numpy as np

import sheet_core as sc

ALPHA = 0.05
POWER_GATE = 0.6
CANDIDATES = ["H1a", "H1b", "T2", "T3", "T4", "T5", "T7", "T8"]
BAD = re.compile(r"[?*]")
SKY = {"astronomical": "sky", "cosmological": "sky", "zodiac": "sky"}
STRATUM_MIN = 30
LATE_SHEETS = [("f87", "f90"), ("f93", "f96")]
EXCLUDE_WITHIN = 5
T8_DRAWS = 20
SMOOTH = 0.5

# Floors: the least material a test needs before its p-value counts (below the floor: p = 1 in Holm, "cannot tell").
FLOORS = {"H1a": "4 sheets", "H1b": "2 sheets", "T2": "100 label words in cells with paragraph words",
          "T3": "100 label words in cells with paragraph words", "T4": "100 label words in cells with paragraph words",
          "T5": "100 ring words in 10 ring lines, with 10 paragraph lines in the same strata",
          "T7": "30 Currier B paragraphs", "T8": "200 fresh recipe words; both late sheets scored"}
DIRECTION = {"H1a": "above 0", "H1b": "above 0", "T2": "above chance", "T3": "below chance", "T4": "below chance",
             "T5": "above chance", "T7": "above chance", "T8": "above 0"}


# ----------------------------------------------------------------------------------------------- small helpers
def group(section):
    return SKY.get(section, section)


def ok(w):
    return bool(w) and not BAD.search(w)


def nsigns(w, glyphs):
    return len(glyphs(w))


def lclass(n):
    return min(n, 7)


def leafno(leaf):
    m = re.match(r"f(\d+)", leaf)
    return int(m.group(1)) if m else None


def read_table(path):
    with open(path, encoding="utf-8") as f:
        return {r["folio"]: r for r in csv.DictReader(f, delimiter="\t")}


def one(values):
    s = set(values)
    return s.pop() if len(s) == 1 else "mixed"


def leaf_facts(pages, glyphs):
    """pages -> leaf -> facts, the same rules as src/sheet_structure.py (paragraph words only)."""
    by = defaultdict(list)
    for p in pages:
        by[p.leaf].append(p)
    out = {}
    for leaf, ps in by.items():
        words = [tuple(glyphs(w)) for p in ps for l in p.lines if l.kind[:1] == "P" for w in l.words if w]
        hands = {h for p in ps for l in p.lines if l.kind[:1] == "P" for h in (l.hands or [l.hand])}
        out[leaf] = {"pages": [p.name for p in ps], "section": one(p.section for p in ps),
                     "language": one(p.language for p in ps), "hand": one([p.hand for p in ps] + sorted(hands)),
                     "words": words}
    return out


def usable(f, row):
    return (row is not None and row["foldout"] != "yes" and f["section"] not in ("text only", "mixed", "")
            and f["language"] in ("A", "B") and f["hand"] not in ("", "mixed") and len(f["words"]) > 0)


def block_key(f, row):
    return (int(row["quire"]), f["section"], f["language"], f["hand"])


def pvalue_ge(real, null):
    null = np.asarray(null)
    return (1 + int(np.sum(null >= real - 1e-12))) / (1 + len(null))


def pvalue_le(real, null):
    null = np.asarray(null)
    return (1 + int(np.sum(null <= real + 1e-12))) / (1 + len(null))


# ----------------------------------------------------------------------------------------------- sheet measures
def sims(words_by_leaf, h, others, seed):
    """SHEET-PLAN's four measures between leaf h and each leaf in others, on equal-length samples (sheet_core)."""
    names = [h] + list(others)
    n = min(sc.CAP, min(len(words_by_leaf[x]) for x in names))
    design = {"usable leaves": names, "n per type": {"t": n}, "type of leaf": {x: "t" for x in names}}
    samples = sc.LeafSamples({x: words_by_leaf[x] for x in names}, design, seed)
    vals = {o: samples.pair_values(h, o) for o in others}
    return vals, n


def zcombine(vals):
    """{key: {measure: value}} -> {key: mean of standard scores of the four primary measures over the keys}."""
    keys = list(vals)
    out = np.zeros(len(keys))
    for m in sc.PRIMARY:
        x = np.array([vals[k][m] for k in keys])
        sd = x.std()
        out += (x - x.mean()) / sd if sd > 0 else 0.0
    return dict(zip(keys, out / len(sc.PRIMARY)))


def h1a_sheets(fresh_facts, ref_facts, table):
    """The H1a sheets by the fixed rule: fresh usable leaf, open usable conjugate in the same block, 3+ open leaves."""
    ref_use = {x: f for x, f in ref_facts.items() if usable(f, table.get(x))}
    blocks = defaultdict(list)
    for x, f in ref_use.items():
        blocks[block_key(f, table[x])].append(x)
    out = []
    for h, f in sorted(fresh_facts.items(), key=lambda kv: leafno(kv[0])):
        row = table.get(h)
        if not usable(f, row):
            continue
        c = row["conjugate"]
        if c not in ref_use or block_key(ref_use[c], table[c]) != block_key(f, row):
            continue
        comp = sorted(blocks[block_key(f, row)], key=leafno)
        if len(comp) >= 3:
            out.append({"fresh": h, "partner": c, "open leaves in block": comp})
    return out


def test_h1a(fresh_facts, ref_facts, table, shuffles, rng, seed):
    sheets = h1a_sheets(fresh_facts, ref_facts, table)
    words = {**{x: f["words"] for x, f in ref_facts.items()}, **{x: f["words"] for x, f in fresh_facts.items()}}
    per, cand = [], []
    for i, s in enumerate(sheets):
        vals, n = sims(words, s["fresh"], s["open leaves in block"], seed + 31 * i)
        z = zcombine(vals)
        comp = s["open leaves in block"]
        v = np.array([z[o] - np.mean([z[x] for x in comp if x != o]) for o in comp])
        cand.append(v)
        real = float(v[comp.index(s["partner"])])
        rank = 1 + sum(1 for o in comp if z[o] > z[s["partner"]])
        per.append({**s, "n words per sample": n, "value": real, "partner rank": rank, "k": len(comp)})
    if not per:
        return {"sheets": [], "statistic": None, "p": 1.0, "floor met": False, "size": 0}
    stat = float(np.mean([s["value"] for s in per]))
    null = np.zeros(shuffles)
    for v in cand:
        null += v[rng.integers(0, len(v), shuffles)]
    null /= len(cand)
    return {"sheets": per, "statistic": stat, "effect": stat, "null mean": float(null.mean()),
            "null sd": float(null.std()), "p": pvalue_ge(stat, null), "floor met": len(per) >= 4, "size": len(per)}


def test_h1b(fresh_facts, ref_facts, table, shuffles, rng, seed):
    allf = {**ref_facts, **fresh_facts}
    use = {x: f for x, f in allf.items() if usable(f, table.get(x))}
    blocks = defaultdict(list)
    for x, f in use.items():
        blocks[block_key(f, table[x])].append(x)
    sheets = []
    for h in sorted(fresh_facts, key=leafno):
        if h not in use:
            continue
        c = table[h]["conjugate"]
        if c in fresh_facts and c in use and leafno(h) < leafno(c) and \
                block_key(use[c], table[c]) == block_key(use[h], table[h]):
            b = block_key(use[h], table[h])
            if len(blocks[b]) >= 3:
                sheets.append((h, c, b))
    if not sheets:
        return {"sheets": [], "statistic": None, "p": 1.0, "floor met": False, "size": 0}
    words = {x: f["words"] for x, f in use.items()}
    by_block = defaultdict(list)
    for h, c, b in sheets:
        by_block[b].append((h, c))
    blk = []
    for j, (b, prs) in enumerate(by_block.items()):
        names = sorted(blocks[b], key=leafno)
        n = min(sc.CAP, min(len(words[x]) for x in names))
        design = {"usable leaves": names, "n per type": {"t": n}, "type of leaf": {x: "t" for x in names}}
        smp = sc.LeafSamples({x: words[x] for x in names}, design, seed + 97 * j)
        pairs = [(a, d) for i, a in enumerate(names) for d in names[i + 1:]]
        vals = {p: smp.pair_values(*p) for p in pairs}
        z = zcombine(vals)
        L = len(names)
        M = np.zeros((L, L))
        for (a, d), v in z.items():
            M[names.index(a), names.index(d)] = M[names.index(d), names.index(a)] = v
        sheet_of = {x: table[x]["bifolio"] for x in names}
        places = [(names.index(h), names.index(c)) for h, c in prs]
        others = [(i, k) for i in range(L) for k in range(i + 1, L) if sheet_of[names[i]] != sheet_of[names[k]]]
        blk.append((M, places, others, L))

    def stat_for(perms):
        vals = []
        for (M, places, others, L), pm in zip(blk, perms):
            base = np.mean([M[pm[i], pm[k]] for i, k in others])
            vals += [M[pm[i], pm[k]] - base for i, k in places]
        return float(np.mean(vals))

    real = stat_for([np.arange(L) for (_, _, _, L) in blk])
    null = np.array([stat_for([rng.permutation(L) for (_, _, _, L) in blk]) for _ in range(shuffles)])
    return {"sheets": [[h, c, "/".join(map(str, b))] for h, c, b in sheets], "statistic": real, "effect": real,
            "null mean": float(null.mean()), "null sd": float(null.std()), "p": pvalue_ge(real, null),
            "floor met": len(sheets) >= 2, "size": len(sheets)}


# ----------------------------------------------------------------------------------------------- label tests
def label_cells(fresh, glyphs):
    """Cells (stratum, length class) -> (label words, paragraph words); fresh pages only."""
    para_leaf = defaultdict(list)
    para_group = defaultdict(list)
    para_all = []
    labels = []
    for p in fresh:
        for l in p.lines:
            for w in l.words:
                if not ok(w) or nsigns(w, glyphs) < 2:
                    continue
                if l.kind[:1] == "P":
                    para_leaf[p.leaf].append(w)
                    para_group[group(p.section)].append(w)
                    para_all.append(w)
                elif l.kind[:1] == "L":
                    labels.append((p.leaf, group(p.section), w))
    cells = defaultdict(lambda: ([], []))
    strata_used = Counter()
    for leaf, g, w in labels:
        if len(para_leaf[leaf]) >= STRATUM_MIN:
            s = ("leaf", leaf)
        elif len(para_group[g]) >= STRATUM_MIN:
            s = ("group", g)
        else:
            s = ("all", "")
        strata_used[s[0]] += 1
        cells[(s, lclass(nsigns(w, glyphs)))][0].append(w)
    for (s, lc), (lab, par) in cells.items():
        pool = para_leaf[s[1]] if s[0] == "leaf" else para_group[s[1]] if s[0] == "group" else para_all
        par.extend(w for w in pool if lclass(nsigns(w, glyphs)) == lc)
    usable_cells = {k: v for k, v in cells.items() if v[1]}
    return usable_cells, dict(strata_used), len(labels)


def cell_shuffle(cells, value, shuffles, rng):
    """Sum of value over label words: real, and with tags dealt again inside every cell."""
    real = 0.0
    null = np.zeros(shuffles)
    for lab, par in cells.values():
        v = np.array([value(w) for w in lab + par], dtype=float)
        L = len(lab)
        real += v[:L].sum()
        if v.min() == v.max():
            null += L * v[0]
            continue
        if set(np.unique(v)) <= {0.0, 1.0}:                       # a yes / no count: exact hypergeometric draw
            good = int(v.sum())
            null += rng.hypergeometric(good, len(v) - good, L, size=shuffles)
        else:
            for a in range(0, shuffles, 500):
                b = min(shuffles, a + 500)
                idx = rng.random((b - a, len(v))).argsort(1)[:, :L]
                null[a:b] += v[idx].sum(1)
    return real, null


def test_labels(fresh, ref, glyphs, shuffles, rng):
    cells, strata, n_all = label_cells(fresh, glyphs)
    L = sum(len(v[0]) for v in cells.values())
    floor = L >= 100
    ref_count = Counter(w for p in ref for l in p.lines if l.kind[:1] == "P" for w in l.words if ok(w))
    out = {}
    for name, value, side in (("T2", lambda w: float(w.startswith("o")), "ge"),
                              ("T3", lambda w: float(w.startswith("q")), "le"),
                              ("T4", lambda w: math.log1p(ref_count[w]), "le")):
        if L == 0:
            out[name] = {"statistic": None, "p": 1.0, "floor met": False, "size": 0}
            continue
        real, null = cell_shuffle(cells, value, shuffles, rng)
        p = pvalue_ge(real, null) if side == "ge" else pvalue_le(real, null)
        eff = (real - null.mean()) / L * (1 if side == "ge" else -1)
        out[name] = {"statistic": real / L, "chance mean": float(null.mean()) / L, "effect": float(eff),
                     "p": p, "floor met": floor, "size": L, "label words found": n_all, "strata": strata}
    return out


# ----------------------------------------------------------------------------------------------- rings
def test_rings(fresh, glyphs, shuffles, rng):
    lines_leaf = defaultdict(list)
    for p in fresh:
        labels = {w for l in p.lines if l.kind[:1] == "L" for w in l.words}
        for l in p.lines:
            k = l.kind[:1]
            if k in "CR":
                ws = [w for w in l.words if ok(w) and w not in labels]
            elif k == "P":
                ws = [w for w in l.words if ok(w)]
            else:
                continue
            if ws:
                lines_leaf[(p.leaf, group(p.section))].append((k in "CR", len(ws), sum(w.startswith("o") for w in ws)))
    # strata
    strata = defaultdict(list)
    grp_lines = defaultdict(list)
    for (leaf, g), ls in lines_leaf.items():
        nr = sum(1 for x in ls if x[0])
        npar = sum(1 for x in ls if not x[0])
        if nr >= 3 and npar >= 3:
            strata[("leaf", leaf)] += ls
        else:
            grp_lines[g] += ls
    rest = []
    for g, ls in grp_lines.items():
        nr = sum(1 for x in ls if x[0])
        npar = sum(1 for x in ls if not x[0])
        if nr >= 3 and npar >= 3:
            strata[("group", g)] += ls
        else:
            rest += ls
    if rest:
        strata[("all", "")] += rest
    keep = {k: v for k, v in strata.items() if any(x[0] for x in v) and any(not x[0] for x in v)}
    ring_words = sum(x[1] for v in keep.values() for x in v if x[0])
    ring_lines = sum(1 for v in keep.values() for x in v if x[0])
    para_lines = sum(1 for v in keep.values() for x in v if not x[0])
    if ring_words == 0:
        return {"statistic": None, "p": 1.0, "floor met": False, "size": 0}
    real_o = sum(x[2] for v in keep.values() for x in v if x[0])
    real = real_o / ring_words
    o_null = np.zeros(shuffles)
    n_null = np.zeros(shuffles)
    for v in keep.values():
        R = sum(1 for x in v if x[0])
        nn = np.array([x[1] for x in v], dtype=float)
        oo = np.array([x[2] for x in v], dtype=float)
        for a in range(0, shuffles, 1000):
            b = min(shuffles, a + 1000)
            idx = rng.random((b - a, len(v))).argsort(1)[:, :R]
            o_null[a:b] += oo[idx].sum(1)
            n_null[a:b] += nn[idx].sum(1)
    null = o_null / n_null
    para_o = sum(x[2] for v in keep.values() for x in v if not x[0]) / max(1, sum(x[1] for v in keep.values()
                                                                                  for x in v if not x[0]))
    return {"statistic": real, "paragraph share": para_o, "chance mean": float(null.mean()),
            "effect": real - float(null.mean()), "p": pvalue_ge(real, null),
            "floor met": ring_words >= 100 and ring_lines >= 10 and para_lines >= 10,
            "size": ring_words, "ring lines": ring_lines, "paragraph lines": para_lines,
            "strata": sorted("/".join(k) for k in keep)}


# ----------------------------------------------------------------------------------------------- pol
def test_pol(fresh, shuffles, rng):
    pages = []
    for p in fresh:
        if p.language != "B":
            continue
        firsts = [(l.words[0], l.starts_paragraph) for l in p.lines if l.kind[:1] == "P" and l.words and ok(l.words[0])]
        if any(s for _, s in firsts):
            pages.append((np.array([w.startswith("pol") for w, _ in firsts], dtype=float),
                          np.array([s for _, s in firsts])))
    n_par = int(sum(s.sum() for _, s in pages))
    if n_par == 0:
        return {"statistic": None, "p": 1.0, "floor met": False, "size": 0}
    real = float(sum(v[s].sum() for v, s in pages))
    null = np.zeros(shuffles)
    for v, s in pages:
        k = int(s.sum())
        good = int(v.sum())
        if good == 0:
            continue
        null += rng.hypergeometric(good, len(v) - good, k, size=shuffles)
    return {"statistic": real / n_par, "chance mean": float(null.mean()) / n_par,
            "effect": (real - float(null.mean())) / n_par, "p": pvalue_ge(real, null),
            "floor met": n_par >= 30, "size": n_par, "pol openers": int(real)}


# ----------------------------------------------------------------------------------------------- twice
def twice_role(section, language, hand, n):
    if language != "A" or hand != "1" or n is None:
        return None
    if section == "herbal" and 1 <= n <= 57:
        return "early"
    if section == "herbal" and n >= 87:
        return "late"
    if section == "pharmaceutical":
        return "recipe"
    return None


def form_feats(word):
    return [("b",) + tuple(word[:2]), ("e",) + tuple(word[-2:])]


def test_twice(fresh, ref, table, glyphs, rng):
    fresh_leaves = {p.leaf for p in fresh}

    def run_words(p):
        return [tuple(glyphs(w)) for l in p.lines if l.kind[:1] == "P" for w in l.words if ok(w)]

    recipe = [p for p in fresh if twice_role(p.section, p.language, p.hand, leafno(p.leaf)) == "recipe"]
    early_ref = [p for p in ref if twice_role(p.section, p.language, p.hand, leafno(p.leaf)) == "early"]
    scored = [p for p in ref + fresh if twice_role(p.section, p.language, p.hand, leafno(p.leaf)) in ("early", "late")]
    recipe_words = sum(len(run_words(p)) for p in recipe)
    # per page lean
    page_lean = {}
    for p in scored:
        n = leafno(p.leaf)
        rw = [w for q in recipe if abs(leafno(q.leaf) - n) > EXCLUDE_WITHIN for w in run_words(q)]
        pw_pool = [w for q in early_ref if abs(leafno(q.leaf) - n) > EXCLUDE_WITHIN for w in run_words(q)]
        ws = run_words(p)
        if not rw or len(pw_pool) < len(rw) or not ws:
            continue
        rc = Counter(f for w in rw for f in form_feats(w))
        leans = []
        for _ in range(T8_DRAWS):
            pick = rng.choice(len(pw_pool), size=len(rw), replace=False)
            pc = Counter(f for k in pick for f in form_feats(pw_pool[k]))
            vocab = set(rc) | set(pc)
            V = len(vocab)
            tr, tp = sum(rc.values()) + SMOOTH * V, sum(pc.values()) + SMOOTH * V
            vals = [math.log((rc[f] + SMOOTH) / tr) - math.log((pc[f] + SMOOTH) / tp)
                    for w in ws for f in form_feats(w) if f in vocab]
            if vals:
                leans.append(np.mean(vals))
        if leans:
            page_lean[p.name] = (float(np.mean(leans)), len(ws), p.leaf)
    # sheets
    def sheet_of(leaf):
        r = table.get(leaf)
        return r["bifolio"] if r else leaf
    sheets = defaultdict(list)
    for name, (v, nw, leaf) in page_lean.items():
        sheets[sheet_of(leaf)].append((v, nw, leaf))
    late_ids = {sheet_of(a) for a, b in LATE_SHEETS}
    score = {s: sum(v * nw for v, nw, _ in xs) / sum(nw for _, nw, _ in xs) for s, xs in sheets.items()}
    late_present = [s for s in late_ids if s in score]
    ids = sorted(score)
    vals = np.array([score[s] for s in ids])
    late_idx = [ids.index(s) for s in late_present]
    floor = recipe_words >= 200 and len(late_present) == 2
    if len(late_present) != 2 or len(ids) < 4:
        return {"statistic": None, "p": 1.0, "floor met": False, "size": recipe_words,
                "late sheets scored": len(late_present)}
    tot = vals.sum()
    def stat(ix):
        m = vals[list(ix)].mean()
        return m - (tot - vals[list(ix)].sum()) / (len(vals) - 2)
    real = stat(late_idx)
    allst = np.array([stat(c) for c in itertools.combinations(range(len(ids)), 2)])
    p = float(np.mean(allst >= real - 1e-12))
    fresh_sheets = sorted({sheet_of(l) for l in fresh_leaves if sheet_of(l) in score})
    return {"statistic": float(real), "effect": float(real), "p": p, "floor met": floor, "size": recipe_words,
            "sheets": len(ids), "choices": len(allst), "rank of late pair": int(1 + np.sum(allst > real + 1e-12)),
            "late sheet leans": {s: score[s] for s in late_present}, "sheets with fresh pages": fresh_sheets}


# ----------------------------------------------------------------------------------------------- Holm and verdicts
def holm(pvals):
    """{test: p} -> {test: Holm-adjusted p} (step-down, monotone)."""
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    m = len(items)
    out, run = {}, 0.0
    for i, (t, p) in enumerate(items):
        run = max(run, min(1.0, (m - i) * p))
        out[t] = run
    return out


def verdicts(results, kept, open_effects):
    """confirmed: floor met and Holm-adjusted p <= 0.05 (the direction is built into the one-sided p).
    not confirmed: floor met, not confirmed, and the measured effect is at most half the open-page effect
    (or in the wrong direction).
    cannot tell: anything else (floor not met; or not passed while the effect is above half the open-page size)."""
    pv = {t: (results[t]["p"] if results[t].get("floor met") else 1.0) for t in kept}
    adj = holm(pv)
    out = {}
    for t in kept:
        r = results[t]
        if not r.get("floor met"):
            v = "cannot tell"
        elif adj[t] <= ALPHA:
            v = "confirmed"
        else:
            eff = r.get("effect")
            half = 0.5 * open_effects.get(t, float("nan"))
            v = "not confirmed" if (eff is not None and eff <= half) else "cannot tell"
        out[t] = {"p": pv[t], "p Holm": adj[t], "verdict": v}
    return out


# ----------------------------------------------------------------------------------------------- everything
def run_all(fresh, ref, table, glyphs, shuffles, seed, tests=None):
    tests = tests or CANDIDATES
    fresh_facts = leaf_facts(fresh, glyphs)
    ref_facts = leaf_facts(ref, glyphs)
    res = {}
    if "H1a" in tests:
        res["H1a"] = test_h1a(fresh_facts, ref_facts, table, shuffles, np.random.default_rng(seed + 1), seed + 1)
    if "H1b" in tests:
        res["H1b"] = test_h1b(fresh_facts, ref_facts, table, min(shuffles, 2000), np.random.default_rng(seed + 2),
                              seed + 2)
    if {"T2", "T3", "T4"} & set(tests):
        res.update(test_labels(fresh, ref, glyphs, shuffles, np.random.default_rng(seed + 3)))
    if "T5" in tests:
        res["T5"] = test_rings(fresh, glyphs, shuffles, np.random.default_rng(seed + 5))
    if "T7" in tests:
        res["T7"] = test_pol(fresh, shuffles, np.random.default_rng(seed + 7))
    if "T8" in tests:
        res["T8"] = test_twice(fresh, ref, table, glyphs, np.random.default_rng(seed + 8))
    return res
