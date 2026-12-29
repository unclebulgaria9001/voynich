"""Round 62: is a word code really ruled out if the hidden text is Latin? Made-up books only; reads no page of the manuscript.

    python -X utf8 -I src/round62_latin.py make K OF      # share K of OF -> results/round62/work_K.jsonl
    python -X utf8 -I src/round62_latin.py table          # -> results/round62/table.json

Why: Round 55 left out books with fewer than 1,500 pairs of common words in a half, and most Latin books with four code words for each word fell out.
So "it would show" was thin for the likeliest language. The books are Round 55's, with its copying, gaps and typing, but the text is always Latin.

The kinds, each with 48 fresh books, 8 for each of the six Latin texts:
    one each, two each        as in Round 55
    four, one a favourite     four code words for each word, and the first is taken 7 times in 10
    fitted                    every word of the manuscript-like book is a code word and stays about as common as it was, so a common Latin word has several
    fitted, 1 in 10 spoilt    the same, and 1 word in 10 is changed by a sign or two
    no message                the check

The rule, fixed before the books were made. The manuscript's figures (Round 53): without joined pairs .029 and .034, all pairs .066 and .062; its smaller
half holds 3,488 and 3,235 pairs.
    A kind is "ruled out for Latin" if at least 40 of its 48 books are counted and every counted book is over the manuscript's higher figure on both
    scores (.034 and .066). It is "would show" if at least 9 in 10 are. Otherwise "cannot tell", also when more than 8 books drop out.
    The check stands if at most 2 of the 48 books with no message are over Round 55's line (.045 without joined pairs, or .11 with all).

The first trial (books 0 to 47): the check failed. 5 books with no message were over the line, all by the score with all pairs, which split words lift
without any message. So there is a second trial with fresh books (1000 to 1047), half of them from the Latin plant book, and a new rule, fixed before
those were made:
    A book LOOKS LIKE the manuscript if its score without joined pairs is under .045 and its smaller half holds at least 1,500 pairs of common words
    (the manuscript: .029 and .034, 3,488 and 3,235). A book with fewer pairs is unlike the manuscript for that reason, and is not dropped.
    A kind is "ruled out for Latin" if none of its 48 books looks like the manuscript, "would show" if at most 4 do, else "cannot tell".
    The check stands if at least 44 of the 48 books with no message look like it.
"""
import json
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import round36_books as r36  # noqa: E402
import round46_make3 as make  # noqa: E402
import round48_books as b  # noqa: E402
import round51_proof as r51  # noqa: E402
import round53_joined as joined  # noqa: E402
import round55_hide as r55  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "results/round62"
TEXTS = ["latin_0077_plants_pliny", "latin_0030_medicine_celsus", "latin_0400_confessions", "latin_1310_trial", "latin_1484_travel_vol2", "latin_1484_travel_vol3"]
SECOND = [TEXTS[0], TEXTS[1], TEXTS[0], TEXTS[2], TEXTS[0], TEXTS[1], TEXTS[0], TEXTS[4]]       # half plants, a quarter medicine
KINDS = {"no message": None, "one each": (1, 0), "two each": (2, 0), "four, one a favourite": ("favourite", 0), "fitted": ("all", 0), "fitted, 1 in 10 spoilt": ("all", .1)}
BOOKS, HIGHER = 48, (.034, .066)


def one(kind, seed):
    label = f"round 62 {kind} {seed}"
    rng = random.Random(label)
    rows = [(a, l, list(ws)) for a, l, ws in make.rows(make.write(620000 + seed, {**make.SETTINGS, "split": 0.0}))]
    name, gaps = None, round(rng.uniform(.10, .20), 2)
    if KINDS[kind]:
        names, slips = KINDS[kind]
        name = SECOND[seed % len(SECOND)] if seed >= 1000 else TEXTS[seed % len(TEXTS)]
        words = r36.book_words(name)
        need = sum(len(r[2]) for r in rows)
        at = rng.randrange(max(1, len(words) - need + 1))
        words = (words[at:] + words[:at])[:need]
        key = r55.code_words(words, Counter(w for r in rows for w in r[2]).most_common(), 4 if names == "favourite" else names, rng)
        if names == "favourite":
            key = {u: (f, [7, 1, 1, 1]) for u, (f, _) in key.items()}
        it = iter(words)
        for _, _, ws in rows:
            for j in range(len(ws)):
                w = rng.choices(*key[next(it)])[0]
                ws[j] = r55.altered(w, rng) if rng.random() < slips else w
    rows = r55.gapped(b.changed(rows, b.COPYING, 0, label), gaps, rng)
    n = Counter(w for r in rows for w in r[2])
    return {"kind": kind, "seed": seed, "text": name, "gaps": gaps, "different words": len(n), "commonest": round(n.most_common(1)[0][1] / n.total(), 3), **joined.score(r51.pages_of(b.typed(rows, label, "first")))}


