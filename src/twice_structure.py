"""Plants-come-twice test: STRUCTURE ONLY. Which open pages fall in each group, their sheet, leaf, Currier language,
hand and running-word counts. No statistic, and no word is saved.

Uses the same page-reading code as the real run (twice_real.build_book). load() returns open pages only.

    python -I src/twice_structure.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import twice_core as tc
import twice_real
from loader import ROOT, glyphs, held_back_leaves, load


def main():
    pages = load()
    held = held_back_leaves()
    assert not any(p.leaf in held for p in pages)
    book = twice_real.build_book(pages, glyphs, tc)
    shape = book.shape()
    meta = {}
    left_out = {}
    for p in pages:
        leafno = tc.leaf_number(p.leaf)
        role = tc.role_of(p.section, p.language, p.hand, leafno)
        n = len(tc.running_words(p, glyphs))
        row = {"leaf": p.leaf, "quire": p.quire, "bifolio": p.bifolio, "section": p.section,
               "language": p.language, "hand": p.hand, "running words": n}
        if role:
            meta[p.name] = dict(row, group=role)
        elif p.section in ("herbal", "pharmaceutical"):
            left_out[p.name] = row
    # held-back leaves in the plant and recipe stretches, by leaf name only (never loaded)
    held_list = sorted(held, key=lambda s: int(s[1:]) if s[1:].isdigit() else 999)
    out = {"what": "plants-come-twice test: structure only (TWICE-PLAN.md). No statistic on any real page.",
           "shape": shape, "pages in groups": meta, "plant and recipe pages left out": left_out,
           "held-back leaves (names from data/holdout.json only, never loaded)": held_list}
    (ROOT / "results" / "twice_structure.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for g in ("early", "late", "recipe"):
        names = shape[f"{g} pages"]
        print(g, len(names), "pages,", sum(shape["running words by page"][n] for n in names), "words")
    print("early sheets", len(shape["early sheets"]), "late sheets", shape["late sheets"])
    print("reference size", shape["reference size (words per draw)"])
    print("late pages' recipe references", shape["recipe pages each late page may be compared with"])
    print("left out", {k: (v["language"], v["hand"]) for k, v in left_out.items()})


if __name__ == "__main__":
    main()
