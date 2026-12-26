"""Fake held-back sets for the dry run of HELDBACK-PLAN.md, drawn from OPEN pages only, and the matching "null" fakes.

    from heldback_fake import fake_set, null_pages
    pages = fake_set(seed)                 # open leaves with the make-up of the 21 leaves to be opened
    nulls = null_pages(pages, seed)        # {claim: pages with that claim's structure destroyed or set to its boundary}

    python -I src/heldback_fake.py --calibrate      # fit the three planting rates below on all open pages

The make-up comes from NAMES ONLY: data/holdout.json (which pages belong to which held-back leaf) and
results/heldback_reserve.json (the leaf groups and the 4 reserve leaves). No held-back page is loaded or counted.
Fake sets use loader.load() (open pages only); every page drawn is checked to be on an open leaf.

A fake set takes, inside each group (section and Currier language), as many open leaves as the real set has opened
leaves, drawn by the seed, and then matches the real set's page count in that group: draws are repeated (up to 500
tries) to hit it, and if whole leaves cannot hit it, pages are dropped at random from the drawn leaves.

Null fakes, one per primary claim, each made from the fake set with the claim's own matching shuffle:
  P1  the ch/sh and k/t choice dealt again among words of the same stem across the set (Currier B)
  P2  half the line breaks moved: the boundary of "M4 < 0.5" (MOVE_SHARE fitted so all open B pages give M4 = 0.5)
  P3  lines (below each paragraph's first) put in a random order inside their paragraph
  P4  all four spelling choices dealt again among words of the same stem across the set (Currier B)
  P5  words shuffled inside each page, then a share (BREAK_REPEATS) of the repeats broken: the boundary "0.73 of chance"
  P6  the Currier A and B labels dealt again among the set's A and B pages: the boundary "B minus A = 0"
  P7  straight-down copies planted at the rate (PLANT_UNDER) that gives the mark 1.13 on all open pages
  P8  label words replaced by own-section words at the rate (PLANT_LABEL) that gives 1.10 on all open pages
"""
import copy
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import HOLDOUT, ROOT, glyphs, held_back_leaves, leaf_of, load  # noqa: E402

SKY = {"astronomical": "sky", "cosmological": "sky", "zodiac": "sky"}
RESERVE_FILE = ROOT / "results" / "heldback_reserve.json"
CAL_FILE = ROOT / "results" / "heldback_null_calibration.json"
NULL_SEED_OFFSET = 777

# Fitted by --calibrate on all open pages; the values used are read from results/heldback_null_calibration.json.
MOVE_SHARE = None      # share of line breaks moved (P2)
PLANT_UNDER = None     # share of words replaced by the word straight above (P7)
PLANT_LABEL = None     # share of label words replaced by a word of their own section (P8)
BREAK_REPEATS = None   # share of repeats broken after the within-page shuffle (P5)

_OPEN = None


def open_pages():
    global _OPEN
    if _OPEN is None:
        _OPEN = load()                                     # open pages only
    return _OPEN


def target_makeup():
    """{(group, language): (leaves, pages)} of the 21 leaves to be opened, from names only."""
    hold = json.loads(HOLDOUT.read_text(encoding="utf-8"))
    res = json.loads(RESERVE_FILE.read_text(encoding="utf-8"))
    groups = {leaf: tuple(g) for leaf, g in res["opened leaf groups"].items()}
    pages = defaultdict(int)
    for name in hold["pages"]:
        if name == "f116v":                                # later writing; the loader drops it
            continue
        leaf = leaf_of(name)
        if leaf in groups:
            pages[leaf] += 1
    out = defaultdict(lambda: [0, 0])
    for leaf, g in groups.items():
        out[g][0] += 1
        out[g][1] += pages[leaf]
    return {g: tuple(v) for g, v in out.items()}


def open_groups():
    by_leaf = defaultdict(list)
    for p in open_pages():
        by_leaf[p.leaf].append(p)
    groups = defaultdict(list)
    for leaf, ps in by_leaf.items():
        labels = [(SKY.get(p.section, p.section), p.language or "none") for p in ps]
        groups[max(set(labels), key=labels.count)].append(leaf)
    return groups, by_leaf


