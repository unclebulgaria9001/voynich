"""Round 17, family F: "similar pictures, shared words" (PICWORD-PLAN.md). Feature table, statistic and planted proof.

--features: builds the picture table from sources fixed beforehand and independent of the text, and writes it to
  data/picword/pictures.json BEFORE any word likeness is worked out:
    plant pages: the set of plant genera proposed for each page in data/plants/candidates_merged.json (published
      identifications and the three AI models' guesses from the drawings; rows marked as rejected left out);
    bathing pages: the kind of picture from relay pass 4 (pool, chain, single figures, mixed), checked for being tied
      to the sheet;
    recipe pages and wheels: counted only, to say why they are dropped.
  Picture likeness of two plant pages = shared genera / genera of either (Jaccard). It also counts, per group of the
  same section, writing style and scribe, the usable pairs of pages on DIFFERENT sheets and the sheet shuffles.
  No word is read by --features.
Statistic (used by the proof and by src/picword_real.py): over pairs of pages on different sheets inside one group,
  the correlation of picture likeness with word likeness (both as ranks within the group), pooled over the kept
  groups weighted by pairs. Word likeness two fixed ways: W1 shared whole words (distinct words in both / in either,
  on equal-size samples), W2 spelling habits (mean of 1 - Jensen-Shannon divergence of first signs, last signs and
  all signs, as SHEET-PLAN.md). Comparison K1: all cross-sheet pairs; K2: word likeness minus its mean in the same
  band of distance apart in the book (leaf numbers 1-3, 4-8, 9-16, 17-32, 33+ apart). Four values (W1/W2 x K1/K2);
  the family statistic is the smallest chance value (min-p), judged against the shuffles' own.
Chance test: the picture features moved between sheets inside each group, whole sheets at a time (a sheet's pages
  move together to a sheet with the same number of usable pages, page order kept), so sheets stay together.

    python -I src/picword_pairs.py --features
    python -I src/picword_pairs.py --proof --cell strong --start 0 --count 50
"""
import argparse
import json
import math
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, glyphs, held_back_leaves, load

RESULTS = ROOT / "results"
PICS = ROOT / "data/picword/pictures.json"
SEED = 20261767
MIN_PAGE_WORDS = 30
CAP = 400
SAMPLES = 10
BANDS = (3, 8, 16, 32)
MIN_GROUP_PAGES, MIN_GROUP_SHEETS, MIN_SHUFFLES = 10, 5, 1000
P_REAL, P_PROOF = 2000, 1000
LEAD_P = 0.05 / 4                       # strictest Holm step over the counted families A, C, E, F
CELLS = ("null", "strong", "medium", "weak", "sheet_only", "near_only")
PLANT_RATE = {"strong": 0.10, "medium": 0.05, "weak": 0.02}
OTHER_RATE = 0.10

# relay pass 4, section 1a (results/relay/NOTES.md): kind of picture on each open bathing page.
BATH_KIND = {"f75r": "pool", "f75v": "pool", "f76v": "chain", "f77r": "single", "f77v": "single", "f78r": "pool",
             "f78v": "pool", "f79r": "chain", "f79v": "chain", "f81r": "pool", "f81v": "pool", "f82r": "mixed",
             "f82v": "mixed", "f84r": "pool", "f84v": "pool"}


def leafno(leaf):
    m = re.match(r"f(\d+)", leaf)
    return int(m.group(1)) if m else 999


def meta_of(pages):
    return {p.name: {"section": p.section, "style": p.language or "none", "scribe": p.hand,
                     "sheet": f"{p.quire}{p.bifolio}", "leaf": leafno(p.leaf)} for p in pages}


def n_shuffles(sizes):
    return math.prod(math.factorial(c) for c in Counter(sizes).values())


