"""REVIEW3 exploratory: zodiac labels as a possible 'known list'. Counts only, no words printed.
Unplanned, exploratory, not a finding."""
import sys, random, itertools, collections
sys.path.insert(0, "C:/projects/voynich/src")
from loader import load, glyphs
pages = [p for p in load(which="all", reason="REVIEW3: zodiac label overlap and neighbour likeness (counts only)") if p.section == "zodiac"]
def ed(a, b):
    a, b = glyphs(a), glyphs(b)
    d = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, y in enumerate(b, 1):
            p, d[j] = d[j], min(d[j] + 1, d[j-1] + 1, p + (x != y))
    return d[-1]
labs = {p.name: ["".join(l.words) for l in p.lines if l.kind == "Lz" and l.words] for p in pages}
first = {p.name: [l.words[0] for l in p.lines if l.kind == "Lz" and l.words] for p in pages}
alltok = [w for v in first.values() for w in v]
print("zodiac pages", len(labs), "label units", sum(len(v) for v in labs.values()), "different first words", len(set(alltok)))
c = collections.Counter(alltok)
print("first words used once:", sum(1 for w in c if c[w] == 1), "; used on 2+ pages:", sum(1 for w in c if sum(w in set(v) for v in first.values()) >= 2),
      "; on 6+ pages:", sum(1 for w in c if sum(w in set(v) for v in first.values()) >= 6))
# if labels were one shared list (day numbers), page sets would overlap heavily
names = list(first)
ov = [len(set(first[a]) & set(first[b])) / min(len(set(first[a])), len(set(first[b]))) for a, b in itertools.combinations(names, 2)]
print("mean share of a page's label words also on another zodiac page (pairwise):", round(sum(ov)/len(ov), 3), "max", round(max(ov), 3))
# same-position match across pages with 30 labels, any rotation, either direction
full = [n for n in names if len(first[n]) == 30]
best = []
for a, b in itertools.combinations(full, 2):
    m = 0
    for rev in (False, True):
        y = first[b][::-1] if rev else first[b]
        for s in range(30):
            m = max(m, sum(first[a][i] == y[(i + s) % 30] for i in range(30)))
    best.append(m)
print("pages with 30 labels:", len(full), "; best same-position exact matches over all rotations, per page pair: mean", round(sum(best)/len(best), 2), "max", max(best))
# neighbour likeness in typed order against a shuffle inside the page
rng = random.Random(3)
def adj(v): return sum(ed(v[i], v[i+1]) for i in range(len(v)-1)) / (len(v)-1)
obs = sum(adj(v) for v in first.values()) / len(first)
sh = []
for _ in range(2000):
    t = 0
    for v in first.values():
        w = v[:]; rng.shuffle(w); t += adj(w)
    sh.append(t / len(first))
print("mean sign changes between neighbouring labels:", round(obs, 3), "; shuffled inside the page:", round(sum(sh)/len(sh), 3),
      "; share of shuffles as low or lower:", sum(x <= obs for x in sh) / len(sh))
# length trend along the ring (a counting system grows): rank correlation of position and length
def spear(x, y):
    def rk(v):
        o = sorted(range(len(v)), key=lambda i: v[i]); r = [0]*len(v)
        i = 0
        while i < len(o):
            j = i
            while j + 1 < len(o) and v[o[j+1]] == v[o[i]]: j += 1
            for k in range(i, j+1): r[o[k]] = (i + j) / 2
            i = j + 1
        return r
    rx, ry = rk(x), rk(y); n = len(x); mx, my = sum(rx)/n, sum(ry)/n
    num = sum((a-mx)*(b-my) for a, b in zip(rx, ry)); den = (sum((a-mx)**2 for a in rx) * sum((b-my)**2 for b in ry)) ** .5
    return num/den if den else 0
print("position against label length, per page:", [round(spear(list(range(len(v))), [len(glyphs(w)) for w in v]), 2) for v in first.values()])
# first sign shares
fs = collections.Counter(glyphs(w)[0] for w in alltok)
print("first sign of zodiac labels (share):", [(k, round(v/len(alltok), 2)) for k, v in fs.most_common(4)])
