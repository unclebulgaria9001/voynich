"""Follow-up: could the text be a list? Part 2, list texts on the ten frozen measures. FIRST half only.

    python -I src/lists_run.py A main     # Currier A layout: every list text but the herbal index
    python -I src/lists_run.py B main
    python -I src/lists_run.py A small    # the herbal index (about 2,800 words): the book is cut to its size
    python -I src/lists_run.py B small
    python -I src/lists_run.py all summary

Only the first ("explore") half of the open leaves is loaded. There is no "check" stage in this file and no log
is written. measures.py is used as it is, through ideas_common.Yardstick and recipes_run, as in follow-ups 5
and 8: each list text is poured into the book's own line lengths ("the book's lines"), and also set one entry a
line on pages about as full as the book's ("its own lines"). Each layout is measured plain and in the
many-signs cipher with one and with two code groups a letter (seeds 1, 2, 3). The distance and hits are the
Yardstick's, worked out against the same pool of language texts, ciphers and nonsense as before.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import controls as c
import ideas_common as ic
import measures as m
from lists_make import list_entries
from loader import ROOT, glyphs
from recipes_make import entries as old_entries
from recipes_run import cut_pages, measure_rows, own_rows, poured_rows, refill, with_range

RESULTS = ROOT / "results"
SEEDS = (1, 2, 3)
MAIN = ["glossary_oe", "headword_list", "inventory_synthetic", "latin_1753_catalogue"]
SMALL = ["names_index"]
KIND = {"glossary_oe": "glossary (real)", "headword_list": "bare word list (real)",
        "inventory_synthetic": "inventory (made up)", "latin_1753_catalogue": "plant catalogue (real)",
        "names_index": "herbal index (real)"}


def text_entries(name):
    if name == "latin_1753_catalogue":
        return [[w for line in e for w in line] for e in old_entries(name)]
    return list_entries(name)


def treatments(words):
    for s in SEEDS:
        yield "cipher, 1 group a letter", s, c.verbose(words, s)[0]
        yield "cipher, 2 groups a letter", s, c.verbose(words, s, variants=2)[0]


def run(language, part):
    pages = ic.load_half("explore")
    names = MAIN if part == "main" else SMALL
    limit = None
    if part == "small":
        limit = min(sum(map(len, text_entries(n))) for n in names)
    book_pages = cut_pages(pages, language, limit)
    yard = ic.Yardstick(book_pages, language, "explore", 0)
    size, shape = yard.size, yard.shape
    page_sizes = [sum(p) for p in shape]
    out = {"pages": language, "part": part, "book words": size,
           "book": {k: yard.book[k] for k in m.NAMES},
           "pool": [{k: r[k] for k in ["name", "group", "distance", "hits", "missed"] + m.NAMES} for r in yard.pool],
           "list texts": []}
    best = yard.best_before()
    print(language, part, "book", size, "words; to beat:", best["name"], round(best["distance"], 2), best["hits"],
          flush=True)
    path = RESULTS / f"lists_measures_explore_{language}_{part}.json"
    n = 100
    for name in names:
        e = text_entries(name)
        words = [w for x in e for w in x]
        layouts = {"the book's lines": poured_rows(words[:size], shape),
                   "its own lines": own_rows([[x] for x in e], page_sizes, size, paragraphs=False)}
        for layout, rows in layouts.items():
            flat = [w for r in rows for w in r[1]]
            n += 1
            value, se = with_range(rows, list, n)
            row = {"text": name, "kind": KIND[name], "layout": layout, "treatment": "plain", "seed": "",
                   "words": len(flat)}
            row.update({k: value[k] for k in m.NAMES})
            row.update({f"se {k}": se[k] for k in m.NAMES})
            row.update(yard.distance(value))
            out["list texts"].append(row)
            print(f"  {name:22} {layout:17} plain {row['distance']:.2f} hits {row['hits']}", flush=True)
            for treatment, s, coded in treatments(flat):
                n += 1
                value = measure_rows(refill(rows, coded), list, n)
                row = {"text": name, "kind": KIND[name], "layout": layout, "treatment": treatment, "seed": s,
                       "words": len(flat)}
                row.update({k: value[k] for k in m.NAMES})
                row.update(yard.distance(value))
                out["list texts"].append(row)
            ic.save_json(path, out)
    ic.save_json(path, out)


def summary():
    lines = []
    for path in sorted(RESULTS.glob("lists_measures_explore_*_*.json")):
        d = json.loads(path.read_text(encoding="utf-8"))
        best = min(d["pool"], key=lambda r: r["distance"])
        lines.append(f"--- Currier {d['pages']} ({d['part']}, {d['book words']} words). Bar: {best['name']} "
                     f"{best['distance']:.2f}, {best['hits']} hits")
        for r in sorted(d["pool"], key=lambda r: r["distance"])[:3]:
            lines.append(f"    old: {r['name']:34} {r['distance']:.2f} hits {r['hits']}")
        cells = {}
        for r in d["list texts"]:
            cells.setdefault((r["text"], r["layout"], r["treatment"]), []).append(r)
        for (t, layout, tr), group in cells.items():
            ds = sorted(r["distance"] for r in group)
            mid = sorted(group, key=lambda r: r["distance"])[len(group) // 2]
            lines.append(f"    {t:20} {layout:17} {tr:26} {ds[len(ds) // 2]:.2f} ({ds[0]:.2f}-{ds[-1]:.2f}) "
                         f"hits {mid['hits']} missed {mid['missed']}")
    text = "\n".join(lines)
    print(text)
    (RESULTS / "lists_measures_explore_summary.txt").write_text(text + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    if sys.argv[2] == "summary":
        summary()
    else:
        run(sys.argv[1], sys.argv[2])
