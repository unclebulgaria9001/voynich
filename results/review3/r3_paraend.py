"""REVIEW3 exploratory: how paragraph units are built from the typed copy. Counts only.
Unplanned, exploratory, not a finding."""
import sys, collections, statistics as st
sys.path.insert(0, "C:/projects/voynich/src")
from loader import load, glyphs
pages = load(which="all", reason="REVIEW3: paragraph-end unit kinds and possible missed breaks (counts only)")
def lw(l): return sum(len(glyphs(w)) for w in l.words) + max(len(l.words)-1, 0)
paras = []; dangling = 0; dang_pages = 0
for p in pages:
    cur = []
    for l in [l for l in p.lines if l.kind[0] == "P" and l.words]:
        cur.append(l)
        if l.ends_paragraph:
            paras.append((p, cur)); cur = []
    if cur:
        dangling += len(cur); dang_pages += 1
print("paragraph units:", len(paras), "lines left over with no end mark:", dangling, "on pages:", dang_pages)
sizes = collections.Counter(min(len(c), 4) for _, c in paras)
print("units by lines (4 = 4+):", sorted(sizes.items()))
big = [(p, c) for p, c in paras if len(c) >= 3]
print("3+ line paragraphs:", len(big))
print("kind of LAST line, 3+:", collections.Counter(c[-1].kind for _, c in big))
print("kind of last line when it has ONE word:", collections.Counter(c[-1].kind for _, c in big if len(c[-1].words) == 1))
print("kind of last line when TWO words:", collections.Counter(c[-1].kind for _, c in big if len(c[-1].words) == 2))
print("pages of one-word endings:", [(p.name, c[-1].kind, len(c)) for p, c in big if len(c[-1].words) == 1])
# does first line carry the start mark?
print("first line has start mark, 3+:", sum(c[0].starts_paragraph for _, c in big), "of", len(big))
# start marks inside paragraph (not first line)
print("start marks on non-first lines inside 3+ units:", sum(l.starts_paragraph for _, c in big for l in c[1:]))
# one- and two-line units: kinds and words
small = [(p, c) for p, c in paras if len(c) <= 2]
print("1-2 line units:", len(small), "kinds of their last line:", collections.Counter(c[-1].kind for _, c in small))
one = [(p, c) for p, c in paras if len(c) == 1]
print("1-line units:", len(one), "word counts:", sorted(collections.Counter(len(c[0].words) for _, c in one).items()))
print("1-line units by kind and <=2 words:", collections.Counter(c[0].kind for _, c in one if len(c[0].words) <= 2))
# 1-line units of <=3 words that come right after another paragraph unit on the same page
prev = {}
after = collections.Counter()
for i, (p, c) in enumerate(paras):
    if len(c) == 1 and len(c[0].words) <= 3 and i > 0 and paras[i-1][0] is p:
        after[(c[0].kind, len(paras[i-1][1]) >= 3)] += 1
print("short 1-line units (<=3 words) directly after a unit on same page (kind, previous is 3+):", dict(after))
# Non-P units between: are there Pt/Pr/Pc lines inside 3+ units not at the end?
print("kinds of non-last lines in 3+ units:", collections.Counter(l.kind for _, c in big for l in c[:-1]))
# possible missed breaks: inside 3+ paragraphs, a non-first line that starts with p or f (the usual paragraph opener)
gal = lambda w: glyphs(w)[0] in ("p", "f", "cph", "cfh")
first_gal = sum(gal(c[0].words[0]) for _, c in big)
print("3+ paragraphs whose first word starts with p/f sign:", first_gal, "of", len(big))
inner = [(p, c, i) for p, c in big for i in range(1, len(c)) if gal(c[i].words[0])]
print("non-first lines in 3+ paragraphs starting with p/f sign:", len(inner), "of", sum(len(c)-1 for _, c in big))
# for those, how full is the line above against the paragraph's median non-final width?
full_above = 0; ratios = []
for p, c, i in inner:
    med = st.median(lw(l) for l in c[:-1])
    r = lw(c[i-1]) / med if med else 0
    ratios.append(r); full_above += r >= 0.9
print("  of these, line above is full (>=0.9 of the middle width):", full_above, "; under 0.8:", sum(r < 0.8 for r in ratios))
by = collections.Counter(p.section for p, c, i in inner)
print("  by section:", dict(by))
# base rate: any non-first line, share with line above >=0.9
allr = []
for p, c in big:
    med = st.median(lw(l) for l in c[:-1])
    for i in range(1, len(c)-0):
        allr.append(lw(c[i-1]) / med if med else 0)
print("  base rate, line above full, all non-first lines:", round(sum(r >= 0.9 for r in allr)/len(allr), 3))
# words on last line: full table 1..>=
print("words on last line, 3+:", sorted(collections.Counter(len(c[-1].words) for _, c in big).items()))
print("by section 3+:", collections.Counter(p.section for p, c in big))
# what would the shares be if the possible missed breaks were real ends after a full line
n = len(big); full_now = 0
for p, c in big:
    med = st.median(lw(l) for l in c[:-1]); full_now += (lw(c[-1]) / med >= 0.9)
print("full last lines now:", full_now, "of", n, "=", round(full_now/n, 3),
      "; if every inner p/f line after a full line were a missed break:", round((full_now + full_above)/(n + full_above), 3))