def fake_set(seed):
    rng = random.Random(seed)
    groups, by_leaf = open_groups()
    held = held_back_leaves()
    chosen = []
    for g in sorted(target_makeup()):
        k, want = target_makeup()[g]
        pool = sorted(groups[g], key=lambda x: int(x[1:].split("-")[0]))
        best = None
        for _ in range(500):
            pick = rng.sample(pool, k)
            n = sum(len(by_leaf[x]) for x in pick)
            score = (abs(n - want), n < want)
            if best is None or score < best[0]:
                best = (score, pick)
            if n == want:
                break
        pages = [p for x in best[1] for p in by_leaf[x]]
        while len(pages) > want:
            counts = defaultdict(int)
            for p in pages:
                counts[p.leaf] += 1
            can = [i for i, p in enumerate(pages) if counts[p.leaf] > 1]
            if not can:
                break
            pages.pop(rng.choice(can))
        chosen += pages
    assert not any(p.leaf in held for p in chosen)
    return copy.deepcopy(chosen)


# ----------------------------------------------------------------------------------------------- rewriting helpers
def para_lines(p):
    return [l for l in p.lines if l.kind[:1] == "P" and l.words]


def set_words(line, words):
    line.words = list(words)
    line.gaps = ["."] * max(len(words) - 1, 0)
    line.hands = [line.hand] * len(words)


def first_pair(a, b):
    def f(g):
        for i, x in enumerate(g):
            if x in (a, b):
                return i
        return None
    return f


def switch_of(name):
    """(finder, rebuild): finder(g) -> (stem, value) or None; rebuild(g, value) -> new word string."""
    import heldback_run as h
    fn = h.SWITCHES[name]
    if name in ("k / t", "ch / sh"):
        a, b = ("k", "t") if name == "k / t" else ("ch", "sh")
        at = first_pair(a, b)

        def rebuild(g, v):
            i = at(g)
            return "".join(g[:i]) + (b if v else a) + "".join(g[i + 1:])
    elif name == "-ain / -aiin":
        def rebuild(g, v):
            stem = fn(g)[0]
            return stem + ("aiin" if v else "ain")
    else:
        def rebuild(g, v):
            stem = fn(g)[0]
            body, end = stem.split("|")
            return body + "e" * (v + 1) + end
    return fn, rebuild


def deal_switches(pages, names, rng, lang="B"):
    for name in names:
        fn, rebuild = switch_of(name)
        spots = []
        for p in pages:
            if p.language != lang:
                continue
            for l in para_lines(p):
                for i, w in enumerate(l.words):
                    g = tuple(glyphs(w))
                    r = fn(g) if g else None
                    if r:
                        spots.append((l, i, g, r[0], r[1]))
        by_stem = defaultdict(list)
        for k, s in enumerate(spots):
            by_stem[s[3]].append(k)
        for ks in by_stem.values():
            vals = [spots[k][4] for k in ks]
            rng.shuffle(vals)
            for k, v in zip(ks, vals):
                l, i, g, _s, _v = spots[k]
                l.words[i] = rebuild(g, v)
    return pages


def paragraphs(p):
    out, cur = [], []
    for l in p.lines:
        if l.kind[:1] != "P" or not l.words:
            continue
        if l.starts_paragraph and cur:
            out.append(cur)
            cur = []
        cur.append(l)
    if cur:
        out.append(cur)
    return out


def move_breaks(pages, share, rng):
    for p in pages:
        for para in paragraphs(p):
            if len(para) < 2:
                continue
            words = [w for l in para for w in l.words]
            cuts = list(np.cumsum([len(l.words) for l in para])[:-1])
            for j in range(len(cuts)):
                if rng.random() < share:
                    lo = (cuts[j - 1] if j > 0 else 0) + 1
                    hi = (cuts[j + 1] if j + 1 < len(cuts) else len(words)) - 1
                    options = [cuts[j] + d for d in (-2, -1, 1, 2) if lo <= cuts[j] + d <= hi]
                    if options:
                        cuts[j] = rng.choice(options)
            edges = [0] + cuts + [len(words)]
            for l, a, b in zip(para, edges, edges[1:]):
                if l.words != words[a:b]:
                    set_words(l, words[a:b])
    return pages


