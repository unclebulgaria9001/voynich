"""NEIGHREP step 2: run the planned text kinds, once. FIRST ("explore") HALF layout only, Currier B.

    python -I src/neighrep_run.py list            # print the planned cells (no text is made)
    python -I src/neighrep_run.py <group>         # groups: see GROUPS; results/neighrep_<group>.json
    python -I src/neighrep_run.py <group> <part> <nparts>   # the same cells in shorter runs: neighrep_<group><part>.json

Every cell, sample count and seed is fixed in results/neighrep_plan.json, written before any group was run.
A group that already has a result file is not run again.
"""
import random
import sys
import time
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import json

import controls as c
import neighrep_common as nc
import numbers_make as nm
import numbers_run as nr
from loader import glyphs
from make_compare_texts import read

N = 10                                   # samples per cell (makers: the 3 saved seeds each)
L = nc.LANGS
SHORT = {"latin_1484_travel": "Latin", "italian_1350s_chronicle": "Italian", "german_1464_building": "German",
         "hebrew_1204_philosophy": "Hebrew"}

# (kind number, kind, variant, source, role)   role: "match" (judged against the book) or "check" (planted check)
CELLS = []
CELLS += [(1, "plain prose", "plain", s, "match") for s in L]
CELLS += [(2, "simple substitution", "letters swapped", "latin_1484_travel", "check")]
for cut in (1, 2, 3, "syl"):
    for s in L:
        if cut == "syl" and s.startswith("hebrew"):
            continue                       # Hebrew is written without vowels: the syllable rule cannot apply
        CELLS.append((3, "verbose cipher", f"breaks every {cut} letters" if cut != "syl" else "breaks at syllables",
                      s, "match"))
for v in ("one_to_one_top300", "many_to_one_top100_to_10"):
    CELLS += [(4, "code book", v, s, "match") for s in L]
for v in ("first 2 letters", "first 3 letters"):
    CELLS += [(5, "heavy abbreviation", v, s, "match") for s in L]
CELLS += [(5, "heavy abbreviation", "Latin endings cut", "latin_1484_travel", "match")]
CELLS += [(6, "list or recipes", "plant catalogue 1753", "latin_1753_catalogue", "match"),
          (6, "list or recipes", "recipes about 1390", "recipes_1390", "match")]
for v in ("roman small", "base amounts", "multi amounts", "table slow", "table fast"):
    CELLS.append((7, "numbers in a made-up numeral system", v, "numbers_make", "match"))
for rate in (0.005, 0.01):
    CELLS += [(8, "prose with words doubled", f"rate {rate}", s, "check") for s in L]
CELLS += [(9, "project text-makers", v, src, "match") for v, src in
          (("copy-and-change sample (Timm and Schinner)", "timm"), ("line-maker 2 (saved)", "maker_v2"),
           ("line-maker 5 (saved)", "maker_v5_full"))]
for k in (2, 3, 4):
    CELLS += [(10, "letter-chain gibberish", f"order {k}", s, "match") for s in L]
CELLS += [(11, "word-shuffled prose", "whole sample shuffled", s, "check") for s in L]
CELLS += [(12, "liturgical or poetic", "Gregorian chant texts, all", "gregobase", "match"),
          (12, "liturgical or poetic", "chant texts with refrains (Kyrie, psalm, responsory, varia)", "gregobase",
           "match"),
          (12, "liturgical or poetic", "Finnish verse (Kalevala)", "finnish_1849_verse", "match")]
for st in (8, 16, 32):
    CELLS.append((13, "syllable chant", f"stock of {st} syllables, Zipf law", "made", "match"))

GROUPS = {"a": (1, 2, 4, 5, 11), "b": (3,), "c": (6, 7, 9), "d": (8,), "e": (10,), "f": (12, 13)}
REFRAIN_PARTS = {"ky", "ps", "re", "rb", "va"}


def cell_id(cell):
    k, kind, v, s, role = cell
    return f"{k}|{v}|{s}"


