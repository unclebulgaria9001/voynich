"""REVIEW3 exploratory: do the eye-check sheet's line numbers match the count of text lines on the page?
Counts only. Unplanned, exploratory, not a finding."""
import sys, csv
sys.path.insert(0, "C:/projects/voynich/src")
from loader import load
pages = {p.name: p for p in load(which="all", reason="REVIEW3: eye-check sheet line numbers against text-line counts")}
rows = list(csv.reader(open("C:/projects/voynich/results/eyecheck/sheet.csv", encoding="utf-8")))[1:]
bad = 0; two = 0
for r in rows:
    n, kind, page, a, b, nl, k = r[:7]
    p = pages[page]
    plines = [l for l in p.lines if l.kind[0] == "P" and l.words]
    idx = [i for i, l in enumerate(plines, 1) if l.number == b]
    pos = idx[0] if idx else None
    lab_before = sum(1 for l in p.lines[: [l.number for l in p.lines].index(b)] if l.kind[0] != "P")
    if str(pos) != b: bad += 1
    if kind == "A" and int(nl) < 3: two += 1
    if str(pos) != b:
        print(n, kind, page, "sheet line", b, "text-line position", pos, "of", len(plines), "text lines; non-text units before it:", lab_before, "last kind", [l.kind for l in plines if l.number == b])
print("rows", len(rows), "rows where sheet number is not the text-line count:", bad, "; part A rows with 2-line paragraphs:", two)
print("part B kinds:", [(r[2], [l.kind for l in pages[r[2]].lines if l.number == r[4]][0]) for r in rows if r[1] == "B"])
import collections
print("part A by section:", collections.Counter(pages[r[2]].section for r in rows if r[1]=="A"))
print("part C by section:", collections.Counter(pages[r[2]].section for r in rows if r[1]=="C"))