def shuffle_lines(pages, rng):
    for p in pages:
        for para in paragraphs(p):
            body = para[1:]
            contents = [(l.words, l.gaps, l.hands) for l in body]
            rng.shuffle(contents)
            for l, (w, g, h) in zip(body, contents):
                l.words, l.gaps, l.hands = w, g, h
    return pages


def repeats_at_boundary(pages, share, rng, lang="B"):
    for p in pages:
        if p.language != lang:
            continue
        lines = para_lines(p)
        flat = [w for l in lines for w in l.words]
        rng.shuffle(flat)
        reps = [i for i in range(1, len(flat)) if flat[i] == flat[i - 1]]
        for i in reps:
            if rng.random() < share and flat[i] == flat[i - 1]:
                cands = [j for j in range(len(flat)) if flat[j] != flat[i]
                         and (j == 0 or flat[j - 1] != flat[i]) and (j + 1 >= len(flat) or flat[j + 1] != flat[i])]
                if cands:
                    j = rng.choice(cands)
                    flat[i], flat[j] = flat[j], flat[i]
        k = 0
        for l in lines:
            n = len(l.words)
            set_words(l, flat[k:k + n])
            k += n
    return pages


def deal_languages(pages, rng):
    ab = [p for p in pages if p.language in ("A", "B")]
    labels = [p.language for p in ab]
    rng.shuffle(labels)
    for p, lab in zip(ab, labels):
        p.language = lab
        for l in p.lines:
            l.language = lab
    return pages


def mutate(g, signs, rng):
    g = list(g)
    k = rng.randrange(len(g))
    g[k] = rng.choice([s for s in signs if s != g[k]])
    return "".join(g)


def plant_under(pages, q, rng):
    for p in pages:
        if p.language not in ("A", "B"):
            continue
        lines = [l for l in p.lines if l.kind and l.kind[0] == "P" and any(glyphs(w) for w in l.words)]
        signs = sorted({s for l in lines for w in l.words for s in glyphs(w)})
        for n in range(1, len(lines)):
            above = [tuple(glyphs(w)) for w in lines[n - 1].words if glyphs(w)]
            cur = list(lines[n].words)
            if not above:
                continue
            la = np.array([len(x) for x in above], float)
            pa = (np.cumsum(la) - la / 2) / la.sum()
            gc = [tuple(glyphs(w)) for w in cur]
            lc = np.array([max(len(x), 1) for x in gc], float)
            pc = (np.cumsum(lc) - lc / 2) / lc.sum()
            for k in range(len(cur)):
                if rng.random() < q:
                    src = above[int(np.argmin(np.abs(pa - pc[k])))]
                    cur[k] = "".join(src) if rng.random() < 0.5 else mutate(src, signs, rng)
            set_words(lines[n], cur)
    return pages


def plant_labels(pages, f, rng):
    ctx = defaultdict(list)
    for p in pages:
        for l in p.lines:
            if l.kind and l.kind[0] in "PCR":
                ctx[p.section] += [w for w in l.words if glyphs(w)]
    for p in pages:
        if not ctx[p.section]:
            continue
        for l in p.lines:
            if l.kind and l.kind[0] == "L":
                new = [rng.choice(ctx[p.section]) if rng.random() < f else w for w in l.words]
                l.words = new
    return pages