def samples(cell, meta, size, cache):
    """Yield (sample name, pages, signs) for one cell."""
    k, kind, v, s, role = cell
    rng_of = lambda i: random.Random(f"neighrep|{nc.SEED}|{k}|{v}|{s}|{i}")
    if k == 9:
        if s == "timm":
            words = nr.sample_words()
            for i in range(N):
                yield f"window{i}", nc.pour_tokens(nc.chunk(words, size, "timm", i), meta), glyphs
        else:
            saved = json.loads((nc.RESULTS / "favourites_maker_texts_B_explore.json").read_text(encoding="utf-8"))
            for name, text in saved.items():
                if name.startswith(s + "."):
                    yield name, text, glyphs
        return
    if k == 7:
        for i in range(N):
            yield f"seed{1000 + i}", nm.make(v, "plain", nc.shape_of(meta), seed=1000 + i), list
        return
    if k == 13:
        st = int(v.split()[2])
        for i in range(N):
            yield f"seed{i}", nc.pour_tokens(nc.syllable_chant_tokens(st, size, rng_of(i)), meta), list
        return
    if k == 12 and s == "gregobase":
        if "chants" not in cache:
            cache["chants"] = nc.chants()
        pool = [w for p, w in cache["chants"] if v.endswith("all") or p in REFRAIN_PARTS]
        cache.setdefault("pool_sizes", {})[v] = {"chants": len(pool), "words": sum(map(len, pool))}
        for i in range(N):
            yield f"seed{i}", nc.pour_tokens(nc.chant_tokens(pool, size, rng_of(i)), meta), list
        return
    if k == 10:
        key = (s, v)
        if key not in cache:
            for old in [x for x in cache if isinstance(x, tuple)]:
                del cache[old]                    # keep one letter chain in memory at a time
            cache[key] = nc.Chain(read(s + ".train")[:60000], int(v.split()[1]))
        for i in range(N):
            yield f"seed{i}", nc.pour_tokens(cache[key].words(size + 10, rng_of(i)), meta), list
        return
    if s == "recipes_1390":
        from recipes_make import entries
        words = [w for r in entries("recipes_1390") for l in r for w in l]
    else:
        words = read(s)
    for i in range(N):
        base = nc.chunk(words, size, s, i)
        rng = rng_of(i)
        if k in (1, 6) or (k == 12):
            tok = base
        elif k == 2:
            tok = nc.substitution_tokens(base, rng)
        elif k == 3:
            cut = "syl" if "syllables" in v else int(v.split()[2])
            tok = nc.verbose_tokens(base, cut, rng)
        elif k == 4:
            tok = nc.codebook_tokens(base, v, rng)
        elif k == 5:
            tok = [w[:2] for w in base] if v == "first 2 letters" else [w[:3] for w in base] if v == "first 3 letters" \
                else [nc.cut_ending(w) for w in base]
        elif k == 8:
            tok = nc.doubled_tokens(base, float(v.split()[1]), rng)
        elif k == 11:
            tok = base[:]
            rng.shuffle(tok)
        else:
            raise ValueError(cell)
        yield f"start{i}", nc.pour_tokens(tok, meta), list


def run_group(g, part=1, nparts=1):
    """Run the cells of group g; with nparts > 1, only every nparts-th cell from `part` (batching only)."""
    path = nc.RESULTS / (f"neighrep_{g}.json" if nparts == 1 else f"neighrep_{g}{part}.json")
    if path.exists():
        print("already run:", path)
        return
    meta = nc.book_meta()
    size = sum(map(sum, nc.shape_of(meta)))
    out = {"half": "explore (first) layout only, Currier B", "group": g, "cells": {}}
    cache = {}
    t0 = time.time()
    mine = [x for x in CELLS if x[0] in GROUPS[g]][part - 1::nparts]
    for cell in mine:
        rows = {}
        for j, (name, pages, signs) in enumerate(samples(cell, meta, size, cache)):
            t = nc.to_text(pages, meta, signs)
            rows[name] = nc.score(t, nc.SHUFFLES, zlib.crc32(f"{nc.SEED}|{cell_id(cell)}|{j}".encode()))
        k, kind, v, s, role = cell
        out["cells"][cell_id(cell)] = {"kind_number": k, "kind": kind, "variant": v, "source": s, "role": role,
                                       "samples": rows}
        print(f"{time.time() - t0:6.0f}s {cell_id(cell)}: {len(rows)} samples", flush=True)
    if "pool_sizes" in cache:
        out["chant_pools"] = cache["pool_sizes"]
    out["seconds"] = round(time.time() - t0)
    nc.save(path, out)


if __name__ == "__main__":
    if sys.argv[1] == "list":
        n_match = sum(1 for x in CELLS if x[4] == "match")
        for x in CELLS:
            print(x)
        print(len(CELLS), "cells;", n_match, "judged against the book;", len(CELLS) - n_match, "planted checks")
    else:
        run_group(sys.argv[1], *(int(x) for x in sys.argv[2:4]))
