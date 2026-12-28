"""REVIEW3 exploratory: the columns of single signs (f49v, f66r, f76r) and the f57v rings. Counts only.
Unplanned, exploratory, not a finding."""
import sys, random, collections
sys.path.insert(0, "C:/projects/voynich/src")
from loader import load, glyphs
pages = {p.name: p for p in load(which="all", reason="REVIEW3: single-sign columns and f57v rings, order and repeats (counts only)", extras=True)}
allp = list(pages.values())
freq = collections.Counter(g for p in allp for l in p.lines if l.kind[0] == "P" for w in l.words for g in glyphs(w))
rank = {g: i for i, (g, _) in enumerate(freq.most_common(), 1)}
rng = random.Random(5)
for name in ("f49v", "f66r", "f76r"):
    p = pages[name]
    col = [l.words[0] for l in p.lines if l.kind == "L0" and len(l.words) == 1 and len(glyphs(l.words[0])) == 1]
    text = [l for l in p.lines if l.kind[0] == "P" and l.words]
    print("==", name, "single-sign column entries:", len(col), "different signs:", len(set(col)), "text lines:", len(text))
    print("   most used sign covers", max(collections.Counter(col).values()), "entries; signs used once:", sum(1 for v in collections.Counter(col).values() if v == 1))
    print("   overall frequency rank of the column signs (1 = most common sign in the book's text):", sorted(rank.get(s, 999) for s in set(col)))
    # repeats: best period
    best = max(((sum(col[i] == col[i+k] for i in range(len(col)-k)) / (len(col)-k), k) for k in range(1, len(col)//2 + 1)))
    print("   best repeat step:", best[1], "share of entries equal to the one that many steps later:", round(best[0], 2))
    if len(col) <= len(text):
        n = len(col)
        firsts = [glyphs(l.words[0])[0] for l in text[:n]]
        inline = [set(g for w in l.words for g in glyphs(w)) for l in text[:n]]
        m1 = sum(a == b for a, b in zip(col, firsts)); m2 = sum(a in s for a, s in zip(col, inline))
        s1 = s2 = 0; e1 = e2 = 0
        for _ in range(5000):
            c = col[:]; rng.shuffle(c)
            x1 = sum(a == b for a, b in zip(c, firsts)); x2 = sum(a in s for a, s in zip(c, inline))
            e1 += x1; e2 += x2; s1 += x1 >= m1; s2 += x2 >= m2
        print(f"   column sign equals first sign of the line beside it (lines taken in order from the top): {m1} of {n}; shuffled average {e1/5000:.1f}; shuffles as high {s1/5000:.3f}")
        print(f"   column sign occurs somewhere in that line: {m2} of {n}; shuffled average {e2/5000:.1f}; shuffles as high {s2/5000:.3f}")
p = pages["f57v"]
for l in p.lines:
    if l.kind == "Cc":
        u = l.words
        one = [w for w in u if len(glyphs(w)) == 1]
        best = max(((sum(u[i] == u[i+k] for i in range(len(u)-k)) / (len(u)-k), k) for k in range(1, len(u)//2 + 1)))
        rare = sum(1 for w in u for g in glyphs(w) if rank.get(g, 999) > 30)
        print("f57v ring", l.number, "units", len(u), "one-sign units", len(one), "different units", len(set(u)),
              "best repeat step", best[1], "share equal at that step", round(best[0], 2), "signs that are rare in the book's text:", rare)
p = pages["f116v"]; l = p.lines[0]
print("f116v: units", len(p.lines), "kind", l.kind, "words", len(l.words), "signs per word", [len(glyphs(w)) for w in l.words])
vocab = collections.Counter(w for q in allp if q.name != "f116v" for x in q.lines for w in x.words)
print("   times each f116v word occurs in the rest of the book:", [vocab.get(w, 0) for w in l.words])
for name in ("f17r", "f66r"):
    for x in pages[name].lines:
        if x.kind == "Lx":
            print(name, "Lx unit: words", len(x.words), "times each occurs in rest of book:", [vocab.get(w, 0) - 1 if vocab.get(w, 0) else 0 for w in x.words])