# ------------------------------------------------------------------ the feature table (no words)
def features():
    pages = load()
    held = held_back_leaves()
    assert not any(p.leaf in held for p in pages)
    meta = meta_of(pages)
    rows = json.loads((ROOT / "data/plants/candidates_merged.json").read_text(encoding="utf-8"))
    neg_keys = [k for k in rows[0] if "neg" in k.lower() or "reject" in k.lower()]
    genera = defaultdict(set)
    used = 0
    for r in rows:
        if any(r.get(k) in (True, "yes", "negative", 1) for k in neg_keys):
            continue
        g = (r.get("scientific_name") or "").strip().split()
        if not g or not g[0][:1].isupper():
            continue
        if r["folio"] in meta:
            genera[r["folio"]].add(g[0].lower())
            used += 1
    groups = defaultdict(list)
    for name, gs in genera.items():
        m = meta[name]
        groups[(m["section"], m["style"], m["scribe"])].append(name)
    out_groups, kept = {}, []
    for key, names in sorted(groups.items()):
        names = sorted(names, key=lambda x: (meta[x]["leaf"], x))
        sheets = defaultdict(list)
        for x in names:
            sheets[meta[x]["sheet"]].append(x)
        pairs = sum(1 for i, a in enumerate(names) for b in names[i + 1:] if meta[a]["sheet"] != meta[b]["sheet"])
        shuf = n_shuffles([len(v) for v in sheets.values()])
        ok = len(names) >= MIN_GROUP_PAGES and len(sheets) >= MIN_GROUP_SHEETS and shuf >= MIN_SHUFFLES
        out_groups["/".join(key)] = {"pages": len(names), "sheets": len(sheets), "cross-sheet pairs": pairs,
                                     "sheet shuffles": shuf if shuf < 10 ** 15 else ">1e15", "kept": ok}
        if ok:
            kept.append({"group": "/".join(key), "pages": names})
    # bathing: is the kind of picture tied to the sheet?
    bs = defaultdict(set)
    for x, k in BATH_KIND.items():
        bs[meta[x]["sheet"]].add(k)
    same_kind_cross = sum(1 for a in BATH_KIND for b in BATH_KIND if a < b and BATH_KIND[a] == BATH_KIND[b]
                          and meta[a]["sheet"] != meta[b]["sheet"])
    bath = {"pages": len(BATH_KIND), "sheets": len(bs), "kinds on each sheet": {s: sorted(v) for s, v in bs.items()},
            "same-kind pairs on different sheets": same_kind_cross,
            "sheet shuffles": n_shuffles([sum(1 for x in BATH_KIND if meta[x]["sheet"] == s) for s in bs]),
            "kept": False,
            "why dropped": "kind of picture goes largely by sheet (relay lead 27) and the sheet shuffles are too few"}
    recipe = sorted({meta[x]["sheet"] for x in meta if meta[x]["section"] == "pharmaceutical"})
    wheels = sorted({meta[x]["sheet"] for x in meta if meta[x]["section"] in ("astronomical", "zodiac", "cosmological")})
    table = {"what": "family F picture table, frozen before any word likeness was worked out (PICWORD-PLAN.md)",
             "made by": "src/picword_pairs.py --features",
             "source": "data/plants/candidates_merged.json (published identifications and AI-model guesses from the "
                       "drawings, see data/plants/README.md and PLANTS-AI.md); rows marked negative left out; "
                       "genus = first word of the Latin name",
             "likeness": "Jaccard of the two pages' genus sets",
             "rows used": used, "genera": {x: sorted(v) for x, v in sorted(genera.items())},
             "groups": out_groups, "kept groups": kept, "bathing": bath,
             "recipe pages": {"sheets": recipe, "kept": False, "why dropped": f"only {len(recipe)} sheets"},
             "wheels": {"sheets": wheels, "kept": False,
                        "why dropped": "one scribe on about five sheets of different make-up; too few sheet shuffles, "
                                       "and kind of drawing (wheel or zodiac ring) goes with the sheet"}}
    PICS.parent.mkdir(parents=True, exist_ok=True)
    PICS.write_text(json.dumps(table, indent=1), encoding="utf-8")
    summary = {k: v for k, v in table.items() if k != "genera"}
    (RESULTS / "picword_pictures.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    print(json.dumps({k: summary[k] for k in ("rows used", "groups", "bathing", "recipe pages", "wheels")}, indent=1))


# ------------------------------------------------------------------ statistic
class Design:
    """The fixed pair structure of the kept groups: pages, sheets, leaf numbers, picture likeness ranks."""

    def __init__(self, table, meta):
        self.groups = []
        for g in table["kept groups"]:
            names = g["pages"]
            gen = [set(table["genera"][x]) for x in names]
            n = len(names)
            pic = np.zeros((n, n))
            for i in range(n):
                for j in range(i + 1, n):
                    u = len(gen[i] | gen[j])
                    pic[i, j] = pic[j, i] = len(gen[i] & gen[j]) / u if u else 0.0
            sheet = [meta[x]["sheet"] for x in names]
            leaf = np.array([meta[x]["leaf"] for x in names])
            iu, ju = np.triu_indices(n, 1)
            cross = np.array([sheet[a] != sheet[b] for a, b in zip(iu, ju)])
            iu, ju = iu[cross], ju[cross]
            dist = np.abs(leaf[iu] - leaf[ju])
            band = np.searchsorted(np.array(BANDS), dist, side="left")
            # sheet blocks for the shuffle: sheets with the same number of pages swap, page order kept
            blocks = defaultdict(list)
            for x_i, s in enumerate(sheet):
                blocks[s].append(x_i)
            by_size = defaultdict(list)
            for s, ix in blocks.items():
                by_size[len(ix)].append(ix)
            self.groups.append({"group": g["group"], "names": names, "pic": pic, "iu": iu, "ju": ju,
                                "band": band, "by_size": dict(by_size), "n": n, "sheet_of": sheet,
                                "leaves": [int(x) for x in leaf]})

    def shuffle(self, g, rng):
        perm = np.arange(g["n"])
        for size, sheets in g["by_size"].items():
            order = rng.permutation(len(sheets))
            for dst, src in zip(sheets, [sheets[k] for k in order]):
                perm[dst] = src
        return perm


def rank(v):
    o = np.argsort(v, kind="mergesort")
    r = np.empty(len(v))
    r[o] = np.arange(len(v))
    _, inv, cnt = np.unique(v, return_inverse=True, return_counts=True)
    return (np.bincount(inv, weights=r) / cnt)[inv]


def std(v):
    s = v.std()
    return (v - v.mean()) / s if s > 0 else np.zeros_like(v)


def jsd_sim(P):
    """P: (pages, k) shares. -> (pages, pages) 1 - Jensen-Shannon divergence (base 2)."""
    P = P + 1e-12
    out = np.zeros((len(P), len(P)))
    for i in range(len(P)):
        M = (P[i] + P) / 2
        a = (P[i] * np.log2(P[i] / M)).sum(1)
        b = (P * np.log2(P / M)).sum(1)
        out[i] = 1 - (a + b) / 2
    return out


def word_matrices(words, rng):
    """words: list of word lists (one group). -> W1, W2 (pages x pages), on equal-size samples, mean of SAMPLES."""
    n = min(CAP, min(len(w) for w in words))
    k = len(words)
    W1 = np.zeros((k, k))
    W2 = np.zeros((k, k))
    for _ in range(SAMPLES):
        samp = [[ws[i] for i in rng.choice(len(ws), size=n, replace=False)] for ws in words]
        sets = [set(s) for s in samp]
        for i in range(k):
            for j in range(i + 1, k):
                u = len(sets[i] | sets[j])
                W1[i, j] += len(sets[i] & sets[j]) / u if u else 0
        feats = []
        for pos in ("first", "last", "all"):
            vocab, rows = {}, []
            for s in samp:
                c = Counter()
                for w in s:
                    g = glyphs(w)
                    if pos == "first":
                        c[g[0]] += 1
                    elif pos == "last":
                        c[g[-1]] += 1
                    else:
                        c.update(g)
                rows.append(c)
                for x in c:
                    vocab.setdefault(x, len(vocab))
            M = np.zeros((k, len(vocab)))
            for i, c in enumerate(rows):
                for x, v in c.items():
                    M[i, vocab[x]] = v
            M /= M.sum(1, keepdims=True)
            feats.append(jsd_sim(M))
        W2 += sum(feats) / 3
    W1 = (W1 + W1.T) / SAMPLES
    W2 = W2 / SAMPLES
    return W1, W2


def prepare(design, words_by_group, rng):
    """Per group: standardised ranked word-likeness vectors for the four hypotheses (W1/W2 x K1/K2)."""
    prep = []
    for g, words in zip(design.groups, words_by_group):
        W1, W2 = word_matrices(words, rng)
        vecs = []
        for W in (W1, W2):
            w = W[g["iu"], g["ju"]]
            vecs.append(std(rank(w)))                                     # K1
            res = w.copy()
            for b in np.unique(g["band"]):
                res[g["band"] == b] -= w[g["band"] == b].mean()
            vecs.append(std(rank(res)))                                   # K2
        prep.append(np.array(vecs))
    return prep


def stat(design, prep, perms=None):
    """-> (4,) pooled correlations of picture likeness with each word-likeness vector."""
    tot, out = 0, np.zeros(4)
    for gi, (g, V) in enumerate(zip(design.groups, prep)):
        p = np.arange(g["n"]) if perms is None else perms[gi]
        pv = std(rank(g["pic"][p[g["iu"]], p[g["ju"]]]))
        m = len(pv)
        out += (V @ pv)
        tot += m
    return out / tot


def test(design, prep, P, rng):
    real = stat(design, prep)
    null = np.array([stat(design, prep, [design.shuffle(g, rng) for g in design.groups]) for _ in range(P)])
    B = len(null)
    m = min((1 + int((null[:, j] >= real[j] - 1e-12).sum())) / (B + 1) for j in range(4))
    own = np.array([min(int((null[:, j] >= null[b, j] - 1e-12).sum()) / B for j in range(4)) for b in range(B)])
    p = (1 + int((own <= m + 1e-12).sum())) / (B + 1)
    return {"r": [round(float(x), 4) for x in real], "minp": m, "p": p}


# ------------------------------------------------------------------ planted proof (fake text, real structure)
def standin_text(pages):
    """Running text from pages outside every kept group: the Currier B starred pages (as in TWICE-PLAN.md)."""
    return [w for p in pages if p.section == "stars" for l in p.lines if l.kind[:1] == "P" for w in l.words
            if "?" not in w]


def fake_words(design, lengths, source, rng, cell, table):
    out = []
    plant_vocab = {}
    for g, lens in zip(design.groups, lengths):
        names = g["names"]
        pages = []
        for L in lens:
            st = rng.integers(len(source) - L)
            pages.append(list(source[st:st + L]))
        rate = PLANT_RATE.get(cell, OTHER_RATE)
        for i, x in enumerate(names):
            if cell in PLANT_RATE:
                owners = sorted(table["genera"][x])
            elif cell == "sheet_only":
                owners = ["sheet:" + g["sheet_of"][i]]
            elif cell == "near_only":
                owners = ["near:" + str(g["leaves"][i] // 4), "near:" + str((g["leaves"][i] + 2) // 4)]
            else:
                owners = []
            if not owners:
                continue
            for k in range(len(pages[i])):
                if rng.random() < rate:
                    o = owners[rng.integers(len(owners))]
                    if o not in plant_vocab:
                        plant_vocab[o] = "".join(rng.choice(list("okedyaltrchsh"), size=6)) + "q"
                    pages[i][k] = plant_vocab[o]
        out.append(pages)
    return out


def proof(cell, start, count):
    pages = load()
    held = held_back_leaves()
    assert not any(p.leaf in held for p in pages)
    meta = meta_of(pages)
    table = json.loads(PICS.read_text(encoding="utf-8"))
    design = Design(table, meta)
    by_name = {p.name: p for p in pages}
    lengths = [[max(MIN_PAGE_WORDS, sum(len(l.words) for l in by_name[x].lines if l.kind[:1] == "P"))
                for x in g["names"]] for g in design.groups]
    source = standin_text(pages)
    del pages, by_name
    t0 = time.time()
    cases = []
    for i in range(start, start + count):
        rng = np.random.default_rng([SEED, CELLS.index(cell), i])
        words = fake_words(design, lengths, source, rng, cell, table)
        res = test(design, prepare(design, words, rng), P_PROOF, rng)
        res["lead"] = bool(res["p"] <= LEAD_P)
        cases.append(res)
    out = {"what": "family F planted proof (fake text from the starred pages poured into the kept groups' real "
                   "structure; real picture table)", "cell": cell, "start": start, "count": count,
           "seconds": round(time.time() - t0, 1), "cases": cases}
    (RESULTS / f"picword_pairsproof_{cell}_{start}.json").write_text(json.dumps(out, indent=0), encoding="utf-8")
    print(cell, start, count, "leads", sum(c["lead"] for c in cases), f"{time.time() - t0:.1f}s")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--features", action="store_true")
    ap.add_argument("--proof", action="store_true")
    ap.add_argument("--cell", choices=CELLS)
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--count", type=int, default=50)
    a = ap.parse_args()
    if a.features:
        features()
    if a.proof:
        proof(a.cell, a.start, a.count)


if __name__ == "__main__":
    main()
