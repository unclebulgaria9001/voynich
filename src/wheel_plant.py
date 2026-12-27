"""Round 17 wheel search: the planted proof, on FAKE wheels only.

A fake wheel copies the real structure (number of label lines, words per line, joined lengths) of the target sets
from results/wheel_structure.json. Its lines are decoy label lines from other open pages (never a target or
reserved page). In "plant" cells one set's labels are overwritten (first word of each line) by a candidate list put
through a known code, starting at a random place and going a random way round, with scribal noise. No real target
label is read here: the pool leaves the target and reserved pages out.

The decoy null (null 1) is the same for every fake case, because in the real run it is matched to the real
wheel's structure: it is computed once per family (B_PROOF decoy sets) and cached in
results/wheel_proofnull_<family>.json. The order-shuffle check (null 2) is computed per case, only when the
family chance value is at most 0.05.

    python -I src/wheel_plant.py --family A --null              # make the cached decoy null
    python -I src/wheel_plant.py --family A --cell sub_ref --start 0 --count 40
"""
import argparse
import json
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import wheel_core as cc
from loader import ROOT, glyphs, held_back_leaves, load

RESULTS = ROOT / "results"
STRUCT = json.loads((RESULTS / "wheel_structure.json").read_text(encoding="utf-8"))
NOISE = json.loads((RESULTS / "zodiac_noise.json").read_text(encoding="utf-8"))
SUB_RATE = NOISE["share of signs that differ, in words of equal length"]      # 0.013
INDEL_RATE = NOISE["share of words whose length in signs differs"]            # 0.039
SEED = 20261717
B_PROOF = 1000
R_PROOF = {"A": 200, "C": 120}
LEAD_P = cc.ALPHA / len(cc.HOLM_SET)        # strictest Holm step: 4 counted families (A, C, E, F)
EXCLUDE = set(t["page"] for t in STRUCT["targets"].values()) | set(STRUCT["reserved wheels (not used in this round at all)"])

# Lists NOT in the search, to show what an unlisted spelling or language does (a limit, not power).
NOT_LISTED = {
    "A": ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october",
          "november", "december"],
    "C": ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve",
          "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen", "twenty",
          "twentyone", "twentytwo", "twentythree", "twentyfour", "twentyfive", "twentysix", "twentyseven",
          "twentyeight", "twentynine"],
}

# cell -> (code, noise, which list). noise: none | copy | copy1 (copy + one label wrong) | signK (one sign wrong in
# K quarters of the labels) | swap (copy + two neighbouring labels swapped) ; list: random | <list name> | unlisted
CELLS = {
    "sub_none": ("sub", "none", "random"),
    "sub_copy": ("sub", "copy", "random"),
    "sub_ref": ("sub", "copy1", "random"),            # the reference setting for the power bar
    "sub_sign1": ("sub", "sign1", "random"),
    "sub_sign2": ("sub", "sign2", "random"),
    "sub_sign3": ("sub", "sign3", "random"),
    "sub_swap": ("sub", "swap", "random"),
    "subI2_ref": ("subI2", "copy1", "random"),
    "edges_copy": ("edges", "copy", "random"),
    "homo_copy": ("homo", "copy", "random"),
    "unlisted_copy": ("sub", "copy", "unlisted"),
    "roman_ref": ("sub", "copy1", "numerals_roman"),
    "latin_ref": ("sub", "copy1", "numbers_latin"),
    "week_ref": ("sub", "copy1", "week_latin"),
    "null_decoy": (None, None, None),                 # pure decoys, drawn like null 1
    "null_page": (None, "page", None),                # runs of consecutive label lines from one other page
    "null_like": (None, "like", None),                # the same, only runs whose mean length is within LIKE_TOL signs
    "scrambled": ("sub", "scramble", "random"),       # a coded list in random order: the order check should stop it
}


def setup(fam):
    pages = load()
    held = held_back_leaves()
    assert not any(p.leaf in held for p in pages)
    pool = cc.build_pool(pages, glyphs, EXCLUDE)
    del pages
    lists = cc.load_lists()[fam]
    prep = cc.Prepared(fam, lists, STRUCT["targets"])
    maker = cc.DecoyMaker(pool, STRUCT["targets"], prep.sets)
    freq = Counter(s for r in pool for w in r["words"] for s in glyphs(w))
    symbols = [s for s, _ in freq.most_common() if s not in ("c", "h", "i") and ord(s[0]) < 0xE000]
    return pool, lists, prep, maker, symbols, freq


