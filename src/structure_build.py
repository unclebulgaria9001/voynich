"""Build the table of which leaves share a folded sheet (bifolio) and which gathering (quire) each is in.

Source: the quire pages of voynich.nu (https://www.voynich.nu/descr.html and the linked q01..q20 pages), where each
leaf's "opp" link names the other leaf of its sheet. The table below is typed from those pages. Quires are nested
sheets, outermost first. As a second check, the quire letter and sheet number that the transliteration file gives
for each OPEN page (read through load()) must agree with this table. Held-back leaves appear here as structure only;
their text is never loaded.

    python -I src/structure_build.py
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, load, held_back_leaves

# quire number -> sheets, outermost first, each (first leaf, second leaf)
QUIRES = {
    1: [(1, 8), (2, 7), (3, 6), (4, 5)],
    2: [(9, 16), (10, 15), (11, 14), (12, 13)],
    3: [(17, 24), (18, 23), (19, 22), (20, 21)],
    4: [(25, 32), (26, 31), (27, 30), (28, 29)],
    5: [(33, 40), (34, 39), (35, 38), (36, 37)],
    6: [(41, 48), (42, 47), (43, 46), (44, 45)],
    7: [(49, 56), (50, 55), (51, 54), (52, 53)],
    8: [(57, 66), (58, 65), (59, 64), (60, 63), (61, 62)],
    9: [(67, 68)],
    10: [(69, 70)],
    11: [(71, 72)],
    12: [(73, 74)],
    13: [(75, 84), (76, 83), (77, 82), (78, 81), (79, 80)],
    14: [(85, 86)],
    15: [(87, 90), (88, 89)],
    16: [(91, 92)],
    17: [(93, 96), (94, 95)],
    18: [(97, 98)],
    19: [(99, 102), (100, 101)],
    20: [(103, 116), (104, 115), (105, 114), (106, 113), (107, 112), (108, 111), (109, 110)],
}
MISSING = {12, 59, 60, 61, 62, 63, 64, 74, 91, 92, 97, 98, 109, 110}
# leaves wider than one page (folded-in panels), from voynich.nu and the panel numbers in the page names
FOLDOUT = {67, 68, 69, 70, 72, 85, 86, 89, 90, 95, 102}
NOTES = {12: "cut out, stub visible", 74: "cut out, stub visible", 59: "three central sheets of quire 8 lost",
         91: "quire 16 lost", 97: "quire 18 lost", 109: "central sheet of quire 20 lost",
         85: "one large multi-panel sheet (f85+f86), extra horizontal fold", 101: "voynich.nu: wide but not treated as a foldout"}
NOTES.update({k: NOTES[59] for k in (60, 61, 62, 63, 64)})
NOTES.update({92: NOTES[91], 98: NOTES[97], 110: NOTES[109], 86: NOTES[85]})
LETTER = {q: chr(ord("A") + q - 1) for q in QUIRES}   # the transliteration's quire letters: A = quire 1 ... T = 20


def table():
    held = held_back_leaves()
    rows = []
    for q, sheets in QUIRES.items():
        n = 2 * len(sheets)
        for s, (a, b) in enumerate(sheets, 1):
            for leaf, pos in ((a, s), (b, n + 1 - s)):
                status = "missing" if leaf in MISSING else ("held back" if f"f{leaf}" in held else "open")
                rows.append({"folio": f"f{leaf}", "quire": q, "bifolio": f"q{q:02d}s{s}", "sheet_in_quire": s,
                             "position_in_quire": pos, "leaves_in_quire": n,
                             "conjugate": f"f{b if leaf == a else a}", "status": status,
                             "foldout": "yes" if leaf in FOLDOUT else "no", "note": NOTES.get(leaf, "")})
    rows.sort(key=lambda r: int(r["folio"][1:]))
    return rows


def main():
    rows = table()
    assert sorted(int(r["folio"][1:]) for r in rows) == list(range(1, 117))
    by = {r["folio"]: r for r in rows}
    bad = []
    for p in load():                                   # open pages only
        m = re.match(r"f(\d+)", p.name)
        if not m:
            continue
        r = by[f"f{m.group(1)}"]
        if p.quire != LETTER[r["quire"]] or p.bifolio != str(r["sheet_in_quire"]):
            bad.append((p.name, p.quire, p.bifolio, r["quire"], r["sheet_in_quire"]))
    print("open pages disagreeing with the transliteration's quire/sheet tags:", bad or "none")
    cols = list(rows[0])
    out = ROOT / "data" / "structure" / "bifolios.tsv"
    out.parent.mkdir(exist_ok=True)
    out.write_text("\t".join(cols) + "\n" + "".join("\t".join(str(r[c]) for c in cols) + "\n" for r in rows),
                   encoding="utf-8", newline="\n")
    print("wrote", out, len(rows), "leaves")


if __name__ == "__main__":
    main()
