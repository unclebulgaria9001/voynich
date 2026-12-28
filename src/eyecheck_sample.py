"""EYECHECK: draw a fixed random sample of paragraph ends for a person to check against the photographs.

    python -I src/eyecheck_sample.py

This is not a test and gives no verdict. It reads the book only through loader.load (whole book, logged) and
writes results/eyecheck/sheet.csv with places and counts only: no manuscript text is written.

Three kinds of row:
  A  40 paragraph ends drawn at random (paragraphs of 2 or more lines);
  B  every paragraph the typed copy ends on a one-word line;
  C  20 long paragraphs (8+ lines) drawn at random, to look for a break the typist may have missed inside.
"""
import csv
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, ZL, load  # noqa: E402

REASON = "EYECHECK: sample of paragraph ends for a person to check against the photographs (places and counts only)"
SEED = 20261229
OUT = ROOT / "results" / "eyecheck"


# The viewer (Jason Davies, jasondavies.com/voynich) shows some fold-out leaves together under one name.
VIEWER = {"f67r2": "f67r1_f67r2", "f85r2": "f85r2_f86v4_f86v6", "f86v6": "f85r2_f86v4_f86v6",
          "f86v3": "f86v5_f86v3", "fRos": "Ros", "f76v": "f76v_f77r", "f77r": "f76v_f77r",
          "f105v": "f105v_f106r", "f106r": "f105v_f106r", "f48v": "f48v_f49r", "f49r": "f48v_f49r",
          "f57v": "f57v_f58r", "f58r": "f57v_f58r"}


def link(page):
    return f"https://www.jasondavies.com/voynich/{VIEWER.get(page, page)}/"


def main():
    paras = []
    for p in load(path=ZL, which="all", reason=REASON):
        cur = []
        for l in [l for l in p.lines if l.kind[0] == "P" and l.words]:
            cur.append(l)
            if l.ends_paragraph:
                if len(cur) >= 2:
                    paras.append((p.name, cur[0].number, cur[-1].number, len(cur), len(cur[-1].words)))
                cur = []
    rng = random.Random(SEED)
    a = rng.sample(paras, 40)
    b = [x for x in paras if x[4] == 1 and x not in a]
    longs = [x for x in paras if x[3] >= 8 and x not in a and x not in b]
    c = rng.sample(longs, min(20, len(longs)))
    rows = [("A", x) for x in a] + [("B", x) for x in b] + [("C", x) for x in c]
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "sheet.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["row", "kind", "page", "paragraph starts at typed line", "paragraph ends at typed line",
                    "lines (typed copy)", "words on last line (typed copy)", "photograph",
                    "is this really where the paragraph ends? (yes/no/not sure)",
                    "words on the last line by eye",
                    "where does the last line sit? (left/centre/right)",
                    "kind C only: is there a break inside? at which line?", "notes"])
        for i, (k, x) in enumerate(rows, 1):
            w.writerow([i, k, x[0], x[1], x[2], x[3], x[4], link(x[0]), "", "", "", "", ""])
    print(f"paragraphs {len(paras)}; rows A {len(a)}, B {len(b)}, C {len(c)}; pages in sheet {len({x[0] for _, x in rows})}")


if __name__ == "__main__":
    main()