def null_pages(pages, seed, move=None, q=None, f=None):
    cal = json.loads(CAL_FILE.read_text(encoding="utf-8")) if CAL_FILE.exists() else {}
    move = cal.get("MOVE_SHARE") if move is None else move
    q = cal.get("PLANT_UNDER") if q is None else q
    f = cal.get("PLANT_LABEL") if f is None else f
    br = cal.get("BREAK_REPEATS")
    out = {}
    make = {
        "P1": lambda pg, r: deal_switches(pg, ["ch / sh", "k / t"], r),
        "P2": lambda pg, r: move_breaks(pg, move, r),
        "P3": lambda pg, r: shuffle_lines(pg, r),
        "P4": lambda pg, r: deal_switches(pg, ["-ain / -aiin", "one e / two e", "k / t", "ch / sh"], r),
        "P5": lambda pg, r: repeats_at_boundary(pg, br, r),
        "P6": lambda pg, r: deal_languages(pg, r),
        "P7": lambda pg, r: plant_under(pg, q, r),
        "P8": lambda pg, r: plant_labels(pg, f, r),
    }
    for i, (cid, fn) in enumerate(make.items()):
        out[cid] = fn(copy.deepcopy(pages), random.Random(seed * 100 + NULL_SEED_OFFSET + i))
    return out


# ----------------------------------------------------------------------------------------------- calibration
def calibrate():
    import heldback_run as h
    pages = open_pages()
    res = {"what": "planting rates for the boundary null fakes, fitted on ALL OPEN pages (no held-back page)",
           "fits": {}}

    def fit(name, grid, value_of, target, reps=3):
        rows = []
        for x in grid:
            vals = [value_of(x, s) for s in range(reps)]
            rows.append((x, float(np.mean(vals))))
            print(name, x, round(rows[-1][1], 4), flush=True)
        res["fits"][name] = {"target": target, "grid": rows}
        # straight-line interpolation between the two grid points around the target
        for (x0, y0), (x1, y1) in zip(rows, rows[1:]):
            if (y0 - target) * (y1 - target) <= 0 and y1 != y0:
                return x0 + (target - y0) * (x1 - x0) / (y1 - y0)
        return min(rows, key=lambda r: abs(r[1] - target))[0]

    B = [p for p in pages if p.language == "B" and para_lines(p)]

    def m4_of(x, s):
        pg = move_breaks(copy.deepcopy(B), x, random.Random(s))
        return h.TieText(pg).m3_m4(1)[1]
    res["MOVE_SHARE"] = fit("P2 M4 after moving breaks", [0.3, 0.45, 0.6, 0.75, 0.9], m4_of, 0.5, reps=2)

    AB = [p for p in pages if p.language in ("A", "B")]

    def under_of(x, s):
        pg = plant_under(copy.deepcopy(AB), x, random.Random(s))
        rows = h.under_table(pg)
        return sum(r[1] for r in rows) / sum(r[2] for r in rows)
    res["PLANT_UNDER"] = fit("P7 ratio after planting", [0.0, 0.004, 0.008, 0.012, 0.016], under_of, h.UNDER_MARK,
                             reps=2)

    def label_of(x, s):
        pg = plant_labels(copy.deepcopy(pages), x, random.Random(s))
        o, n, _t, _s = h.section_rates(h.LabelData(pg))
        return o / n
    res["PLANT_LABEL"] = fit("P8 ratio after planting", [0.4, 0.55, 0.7, 0.85, 1.0], label_of, h.LABEL_MARK, reps=2)

    Bp = [p for p in pages if p.language == "B"]

    def rep_of(x, s):
        pg = repeats_at_boundary(copy.deepcopy(Bp), x, random.Random(s))
        r = h.stat_repeats(pg, 1000, np.random.default_rng(s))
        return r["value"]
    res["BREAK_REPEATS"] = fit("P5 ratio after shuffling and breaking repeats", [0.1, 0.17, 0.24, 0.31], rep_of, 0.73,
                               reps=6)
    CAL_FILE.write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k != "fits"}, indent=1))


if __name__ == "__main__":
    if "--calibrate" in sys.argv:
        calibrate()
    else:
        mk = target_makeup()
        print({f"{g[0]} {g[1]}": v for g, v in mk.items()})
        pg = fake_set(1)
        print(len(pg), sorted({p.leaf for p in pg}, key=lambda x: int(x[1:].split("-")[0])))
