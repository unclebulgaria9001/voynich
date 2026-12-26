"""FAVOURITES second look (added after the main run, NOT in the plan): is a page's lean on favourites hidden by the
text's most common words? Repeats C4 (same-word chance on a page) and C3 (top-5 share) after dropping each text's 50
most common words, against 1,000 section deals. FIRST HALF ONLY. Descriptive; not in the Holm family.

    python -I src/favourites_check.py          # common words dropped
    python -I src/favourites_check.py fold     # the book with its four two-way spelling choices folded
                                               # (wordcode_run.sw_all), all words kept
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import favourites_run as f
from loader import glyphs

DROP = 50
DEALS = 1000


def measure(pages_lines, meta, signs, seed):
    t = f.Text(f.inherit(pages_lines, meta), signs)
    keep_ids = set(range(DROP, t.V))                      # ids are in frequency order
    pages = [[[w for w in l if t.vocab[w] in keep_ids] for l in p] for p in pages_lines]
    t2 = f.Text(f.inherit(pages, meta), signs)
    rng = np.random.default_rng(seed)
    obs = f.page_stats(t2, t2.tok, need_k=False)[0]
    allp = np.arange(t2.P)
    o = f.pool(t2, obs, allp)
    null = np.array([f.pool(t2, f.page_stats(t2, f.deal(t2, rng), need_k=False)[0], allp) for _ in range(DEALS)])
    return {"words left": int(t2.N), "C3_top5": f.stat(o[2], null[:, 2]), "C4_simpson": f.stat(o[3], null[:, 3])}


def main():
    out = {"half": "explore (first) only", "dropped": f"the {DROP} most common words of each text", "texts": {}}
    meta = f.book_pages("B")
    book = [m["lines"] for m in meta]
    todo = [("BOOK Currier B", book, glyphs)]
    for group in ("herbal", "prose", "verse", "list", "recipes", "timm", "makers"):
        for name, kind, pages, signs in f.compare_texts(group, "B", meta):
            if name.endswith("stretch1") or name.endswith("seed0"):
                todo.append((name, pages, signs))
    for name, pages, signs in todo:
        r = measure(pages, meta, signs, 4242)
        out["texts"][name] = r
        print(f"{name:48} C3 ratio {r['C3_top5']['ratio']:.3f} z {r['C3_top5']['z']:.1f}   "
              f"C4 ratio {r['C4_simpson']['ratio']:.3f} z {r['C4_simpson']['z']:.1f}  obs C4 {r['C4_simpson']['observed']:.4f}",
              flush=True)
    (f.RESULTS / "favourites_check_explore.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8",
                                                             newline="\n")


def fold():
    import wordcode_run as wc
    out = {"half": "explore (first) only", "what": "C3 and C4 against 1,000 section deals, before and after folding the "
           "four two-way spelling choices (wordcode_run.sw_all)", "texts": {}}
    for lang in ("B", "A"):
        meta = f.book_pages(lang)
        for label, mapper in (("as written", lambda w: w), ("choices folded", lambda w: "".join(wc.sw_all(glyphs(w))))):
            pages = [[[mapper(w) for w in l] for l in m["lines"]] for m in meta]
            t = f.Text(f.inherit(pages, meta), glyphs)
            rng = np.random.default_rng(4343)
            allp = np.arange(t.P)
            o = f.pool(t, f.page_stats(t, t.tok, need_k=False)[0], allp)
            null = np.array([f.pool(t, f.page_stats(t, f.deal(t, rng), need_k=False)[0], allp) for _ in range(DEALS)])
            r = {"distinct": t.V, "C1_top1": f.stat(o[0], null[:, 0]), "C3_top5": f.stat(o[2], null[:, 2]),
                 "C4_simpson": f.stat(o[3], null[:, 3])}
            out["texts"][f"{lang} {label}"] = r
            print(lang, label, t.V, {k: (round(r[k]["observed"], 4), round(r[k]["ratio"], 3), round(r[k]["z"], 1))
                                     for k in ("C1_top1", "C3_top5", "C4_simpson")}, flush=True)
    (f.RESULTS / "favourites_fold_explore.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8",
                                                            newline="\n")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "fold":
        fold()
    else:
        main()
