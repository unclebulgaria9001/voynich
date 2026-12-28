"""PARAEND follow-up, unplanned: what kind of line is each paragraph's last line?

    python -I src/paraend_kinds.py

An outside review (REVIEW3-2026-12-28.md) pointed out that the paragraph-ends run counted title, centred,
right-hand and free-floating lines as ordinary last lines. This script re-counts by the typed copy's own line
kind. It is a check of a reviewer's point, made after the result was known: unplanned, exploratory, not a
finding, and not added to the count of tests. Counts only; no manuscript text is written.
Reads the book only through loader.load (whole book, logged). Writes results/paraend/kinds.json.
"""
import collections
import json
import statistics as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, ZL, glyphs, load  # noqa: E402

REASON = "PARAEND follow-up (unplanned): kind of each paragraph's last line, counts only"
NAMES = {"P0": "ordinary", "P1": "other paragraph text", "Pt": "title", "Pc": "centred", "Pr": "right-hand",
         "Pb": "free-floating"}


def lw(l):
    return sum(len(glyphs(w)) for w in l.words) + max(len(l.words) - 1, 0)


def main():
    rows = []
    for p in load(path=ZL, which="all", reason=REASON):
        cur, mine = [], []
        for l in [l for l in p.lines if l.kind[0] == "P" and l.words]:
            cur.append(l)
            if l.ends_paragraph:
                if len(cur) >= 3:
                    med = st.median(lw(x) for x in cur[:-1])
                    mine.append({"kind": cur[-1].kind, "one": len(cur[-1].words) == 1,
                                 "full": bool(med) and lw(cur[-1]) / med >= 0.9, "last_on_page": False})
                cur = []
        if mine and not cur:
            mine[-1]["last_on_page"] = True
        rows += mine
    def tab(sel):
        out = collections.OrderedDict()
        for k in sorted({r["kind"] for r in sel}):
            s = [r for r in sel if r["kind"] == k]
            out[f"{k} ({NAMES.get(k, k)})"] = {"paragraphs": len(s), "one_word": sum(r["one"] for r in s),
                                              "full": sum(r["full"] for r in s)}
        out["all"] = {"paragraphs": len(sel), "one_word": sum(r["one"] for r in sel),
                      "full": sum(r["full"] for r in sel)}
        return out
    res = {"note": "unplanned, exploratory, not a finding; 'full' here uses letter counts, not the run's widths",
           "paragraphs_of_3_or_more_lines_by_kind_of_last_line": tab(rows),
           "the_last_paragraph_on_each_page": tab([r for r in rows if r["last_on_page"]])}
    out = ROOT / "results" / "paraend"
    out.mkdir(parents=True, exist_ok=True)
    (out / "kinds.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
