"""PARAEND: how much of the book the glyph map could give ink widths for. Counts NON-FINAL lines only.

    python -I src/paraend_ink.py

The glyph map (Ryan Allen, ryanallen.com/voynich, CC BY 4.0; snapshot of 22 November 2026, kept outside the
repository at C:/projects/voynich-gaps/open, held-back leaves already cut out) gives every word it holds an ink
box: ink_x0, ink_x1 (pixels, leftmost and rightmost ink of the word). A line's ink width is then
    rightmost ink_x1 of its last word - leftmost ink_x0 of its first word,
usable only when the map holds the line's first and last word (words between may be missing). It is divided by
the line's small-letter height (from gaps.py, here the median height of the line's word ink boxes is used as a
stand-in) or, better, compared with the other lines of the same paragraph, so the unit drops out.

This script never opens a paragraph's last line: it reports, for paragraphs of 3+ lines on open pages, how many
have ink widths for ALL their non-final lines, and for how many lines. Whether the last line is in the map is
deliberately NOT counted here (that is part of the measurement the plan will make once).
Writes results/paraend/ink_coverage.json.
"""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import load  # noqa: E402
from paraend_core import OUT, group_of  # noqa: E402

MAP = Path("C:/projects/voynich-gaps/open/words.tsv")


def main():
    have = defaultdict(set)       # locus -> word numbers present (as strings)
    with MAP.open(encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if r["ink_x0"] and r["ink_x1"]:
                have[r["locus"]].add(int(r["word"]))
    pages = load(commas="join")   # map words are typed words with unsure spaces joined
    tot = defaultdict(lambda: defaultdict(int))
    for p in pages:
        g = group_of(p.section)
        lines = [l for l in p.lines if l.kind[0] == "P" and l.words]
        cur = []
        for l in lines:
            cur.append(l)
            if l.ends_paragraph:
                if len(cur) >= 3:
                    body = cur[:-1]
                    ok = [bool(have.get(f"{x.page}.{x.number}")) and 1 in have[f"{x.page}.{x.number}"]
                          and len(x.words) in have[f"{x.page}.{x.number}"] for x in body]
                    for key in (g, "all"):
                        tot[key]["paragraphs_3plus"] += 1
                        tot[key]["nonfinal_lines"] += len(body)
                        tot[key]["nonfinal_lines_with_ink_width"] += sum(ok)
                        tot[key]["paragraphs_all_nonfinal_covered"] += all(ok)
                        tot[key]["paragraphs_penultimate_and_one_more_covered"] += ok[-1] and sum(ok) >= 2
                cur = []
    res = {k: dict(v) for k, v in tot.items()}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "ink_coverage.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
