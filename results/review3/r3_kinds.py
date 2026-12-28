"""REVIEW3 exploratory: kinds of unit in the loader, the key-like places, paragraph-end units.
Unplanned, exploratory, not a finding. Prints counts and unit kinds only, never Voynich words
(single-sign column entries are shown only as lengths)."""
import sys, collections
sys.path.insert(0, "C:/projects/voynich/src")
from loader import load, glyphs
pages = load(which="all", reason="REVIEW3: kinds of unit, key-like places, paragraph-end units (counts only)", extras=True)
kinds = collections.Counter(l.kind for p in pages for l in p.lines)
print("kinds:", sorted(kinds.items()))
print("pages:", len(pages))
for name in ("f116v","f1r","f49v","f66r","f76r","f57v"):
    for p in pages:
        if p.name == name:
            print("==", name, "section", p.section, "lang", p.language, "hand", p.hand, "lines", len(p.lines))
            byk = collections.defaultdict(list)
            for l in p.lines:
                byk[l.kind].append(l)
            for k, ls in sorted(byk.items()):
                nw = [len(l.words) for l in ls]
                ng = [sum(len(glyphs(w)) for w in l.words) for l in ls]
                one_sign = sum(1 for l in ls for w in l.words if len(glyphs(w)) == 1)
                print("  kind", k, "units", len(ls), "words", sum(nw), "signs", sum(ng), "one-sign words", one_sign,
                      "words/unit", nw if len(nw) <= 40 else (nw[:40], "..."))
# Lx everywhere
lx = collections.Counter(p.name for p in pages for l in p.lines if l.kind == "Lx")
print("Lx units by page:", dict(lx))
# zodiac pages
for p in pages:
    if p.section == "zodiac":
        c = collections.Counter(l.kind for l in p.lines)
        print("zodiac", p.name, dict(c), "label words", sum(len(l.words) for l in p.lines if l.kind[0]=="L"))