def table():
    rows = [json.loads(x) for p in sorted(OUT.glob("work_*.jsonl")) for x in p.read_text(encoding="utf-8").splitlines()]
    out = {}
    for kind in KINDS:
        mine = [r for r in rows if r["kind"] == kind and r["seed"] < 1000]
        c = [r for r in mine if "all" in r]
        over = [r for r in c if r["without"] > HIGHER[0] and r["all"] > HIGHER[1]]
        spread = {k: [min(r[k] for r in c), sorted(r[k] for r in c)[len(c) // 2], max(r[k] for r in c)] for k in ("without", "all", "pairs", "different words")} if c else {}
        if kind == "no message":
            says = "the check stands" if sum(map(r55.shows, c)) <= 2 else "the check fails"
        else:
            says = "cannot tell" if len(c) < 40 else "ruled out for Latin" if len(over) == len(c) else "would show" if len(over) >= .9 * len(c) else "cannot tell"
        out[kind] = {"books": len(mine), "counted": len(c), "over both of the manuscript's figures": len(over), "over Round 55's line": sum(map(r55.shows, c)), "says": says, "lowest, middle, highest": spread,
                     "left out, their pairs": sorted(r["pairs"] for r in mine if "all" not in r)}
    second = {}
    for kind in KINDS:
        mine = [r for r in rows if r["kind"] == kind and r["seed"] >= 1000]
        like = [r for r in mine if r["pairs"] >= 1500 and r["without"] < .045]
        says = ("the check stands" if len(like) >= 44 else "the check fails") if kind == "no message" else "ruled out for Latin" if not like else "would show" if len(like) <= 4 else "cannot tell"
        c = sorted(r["without"] for r in mine if "all" in r)
        second[kind] = {"books": len(mine), "look like the manuscript": len(like), "too few pairs": sum(r["pairs"] < 1500 for r in mine), "from the plant book": sum(r["text"] == TEXTS[0] for r in mine), "without joined pairs, lowest, middle, highest": [c[0], c[len(c) // 2], c[-1]] if c else None,
                        "pairs, lowest, middle, highest": [f(r["pairs"] for r in mine) for f in (min, lambda v: sorted(v)[len(mine) // 2], max)] if mine else None, "says": says if len(mine) == BOOKS else "not finished"}
    (OUT / "table.json").write_text(json.dumps({"rule": __doc__.split("The rule, ")[1], "first trial": out, "second trial": second}, indent=1) + "\n", encoding="utf-8", newline="")
    (OUT / "books.json").write_text(json.dumps(sorted(rows, key=lambda r: (list(KINDS).index(r["kind"]), r["seed"])), indent=0) + "\n", encoding="utf-8", newline="")
    return {**{f"first: {k}": v for k, v in out.items()}, **{f"second: {k}": v for k, v in second.items()}}


if __name__ == "__main__":
    if sys.argv[1] == "table":
        for kind, g in table().items():
            print(kind, "|", g)
        raise SystemExit
    k, of = int(sys.argv[2]), int(sys.argv[3])
    path = OUT / f"work_{k}.jsonl"
    done = {(r["kind"], r["seed"]) for r in map(json.loads, path.read_text(encoding="utf-8").splitlines())} if path.exists() else set()
    with path.open("a", encoding="utf-8", newline="") as f:
        for i, (seed, kind) in enumerate((s, x) for s in (*range(BOOKS), *range(1000, 1000 + BOOKS)) for x in KINDS):
            if i % of == k and (kind, seed) not in done:
                f.write(json.dumps(one(kind, seed)) + "\n")
                f.flush()
