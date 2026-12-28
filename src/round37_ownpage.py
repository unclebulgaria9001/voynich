"""Round 37, a fifth picture: which label words also stand in the running text of their own page. Exploration, no test.

    python -I src/round37_ownpage.py        # writes results/round37/ownpage.json

For each page: how many different label words it has, how many of them are in its running text, the same for jar words, and for
each word place 1 if that word is a label on this very page, 0 if not. Never the word.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import book  # noqa: E402
import round37_core as core  # noqa: E402
import runlog  # noqa: E402
from round37_run import PAGES  # noqa: E402

WHY = "Round 37, a picture: label words that also stand in the running text of their own page"


def main():
    with runlog.start(kind="exploration", reason=WHY, seed=None) as run:
        b = core.Book(book.read(purpose="exploration", why=WHY, pages=PAGES, copy="ZL3b", line_kinds="all", loose_text=False,
                                spaces="split", give="words"))
        pages = []
        for i, (p, body) in enumerate(zip(b.pages, b.body)):
            mine, jars = {w for j, w, *_ in b.labels if j == i}, {w for j, w, k, *_ in b.labels if j == i and k == "Lc"}
            text = {w for _, ws, _ in body for w in ws}
            pages.append([p.name, [len(mine), len(mine & text), len(jars), len(jars & text)],
                          ["".join(str(int(w in mine)) for w in ws) for _, ws, _ in body]])
        with run.result("results/round37/ownpage.json").open("x", encoding="utf-8", newline="\n") as f:
            json.dump(dict(what=__doc__.split("\n\n")[2], pages=pages), f, separators=(",", ":"))
        run.reported_figures = 4
    both = [p for p in pages if p[1][0] and p[2]]
    print("pages with labels and text", len(both), "labels", sum(p[1][0] for p in both), "found", sum(p[1][1] for p in both),
          "jars", sum(p[1][2] for p in both), "found", sum(p[1][3] for p in both), "places", sum("".join(p[2]).count("1") for p in both))
    print(sorted(((round(p[1][1] / p[1][0], 2), p[0], p[1]) for p in both if p[1][1]), reverse=True))


if __name__ == "__main__":
    main()