def proof_null(fam, prep, maker):
    path = RESULTS / f"wheel_proofnull_{fam}.json"
    if path.exists():
        d = json.loads(path.read_text(encoding="utf-8"))
        return np.array(d["scores"])
    rng = np.random.default_rng([SEED, ord(fam)])
    t0 = time.time()
    D = cc.null_matrix(prep, maker, B_PROOF, rng)
    path.write_text(json.dumps({"family": fam, "types": prep.types, "B": B_PROOF, "seed": [SEED, ord(fam)],
                                "seconds": round(time.time() - t0, 1), "scores": D.tolist()}), encoding="utf-8")
    return D


def make_key(letters, symbols, rng, code):
    letters = sorted(letters)
    if code == "subI2":
        groups = ["iin", "in", "ir", "iir"]
        rng.shuffle(groups)
        k = min(4, len(letters) // 3)
        rest = list(rng.permutation(symbols[:max(len(letters) + 2, 20)]))
        syms = groups[:k] + rest[:len(letters) - k]
        rng.shuffle(syms)
    elif code == "homo":
        pool = list(symbols) + ["iin", "in", "ir", "iir"]
        need = 2 * len(letters)
        pool = (pool * (need // len(pool) + 1))[:need]
        syms = list(rng.permutation(pool))
        return {l: (syms[2 * i], syms[2 * i + 1]) for i, l in enumerate(letters)}
    else:
        syms = list(rng.permutation(symbols[:max(len(letters) + 2, 20)]))[:len(letters)]
    return {l: s for l, s in zip(letters, syms)}


def encode(word, key, code, symbols, weights, rng):
    if code == "homo":
        return [key[t][rng.integers(2)] for t in word]
    if code == "edges":
        mid = [symbols[i] for i in rng.choice(len(symbols), size=max(len(word) - 2, 0), p=weights)]
        return [key[word[0]]] + mid + ([key[word[-1]]] if len(word) > 1 else [])
    return [key[t] for t in word]


def copy_noise(seq, symbols, rng):
    seq = [s if rng.random() >= SUB_RATE else symbols[rng.integers(len(symbols))] for s in seq]
    if rng.random() < INDEL_RATE:
        if len(seq) > 1 and rng.random() < 0.5:
            del seq[rng.integers(len(seq))]
        else:
            seq.insert(rng.integers(len(seq) + 1), symbols[rng.integers(len(symbols))])
    return seq


def one_wrong_sign(seq, symbols, rng):
    seq = list(seq)
    j = rng.integers(len(seq))
    choices = [s for s in symbols[:20] if s != seq[j]]
    seq[j] = choices[rng.integers(len(choices))]
    return seq


LIKE_TOL = 1.5


def like_run(pool, n, want, rng):
    """A run of n consecutive label lines of one page whose mean joined length is within LIKE_TOL signs of want."""
    by_page = {}
    for r in pool:
        by_page.setdefault(r["page"], []).append(r)
    runs = {}
    for p, rs in by_page.items():
        ok = [i for i in range(len(rs) - n + 1) if abs(np.mean([r["jl"] for r in rs[i:i + n]]) - want) <= LIKE_TOL]
        if ok:
            runs[p] = ok
    p = sorted(runs)[rng.integers(len(runs))]
    st = runs[p][rng.integers(len(runs[p]))]
    return p, [list(r["words"]) for r in by_page[p][st:st + n]]


def page_run(pool, n, rng):
    by_page = {}
    for i, r in enumerate(pool):
        by_page.setdefault(r["page"], []).append(i)
    ok = [p for p, ix in by_page.items() if len(ix) >= n]
    if ok:
        ix = by_page[ok[rng.integers(len(ok))]]
        st = rng.integers(len(ix) - n + 1)
        return [list(pool[i]["words"]) for i in ix[st:st + n]]
    st = rng.integers(len(pool) - n + 1)               # no page long enough: a run across neighbouring pages
    return [list(pool[i]["words"]) for i in range(st, st + n)]


def one_case(fam, cell, rng, pool, lists, prep, maker, symbols, freq, D, dmin):
    code, noise, which = CELLS[cell]
    labelsets = maker.draw(rng)
    info = {}
    if noise == "page":
        labelsets = {s: page_run(pool, prep.n[s], rng) for s in prep.sets}
    elif noise == "like":
        for s in prep.sets:
            want = float(np.mean(STRUCT["targets"][s]["joined length in signs"]))
            info[s], labelsets[s] = like_run(pool, prep.n[s], want, rng)
    elif code is not None:
        s = prep.sets[rng.integers(len(prep.sets))]
        n = prep.n[s]
        if which == "random":
            names = [k for k, e in lists.items() if cc.list_for_n(e, n) is not None]
            name = names[rng.integers(len(names))]
            words, kind = cc.list_for_n(lists[name], n), lists[name]["kind"]
        elif which == "unlisted":
            name = "unlisted_english"
            words = [tuple(cc.norm(w)) for w in NOT_LISTED[fam][:n]]
            kind = "cycle" if fam == "A" else "run"
        else:
            name = which
            words, kind = cc.list_for_n(lists[name], n), lists[name]["kind"]
        perms, keys = cc.alignments(kind, n, len(words))
        row = rng.integers(len(keys))
        letters = {t for w in words for t in w}
        key = make_key(letters, symbols, rng, code)
        w_syms = np.array([freq[x] for x in symbols], dtype=float)
        w_syms /= w_syms.sum()
        seqs = [encode(words[perms[row, p]], key, code, symbols, w_syms, rng) for p in range(n)]
        if noise in ("copy", "copy1", "swap"):
            seqs = [copy_noise(q, symbols, rng) for q in seqs]
        if noise == "scramble":
            seqs = [seqs[p] for p in rng.permutation(n)]
        if noise.startswith("sign"):
            k = int(round(n * int(noise[-1]) / 4))
            for p in rng.choice(n, size=k, replace=False):
                seqs[p] = one_wrong_sign(seqs[p], symbols, rng)
        lines = [list(l) for l in labelsets[s]]
        for p in range(n):
            lines[p][0] = "".join(seqs[p])
        if noise == "copy1":
            p = rng.integers(n)
            lines[p][0] = pool[rng.integers(len(pool))]["words"][0]
        if noise == "swap":
            p = rng.integers(n)
            lines[p], lines[(p + 1) % n] = lines[(p + 1) % n], lines[p]
        labelsets[s] = lines
        info = {"set": s, "list": name, "alignment": list(map(int, keys[row]))}
    sc = prep.evaluate(labelsets)
    scores = [sc[t] for t in prep.types]
    m, fp = cc.family_p(scores, D, dmin)
    chk = None
    if fp <= 0.05:
        chk = cc.check_p(prep, labelsets, scores, R_PROOF[fam], rng)
    lead = bool(fp <= LEAD_P and chk is not None and chk <= cc.CHECK_MARK)
    return dict(info, scores=[round(x, 4) for x in scores], minp=m, family_p=fp, check_p=chk, lead=lead)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--family", required=True, choices=list(cc.FAMILIES))
    ap.add_argument("--null", action="store_true")
    ap.add_argument("--cell", choices=list(CELLS))
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--count", type=int, default=40)
    a = ap.parse_args()
    fam = a.family
    pool, lists, prep, maker, symbols, freq = setup(fam)
    t0 = time.time()
    D = proof_null(fam, prep, maker)
    if a.null:
        print(f"null for {fam}: {D.shape}, {time.time() - t0:.1f}s; hypotheses {prep.hypotheses()}")
        return
    if fam != "C" and a.cell in ("roman_ref", "latin_ref", "week_ref"):
        sys.exit("that cell is for family C")
    dmin = cc.decoy_minps(D)
    cases = []
    for i in range(a.start, a.start + a.count):
        rng = np.random.default_rng([SEED, ord(fam), list(CELLS).index(a.cell), i])
        cases.append(one_case(fam, a.cell, rng, pool, lists, prep, maker, symbols, freq, D, dmin))
    out = {"family": fam, "cell": a.cell, "setting": CELLS[a.cell], "start": a.start, "count": a.count,
           "seconds": round(time.time() - t0, 1), "cases": cases}
    path = RESULTS / f"wheel_planted_{fam}_{a.cell}_{a.start}.json"
    path.write_text(json.dumps(out, indent=0), encoding="utf-8")
    leads = sum(c["lead"] for c in cases)
    print(f"{fam} {a.cell} {a.start}+{a.count}: leads {leads}/{len(cases)}, {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
