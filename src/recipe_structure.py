"""Recipe-label test, step 0: STRUCTURE ONLY of the open recipe (pharmaceutical) pages.

Records, page by page, the order of the lines (locus number and line kind), how many words each line has, whether
a line starts or ends a paragraph, and the length in signs of every word. It never prints, saves or uses which signs
or words occur, and it computes none of the test's statistics (no word is compared with any other word).

It also records the SHAPE of the other text the test will use on fake pages only: the first paragraph line of each
open herbal page (claim D) and the size of the open Currier A paragraph text outside the recipe section (claim B).

Held-back leaves are never loaded: load() returns open pages only. The held-back recipe pages are named from
data/holdout.json alone.

    python -I src/recipe_structure.py
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, glyphs, held_back_leaves, load

HOLDOUT = json.loads((ROOT / "data/holdout.json").read_text(encoding="utf-8"))
SECTION = "pharmaceutical"


def main():
    pages = load()                                    # open pages only
    held = held_back_leaves()
    rec = [p for p in pages if p.section == SECTION]
    assert not any(p.leaf in held for p in rec)
    held_rec_leaves = [g for g in HOLDOUT["groups"] if g["section"] == SECTION]
    held_rec_pages = [n for n in HOLDOUT["pages"] if n.startswith(("f99", "f102"))]
    out = {"open recipe pages": [p.name for p in rec],
           "open recipe leaves": sorted({p.leaf for p in rec}, key=lambda s: int(s[1:])),
           "held-back recipe pages (names from data/holdout.json only, never loaded)": held_rec_pages,
           "holdout group for this section": held_rec_leaves,
           "pages": {}}
    for p in rec:
        seq = []
        for line in p.lines:
            seq.append({"n": line.number, "kind": line.kind, "words": len(line.words),
                        "starts_par": line.starts_paragraph, "ends_par": line.ends_paragraph,
                        "drawing_gaps": sum(1 for g in line.gaps if g == "-"),
                        "lengths": [len(glyphs(w)) for w in line.words]})
        kinds = Counter(l["kind"] for l in seq)
        out["pages"][p.name] = {"language": p.language, "hand": p.hand, "quire": p.quire,
                                "lines by kind": dict(kinds),
                                "words by kind": {k: sum(l["words"] for l in seq if l["kind"] == k) for k in kinds},
                                "line order": seq}
    # Shape of the herbal first lines (claim D) - lengths only.
    herb = [p for p in pages if p.section == "herbal"]
    first = {}
    for p in herb:
        pl = [l for l in p.lines if l.kind[:1] == "P" and l.words]
        if pl:
            first[p.name] = {"language": p.language, "lengths": [len(glyphs(w)) for w in pl[0].words]}
    out["herbal first lines (lengths only)"] = first
    # Size of the Currier A running text outside the recipe section (claim B) - counts only.
    runA = [len(glyphs(w)) for p in pages if p.language == "A" and p.section != SECTION
            for l in p.lines if l.kind[:1] == "P" for w in l.words]
    out["Currier A paragraph text outside the recipe section"] = {
        "pages": sum(1 for p in pages if p.language == "A" and p.section != SECTION),
        "words": len(runA), "length counts": dict(sorted(Counter(runA).items()))}
    path = ROOT / "results/recipe_structure.json"
    path.write_text(json.dumps(out, indent=1), encoding="utf-8")
    for name, d in out["pages"].items():
        print(name, d["language"], d["hand"], d["lines by kind"], d["words by kind"])
        print("   ", " ".join(f'{l["n"]}:{l["kind"]}:{l["words"]}{"<" if l["starts_par"] else ""}'
                              f'{">" if l["ends_par"] else ""}{"-" * l["drawing_gaps"]}' for l in d["line order"]))
    print("open", out["open recipe pages"], "held", held_rec_pages)
    print("herbal first lines:", len(first), "A run:", out["Currier A paragraph text outside the recipe section"]["words"])


if __name__ == "__main__":
    main()
