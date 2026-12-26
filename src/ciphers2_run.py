"""Ciphers 2: build the stateful and pair-mixing ciphers, pour them into the book's lines, score them.

    python -I src/ciphers2_run.py measures A     # the ten frozen measures, Currier A layout (first half only)
    python -I src/ciphers2_run.py measures B
    python -I src/ciphers2_run.py closest        # distance and hits, against the same pool as numbers_run.py
    python -I src/ciphers2_run.py direct slots B 0 8   # sign order inside words (slot order); part 0 of 8
    python -I src/ciphers2_run.py direct local B 0 2   # near copies from the lines above, words repeated in a row
    python -I src/ciphers2_run.py direct break B 0 1   # does the word-level link cross the line break?
The direct tests use one key (seed 1) per cipher, variant and plain text.

FIRST ("explore") HALF ONLY. This script has no way to load the second half: it calls numbers_run.load_half
with "explore" only, and never writes a check log. The held-back leaves are never loaded (loader.load()).

The comparison pool (language texts, their ciphers, nonsense) and the book's own ten numbers are read from
results/numbers_measures_explore.csv, which numbers_run.py made with the same frozen measures, so the spreads and
the "best earlier text" are exactly those of NUMBERS.md and RECIPES.md.
"""
import csv
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import controls as c
import ciphers2_make as cm
import measures as m
import numbers_run as nr
import numbers_tests as nt
from loader import ROOT, glyphs
from make_compare_texts import read

RESULTS = ROOT / "results"
SEEDS = (1, 2, 3)
PENALTY, NEAR = nr.PENALTY, nr.NEAR


def half():
    return nr.load_half("explore")


def book_lengths(pages, language):
    return [len(glyphs(w)) for page in nr.paragraph_lines(pages, language) for line in page for w in line]


def cipher_texts(shape, lengths, seeds=SEEDS, books=cm.BOOKS):
    """Yield (name, cipher, variant, book, seed, pages)."""
    for cipher in cm.CIPHERS + cm.LINE_CIPHERS:
        for variant in (["keep"] if cipher in cm.LINE_CIPHERS else cm.VARIANTS):
            for book in books:
                for s in seeds:
                    yield (f"{cipher}.{variant}.{book}.{s}", cipher, variant, book, s,
                           cm.make(cipher, variant, book, shape, s, lengths))


# ---------- the ten measures ----------

def run_measures(language):
    pages = half()
    book = nr.paragraph_lines(pages, language)
    shape, lengths = c.shape_of(book), book_lengths(pages, language)
    path = RESULTS / f"ciphers2_measures_explore_{language}.csv"
    rows = []
    for n, (name, cipher, variant, bk, s, text) in enumerate(cipher_texts(shape, lengths)):
        t = m.from_words(text)
        row = {"pages": language, "name": name, "group": "cipher2", "kind": cipher, "variant": variant,
               "book": bk, "seed": s, "words": t.n, "signs": len(set("".join(c.flat(text))))}
        row.update(m.measure_all(t, seed=1000 + n))
        rows.append(row)
        print(language, name, {k: round(row[k], 3) for k in m.NAMES}, flush=True)
        nr.save_rows(path, rows)


# ---------- distance to the book ----------

