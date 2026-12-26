"""Follow-up: could the text be a list? A second look at two Part 1 numbers (first half only).

    python -I src/lists_book_extra.py

1. The small rise of first signs down a page under the best order found: is it only the paragraph's first line
   (which opens with a tall sign) followed by ordinary lines? Here pairs whose upper line is a paragraph's
   first line, and pairs that cross a paragraph break, are left out. Lines are shuffled only inside their
   paragraph.
2. How many lines carry a place-locked word at all (share of lines), for the most locked words of Part 1.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np

import ideas_common as ic
from lists_book import best_order, same_rate, summary
from loader import ROOT, glyphs

OUT = ROOT / "results/lists_book_extra_explore.json"
SHUFFLES = 200


def paragraphs_first_signs(pages, language):
    """Per paragraph, the first signs of its lines after the first line."""
    out = []
    for p in ic.book_pages(pages, language):
        cur = None
        for l in p.lines:
            if l.kind[0] != "P" or not l.words:
                continue
            if l.starts_paragraph or cur is None:
                cur = []
                out.append(cur)
                if l.starts_paragraph:
                    continue                      # the paragraph's first line is left out
            cur.append(glyphs(l.words[0])[0])
    return [x for x in out if len(x) >= 2]


def main():
    pages = ic.load_half("explore")
    res = []
    for n, language in enumerate("AB", 1):
        rng = np.random.default_rng(100 + n)
        fs = paragraphs_first_signs(pages, language)
        seen_b, order = best_order(fs)
        seen_s = same_rate(fs)
        nb, ns = [], []
        for _ in range(SHUFFLES):
            sh = [list(rng.permutation(x)) for x in fs]
            nb.append(best_order(sh)[0])
            ns.append(same_rate(sh))
        row = {"pages": language, "paragraphs": len(fs), "line pairs": sum(len(x) - 1 for x in fs),
               "rise, best order found, paragraph-first lines left out": summary(seen_b, nb),
               "best order": " ".join(order[:12]),
               "same first sign, paragraph-first lines left out": summary(seen_s, ns)}
        lines = [l.words for p in ic.book_pages(pages, language) for l in p.lines if l.kind[0] == "P" and l.words]
        cover = {}
        for w, where in (("am", -1), ("dy", -1), ("saiin", 0), ("daiin", 0), ("dain", 0), ("dar", -1), ("chor", 1)):
            cover[f"{w} at {'last' if where == -1 else 'first' if where == 0 else 'second'} place"] = \
                float(np.mean([len(ws) > abs(where) and ws[where] == w for ws in lines]))
        row["share of lines with this word in this place"] = cover
        row["lines"] = len(lines)
        res.append(row)
        print(row, flush=True)
    ic.save_json(OUT, res)


if __name__ == "__main__":
    main()
