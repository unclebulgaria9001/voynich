"""Zodiac crib test, step 0: STRUCTURE ONLY of the open zodiac pages.

Counts labels and ring words per page and their lengths in signs. It never prints, saves or uses which signs or
words occur. No crib search is run here. Held-back leaves are never loaded (load() returns open pages only).

    python -I src/zodiac_structure.py
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, glyphs, held_back_leaves, load

HOLDOUT = json.loads((ROOT / "data/holdout.json").read_text(encoding="utf-8"))


def main():
    pages = [p for p in load() if p.section == "zodiac"]
    held_pages = [n for n in HOLDOUT["pages"] if n.startswith("f72")]
    out = {"open zodiac pages": [p.name for p in pages],
           "held-back zodiac pages (names from data/holdout.json only, never loaded)": held_pages,
           "held-back leaves": sorted(held_back_leaves()), "pages": {}}
    for p in pages:
        kinds = Counter()
        lab_len, ring_len = Counter(), Counter()
        for line in p.lines:
            k = line.kind
            kinds[k] += len(line.words)
            for w in line.words:
                n = len(glyphs(w))
                if k[:1] == "L":
                    lab_len[n] += 1
                else:
                    ring_len[n] += 1
        out["pages"][p.name] = {
            "language": p.language, "hand": p.hand,
            "words by line kind": dict(kinds),
            "label lines": sum(1 for l in p.lines if l.kind[:1] == "L"),
            "label words": sum(lab_len.values()),
            "ring words (all non-label words)": sum(ring_len.values()),
            "label word lengths in signs": dict(sorted(lab_len.items())),
            "ring word lengths in signs": dict(sorted(ring_len.items())),
        }
    path = ROOT / "results/zodiac_structure.json"
    path.write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