def run_closest():
    old = nr.load_rows(RESULTS / "numbers_measures_explore.csv")
    new = []
    for language in ("A", "B"):
        new += nr.load_rows(RESULTS / f"ciphers2_measures_explore_{language}.csv")
    out = []
    for language in ("A", "B"):
        here = [r for r in old if r["pages"] == language]
        book = np.array([next(r for r in here if r["group"] == "book")[k] for k in m.NAMES])
        pool = np.array([[r[k] for k in m.NAMES] for r in here if r["group"] in ("language", "cipher", "nonsense")])
        spread = np.nanstd(pool, axis=0)
        for r in here + [r for r in new if r["pages"] == language]:
            if r["group"] in ("book", "numbers"):
                continue
            gap = (np.array([r[k] for k in m.NAMES]) - book) / spread
            gap = np.where(np.isnan(gap), PENALTY, gap)
            out.append({"pages": language, "name": r["name"], "group": r["group"],
                        "kind": r.get("kind") or r["name"].rsplit(".", 1)[0], "variant": r.get("variant", ""),
                        "book": r.get("book", ""), "distance": float(np.sqrt((gap ** 2).mean())),
                        "hits": int((np.abs(gap) <= NEAR).sum()),
                        "missed": " ".join(k for k, g in zip(m.NAMES, gap) if abs(g) > NEAR),
                        **{k: r[k] for k in m.NAMES}})
    nr.save_rows(RESULTS / "ciphers2_closest_explore.csv", out)

    def summarise(keyf):
        table = {}
        for r in out:
            key = keyf(r)
            table.setdefault(key, {"A": [], "B": [], "hits": []})
            table[key][r["pages"]].append(r["distance"])
            table[key]["hits"].append(r["hits"])
        rows = []
        for key, v in table.items():
            a, b = float(np.median(v["A"])), float(np.median(v["B"]))
            rows.append({"group": key[0], "kind": key[1], "variant": key[2], "book": key[3],
                         "distance A": a, "distance B": b, "distance": (a + b) / 2,
                         "lowest": float(min(v["A"] + v["B"])), "highest": float(max(v["A"] + v["B"])),
                         "hits (mean of 10)": float(np.mean(v["hits"])), "hits (most)": int(max(v["hits"])),
                         "texts": len(v["A"]) + len(v["B"])})
        rows.sort(key=lambda r: r["distance"])
        return rows

    by_cipher = summarise(lambda r: (r["group"], r["kind"] if r["group"] == "cipher2" else r["name"].rsplit(".", 1)[0]
                                     if r["name"][-1].isdigit() else r["name"], r["variant"], ""))
    by_book = summarise(lambda r: (r["group"], r["kind"] if r["group"] == "cipher2" else r["name"], r["variant"],
                                   r["book"]))
    nr.save_rows(RESULTS / "ciphers2_closest_summary_explore.csv", by_cipher)
    nr.save_rows(RESULTS / "ciphers2_closest_by_book_explore.csv", [r for r in by_book if r["group"] == "cipher2"])
    for r in by_cipher:
        print(f"{r['group']:9} {r['kind']:36} {r['variant']:6} {r['distance']:.2f}  A {r['distance A']:.2f}  "
              f"B {r['distance B']:.2f}  hits {r['hits (mean of 10)']:.1f} (most {r['hits (most)']})")


# ---------- direct tests ----------

def other_texts(shape, language, pages):
    """The book, the three plain texts, and the best earlier text (published copy-and-change sample)."""
    size = sum(map(sum, shape))
    yield "the book", "book", nr.paragraph_lines(pages, language), glyphs
    for book in cm.BOOKS:
        yield book + ".plain", "language", c.pour(read(book)[:size], shape), list
    yield "published_copy_sample", "nonsense", c.pour(nr.sample_words()[:size], shape), glyphs
    yield "self_copy.1", "nonsense", c.self_copy(shape, 1), glyphs


def all_direct_texts(language, seeds=(1,)):
    pages = half()
    book = nr.paragraph_lines(pages, language)
    shape, lengths = c.shape_of(book), book_lengths(pages, language)
    for name, group, text, signs in other_texts(shape, language, pages):
        yield name, group, "", "", text, signs
    for name, cipher, variant, bk, s, text in cipher_texts(shape, lengths, seeds=seeds):
        yield name, "cipher2", cipher, variant, text, list


def near_and_repeats(text, signs, rng, shuffles=20, back=3):
    """Near copies: share of words (2+ signs) with a word exactly one sign away in the `back` lines above (same
    page), against the page's own words shuffled into the same slots. Repeats: share of next-door word pairs in a
    line that are the same word, against the same shuffle."""
    import nearcopy_run as nc
    nc.LINES_BACK = back
    pages = [[[tuple(signs(w)) for w in line if w] for line in page] for page in text]
    pages = [[l for l in p if l] for p in pages]
    pages = [p for p in pages if len(p) >= 2]

    def count(pgs):
        den = hits = pairs = same = 0
        for p in pgs:
            d, h, _, _ = nc.scan(p)
            den, hits = den + d, hits + h
            for line in p:
                pairs += max(len(line) - 1, 0)
                same += sum(1 for a, b in zip(line, line[1:]) if a == b)
        return den, hits, pairs, same

    def shuffled(pgs):
        out = []
        for p in pgs:
            flat = [w for l in p for w in l]
            rng.shuffle(flat)
            new, i = [], 0
            for l in p:
                new.append(flat[i:i + len(l)])
                i += len(l)
            out.append(new)
        return out

    den, hits, pairs, same = count(pages)
    nh, ns = [], []
    for _ in range(shuffles):
        _, h, _, s = count(shuffled(pages))
        nh.append(h)
        ns.append(s)
    return {"near copy rate": hits / den, "near copy rate, shuffled": float(np.mean(nh)) / den,
            "near copy ratio": hits / float(np.mean(nh)) if np.mean(nh) else None,
            "near copy excess": (hits - float(np.mean(nh))) / den,
            "repeat rate": same / pairs, "repeat rate, shuffled": float(np.mean(ns)) / pairs,
            "repeat ratio": same / float(np.mean(ns)) if np.mean(ns) else None}


