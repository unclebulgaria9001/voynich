"""Descriptive counts of jar labels on the ten open recipe pages. No chance test, no verdict.

Answers three plain questions with counts only: are the jar words all different; does a jar word also
occur as a plant-part label; does a jar word occur in running text. Open pages only, through the loader.
Prints counts, never the words themselves.

    python -I src/recipe_jar_describe.py
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from loader import glyphs, held_back_leaves, load

pages = load()
held = held_back_leaves()
rec = [p for p in pages if p.section == "pharmaceutical"]
assert rec and not any(p.leaf in held for p in rec)
jar, plant, para = [], [], []
for p in rec:
    for l in p.lines:
        ws = [tuple(glyphs(w)) for w in l.words if w]
        if l.kind == "Lc":
            jar += [(p.name, w) for w in ws]
        elif l.kind[:1] == "L":
            plant += [(p.name, w) for w in ws]
        elif l.kind[:1] == "P":
            para += [(p.name, w) for w in ws]
running_A = Counter(tuple(glyphs(w)) for p in pages if p.language == "A" and p.section != "pharmaceutical"
                    for l in p.lines if l.kind[:1] == "P" for w in l.words if w)
running_all = Counter(tuple(glyphs(w)) for p in pages if p.section != "pharmaceutical"
                      for l in p.lines if l.kind[:1] == "P" for w in l.words if w)
jw = [w for _p, w in jar]
plant_set = {w for _p, w in plant}
para_set = {w for _p, w in para}
same_page_plant = sum(any(w == w2 and pg == pg2 for pg2, w2 in plant) for pg, w in jar)
same_page_para = sum(any(w == w2 and pg == pg2 for pg2, w2 in para) for pg, w in jar)
c = Counter(jw)
out = {
    "open recipe pages": [p.name for p in rec],
    "jar label words": len(jw),
    "pages with a jar label": len({pg for pg, _w in jar}),
    "distinct jar label words": len(c),
    "jar words used on more than one jar": sum(v > 1 for v in c.values()),
    "jar word lengths in signs (min, middle, max)": [min(map(len, jw)), sorted(map(len, jw))[len(jw) // 2], max(map(len, jw))],
    "plant-part label words": len(plant),
    "distinct plant-part label words": len(plant_set),
    "plant-part words used more than once": sum(v > 1 for v in Counter(w for _p, w in plant).values()),
    "jar words that are also a plant-part label (any open recipe page)": sum(w in plant_set for w in jw),
    "jar words that are also a plant-part label on the same page": same_page_plant,
    "jar words found in a recipe-page paragraph (any open recipe page)": sum(w in para_set for w in jw),
    "jar words found in a paragraph on the same page": same_page_para,
    "jar words found in other Currier A running text": sum(running_A.get(w, 0) > 0 for w in jw),
    "jar words found in any other open running text": sum(running_all.get(w, 0) > 0 for w in jw),
    "jar words found nowhere else in the open pages": sum(
        w not in plant_set and w not in para_set and running_all.get(w, 0) == 0 and c[w] == 1 for w in jw),
    "note": "Counts only. Exact-match of whole words; a word with a changed ending is not counted as a match.",
}
(ROOT / "results" / "recipe_jar_describe.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
for k, v in out.items():
    print(f"{k}: {v}")
