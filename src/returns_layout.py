"""RETURNS test: the empty layout of the manuscript, and a word-count list for made-up texts. No test statistic here.

What this reads from the manuscript, through loader.load() only (open pages, nothing held back):
  * for every open page, in book order: its name, leaf, section, Currier language, and the number of words on each
    paragraph line (line kind starting "P"); labels, rings and radii are left out;
  * the folded sheet (bifolio) of each leaf, from data/structure/bifolios.tsv;
  * a plain count of how often each paragraph word is used in the whole open text, A and B apart. Counts only:
    where a word stands is not kept, so nothing about a word's spread over the book is saved or looked at.

It writes results/returns/layout.json and results/returns/wordcounts.json. The returns statistic is NOT computed
on the manuscript text in this file or anywhere in the proof (see RETURNS-PLAN.draft.md).
"""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from loader import ROOT, load  # noqa: E402

OUT = ROOT / "results" / "returns"


def sheet_table():
    rows = list(csv.DictReader((ROOT / "data/structure/bifolios.tsv").open(encoding="utf-8"), delimiter="\t"))
    return {r["folio"]: r for r in rows}


def build():
    table = sheet_table()
    pages = load()                      # open pages only
    out, counts = [], {"A": Counter(), "B": Counter(), "all": Counter()}
    for p in pages:
        lines = [l for l in p.lines if l.kind[:1] == "P" and l.words]
        if not lines:
            continue
        leaf = "f85" if p.leaf == "f85-86" else p.leaf
        row = table[leaf]
        out.append({"page": p.name, "leaf": p.leaf, "quire": int(row["quire"]), "bifolio": row["bifolio"],
                    "sheet_in_quire": int(row["sheet_in_quire"]), "section": p.section,
                    "language": p.language, "line_lengths": [len(l.words) for l in lines]})
        for l in lines:
            for w in l.words:
                counts["all"][w] += 1
                if p.language in ("A", "B"):
                    counts[p.language][w] += 1
    # sheet order: by quire, then sheet number inside the quire (outermost first)
    sheets = sorted({(r["quire"], r["sheet_in_quire"], r["bifolio"]) for r in out})
    order = {b: i for i, (_, _, b) in enumerate(sheets)}
    for r in out:
        r["sheet_index"] = order[r["bifolio"]]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "layout.json").write_text(json.dumps({"pages": out, "sheets": [b for _, _, b in sheets]}, indent=0),
                                     encoding="utf-8")
    (OUT / "wordcounts.json").write_text(json.dumps({k: dict(v.most_common()) for k, v in counts.items()}),
                                         encoding="utf-8")
    return out, sheets


if __name__ == "__main__":
    out, sheets = build()
    words = sum(sum(r["line_lengths"]) for r in out)
    print("pages", len(out), "sheets", len(sheets), "paragraph words", words)
    for key in ("language", "section"):
        c = Counter()
        s = {}
        for r in out:
            c[r[key]] += sum(r["line_lengths"])
            s.setdefault(r[key], set()).add(r["bifolio"])
        print(key, {k: (v, len(s[k])) for k, v in c.items()})