def chunk(language, part, parts, latin_only=False):
    """Every parts-th text of all_direct_texts, so a long test can run as several short processes.
    latin_only: cipher texts of the Latin plain text only (the slot test is slow: about a minute a cipher text)."""
    items = (x for x in all_direct_texts(language) if not latin_only or x[1] != "cipher2" or "latin" in x[0])
    for i, item in enumerate(items):
        if i % parts == part:
            yield item


def run_direct(which, language, part=0, parts=1):
    path = RESULTS / f"ciphers2_direct_{which}_{language}_{part}of{parts}_explore.json"
    done = []
    rng = random.Random(20261226 + part)
    if which in ("slots", "slotsL"):
        for language in (language,):
            for name, group, cipher, variant, text, signs in chunk(language, part, parts, which == "slotsL"):
                t = nt.Arrays(text, signs)
                sl = nt.slot_test(t.spell, t.freq, splits=1)
                done.append({"pages": language, "name": name, "group": group, "kind": cipher, "variant": variant,
                             "signs": len(sl["_fit"]["ids"]), "different words": len(t.vocab),
                             "gain": sl["plain"]["gain, same lengths"],
                             "gain, lowest fold": sl["plain"].get("gain, lowest fold"),
                             "gain, highest fold": sl["plain"].get("gain, highest fold")})
                print(language, name, round(done[-1]["gain"], 3), flush=True)
                path.write_text(json.dumps(done, indent=1) + "\n", encoding="utf-8", newline="\n")
    elif which == "local":
        for language in (language,):
            for name, group, cipher, variant, text, signs in chunk(language, part, parts):
                got = near_and_repeats(text, signs, rng, shuffles=10)
                done.append({"pages": language, "name": name, "group": group, "kind": cipher, "variant": variant,
                             **got})
                print(language, name, {k: round(v, 4) for k, v in got.items() if v is not None}, flush=True)
                path.write_text(json.dumps(done, indent=1) + "\n", encoding="utf-8", newline="\n")
    elif which == "break":
        import linebreak_matched as lm
        import linebreak_run as lb
        lm.S_CROSS, lm.SUBS, lm.S_SUB = 400, 100, 30         # lighter than LINEBREAK.md (1000, 200, 100)
        lm.KINDS = {"word": ("w", "l1")}
        for name, group, cipher, variant, text, signs in chunk(language, part, parts):
            within, cross = [], []
            for pi, page in enumerate(text):
                lines = [[tuple(signs(w)) for w in line if w] for line in page]
                lines = [l for l in lines if l]
                within += lb.within_rows(lines, pi)
                cross += lb.cross_rows(lines, pi)
            got = lm.compare(name, within, cross, rng)["word"]
            done.append({"pages": language, "name": name, "group": group, "kind": cipher, "variant": variant,
                         "within pairs": len(within), "cross pairs": len(cross), **got})
            print(language, name, got, flush=True)
            path.write_text(json.dumps(done, indent=1) + "\n", encoding="utf-8", newline="\n")


def run_summary():
    """Gather every first-half result into one JSON file."""
    import glob
    out = {"half": "explore (first) only", "closest": [], "direct": {}}
    with open(RESULTS / "ciphers2_closest_summary_explore.csv", encoding="utf-8") as f:
        out["closest"] = list(csv.DictReader(f))
    for which in ("slots", "local", "break"):
        rows, seen = [], set()
        for path in sorted(glob.glob(str(RESULTS / f"ciphers2_direct_{which}*_explore.json"))):
            for r in json.loads(Path(path).read_text(encoding="utf-8")):
                key = (r["pages"], r["name"])
                if key not in seen:
                    seen.add(key)
                    rows.append(r)
        out["direct"][which] = rows
    text = json.dumps(out, indent=1) + "\n"
    (RESULTS / "ciphers2_summary_explore.json").write_text(text, encoding="utf-8", newline="\n")
    print({k: len(v) for k, v in out["direct"].items()}, len(out["closest"]))


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "measures":
        run_measures(sys.argv[2])
    elif what == "closest":
        run_closest()
    elif what == "summary":
        run_summary()
    elif what == "direct":
        run_direct(sys.argv[2], sys.argv[3], *(int(x) for x in sys.argv[4:6]))
