"""EYECHECK, second version: pages for a person to mark paragraph ends on, with the typed copy's answer kept apart.

    python -I src/eyecheck_sample.py

Not a test, no verdict. Reads the book only through loader.load (whole book, logged). Writes places and counts
only, never manuscript text:
  results/eyecheck/pages.csv      15 pages drawn at random (5 star, 5 plant, 5 other), blank answer columns
  results/eyecheck/typed_answers.csv   what the typed copy says for those pages (look only afterwards)
  results/eyecheck/one_word.csv   every one-word last line of a paragraph of 3 or more lines
Lines are counted from the top of the page's paragraph text. Labels and rings are not counted. A title typed as
its own unit shares a row with the line before it, so it is not counted as a new line.
"""
import csv
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, ZL, load  # noqa: E402
from paraend_core import group_of  # noqa: E402

REASON = "EYECHECK v2: pages for a person to mark paragraph ends on (places and counts only)"
SEED = 20261230
OUT = ROOT / "results" / "eyecheck"
KIND = {"P0": "ordinary", "P1": "ordinary", "Pt": "title", "Pc": "centred", "Pr": "right-hand", "Pb": "free-floating"}
VIEWER = {"f67r2": "f67r1_f67r2", "f85r2": "f85r2_f86v4_f86v6", "f86v6": "f85r2_f86v4_f86v6",
          "f86v4": "f85r2_f86v4_f86v6", "f86v5": "f86v5_f86v3", "f86v3": "f86v5_f86v3", "fRos": "Ros",
          "f76v": "f76v_f77r", "f77r": "f76v_f77r", "f105v": "f105v_f106r", "f106r": "f105v_f106r",
          "f48v": "f48v_f49r", "f49r": "f48v_f49r", "f57v": "f57v_f58r", "f58r": "f57v_f58r",
          "f94v": "f94v_f95r1_f95r2", "f88v": "f88v_f89r1_f89r2"}


def link(page):
    return f"https://www.jasondavies.com/voynich/{VIEWER.get(page, page)}/"


def write(name, head, rows):
    with (OUT / name).open("w", newline="\n", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


def main():
    pages = {}
    for p in load(path=ZL, which="all", reason=REASON):
        row, cur, ends = 0, 0, []
        for l in [l for l in p.lines if l.kind[0] == "P" and l.words]:
            if l.kind != "Pt" or row == 0:
                row += 1
            cur += 1
            if l.ends_paragraph:
                ends.append((row, cur, len(l.words), KIND.get(l.kind, l.kind)))
                cur = 0
        if ends:
            pages[p.name] = (group_of(p.section), row, ends)
    rng = random.Random(SEED)
    pick = []
    for want in ("star", "plant", None):
        pool = sorted(n for n, (g, _, e) in pages.items() if n not in pick and sum(x[1] >= 3 for x in e) >= 2
                      and (g.startswith(want) if want else not g.startswith(("star", "plant"))))
        pick += rng.sample(pool, min(5, len(pool)))
    OUT.mkdir(parents=True, exist_ok=True)
    write("pages.csv", ["page", "photograph", "text lines you count", "lines where a paragraph ends (by eye)",
                        "not sure about lines", "notes"], [[n, link(n), "", "", "", ""] for n in pick])
    write("typed_answers.csv", ["page", "text lines", "paragraph ends at line", "words on that line", "kind of line"],
          [[n, pages[n][1], e[0], e[2], e[3]] for n in pick for e in pages[n][2]])
    one = [[n, e[0], pages[n][1], e[3], link(n), "", ""] for n in pages for e in pages[n][2]
           if e[1] >= 3 and e[2] == 1]
    write("one_word.csv", ["page", "at text line", "of text lines", "kind (typed copy)", "photograph",
                           "by eye: last line, title, label or stray?", "left / centre / right"], one)
    print("groups:", sorted({g for g, _, _ in pages.values()}), "picked:", pick, "one-word rows:", len(one))
    for r in one:
        print(r[:4])


if __name__ == "__main__":
    main()
