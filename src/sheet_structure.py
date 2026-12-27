"""Sheet test (SHEET-PLAN.md): STRUCTURE ONLY. Which open leaves are on which folded sheet, and the leaf facts the test
needs: gathering (quire), sheet (bifolio), the other leaf of the sheet, section, Currier style, scribe, and how many
paragraph words each leaf has. No word is counted by kind, no similarity is worked out, no statistic is computed.

Source of the sheet make-up: data/structure/bifolios.tsv (made by src/structure_build.py from the voynich.nu quire
pages; see data/structure/README.md). It is checked here against the quire letter and sheet number in the
transliteration header of every open page (loader Page.quire and Page.bifolio).

Held-back leaves are never loaded: load() returns open pages only. A held-back leaf appears below only as a row of the
structure table (its name and status), never with any count.

    python -I src/sheet_structure.py
"""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, load

TSV = ROOT / "data/structure/bifolios.tsv"
OUT = ROOT / "results/sheet_structure.json"
QUIRE_LETTER = "ABCDEFGHIJKLMNOPQRST"        # transliteration quire letters, quire 1 = A ... quire 20 = T


def read_table():
    with TSV.open(encoding="utf-8") as f:
        return {r["folio"]: r for r in csv.DictReader(f, delimiter="\t")}


def one(values):
    """The single value if all agree, else 'mixed'; '' stays '' (no tag)."""
    s = set(values)
    return s.pop() if len(s) == 1 else "mixed"


def leaf_facts(pages):
    """Open pages -> leaf name -> facts. Paragraph words only (line kind P). Fold-out pages are kept here, marked."""
    by_leaf = defaultdict(list)
    for p in pages:
        by_leaf[p.leaf].append(p)
    facts = {}
    for leaf, ps in by_leaf.items():
        words = [w for p in ps for l in p.lines if l.kind[:1] == "P" for w in l.words if w]
        line_hands = {h for p in ps for l in p.lines if l.kind[:1] == "P" for h in (l.hands or [l.hand])}
        facts[leaf] = {"pages": [p.name for p in ps],
                       "section": one(p.section for p in ps),
                       "language": one(p.language for p in ps),
                       "hand": one([p.hand for p in ps] + sorted(line_hands)),
                       "quire_tag": one(p.quire for p in ps),
                       "bifolio_tag": one(p.bifolio for p in ps),
                       "paragraph_words": len(words)}
    return facts


def build_leaves(pages):
    """Open pages -> (leaf records in table order, header mismatches). Used here and by src/sheet_real.py."""
    table = read_table()
    facts = leaf_facts(pages)
    mismatches = []
    for leaf, f in facts.items():
        if leaf not in table:
            continue
        row = table[leaf]
        q = int(row["quire"])
        if f["quire_tag"] != QUIRE_LETTER[q - 1]:
            mismatches.append((leaf, "quire", f["quire_tag"], row["quire"]))
        if f["bifolio_tag"] not in ("", str(row["sheet_in_quire"])):
            mismatches.append((leaf, "sheet", f["bifolio_tag"], row["sheet_in_quire"]))
    leaves = []
    for folio, row in table.items():
        f = facts.get(folio)
        entry = {"leaf": folio, "quire": int(row["quire"]), "sheet": row["bifolio"],
                 "position_in_quire": int(row["position_in_quire"]), "leaves_in_quire": int(row["leaves_in_quire"]),
                 "conjugate": row["conjugate"], "status": row["status"], "foldout": row["foldout"] == "yes",
                 "note": row["note"]}
        if f and row["status"] == "open":
            entry.update({k: f[k] for k in ("pages", "section", "language", "hand", "paragraph_words")})
        leaves.append(entry)
    return leaves, mismatches


def main():
    leaves, mismatches = build_leaves(load())       # open pages only
    print("open leaves in table:", sum(1 for e in leaves if "pages" in e),
          "header mismatches:", mismatches)
    OUT.write_text(json.dumps({"what": "sheet test, structure only (SHEET-PLAN.md). No statistic on any word.",
                               "source": "data/structure/bifolios.tsv (voynich.nu quire pages), checked against "
                                         "the transliteration headers of open pages",
                               "header mismatches": mismatches,
                               "leaves": leaves}, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
