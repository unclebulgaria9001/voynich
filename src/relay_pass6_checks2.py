"""Relay pass 6, second quick checks (controls for the first). Leads only, not findings."""
import json, random, csv, sys, math
from collections import Counter
sys.path.insert(0, "src")
from loader import load
random.seed(17)
pages = [p for p in load() if p.section == "stars" and p.name[1:4].isdigit() and int(p.name[1:4]) >= 103]
P = {p.name: p for p in pages}
idx = {r["word"]: int(r["times_in_open_pages"]) for r in csv.DictReader(open("data/words/word_index.csv", encoding="utf-8"))}
def plines(p): return [l for l in p.lines if l.kind[:1] == "P"]
def pw(p): return [w for l in plines(p) for w in l.words]
cache = {}
def near(a, b):
    if a == b: return 2
    k = (a, b)
    if k in cache: return cache[k]
    r = 0; la, lb = len(a), len(b)
    if abs(la - lb) <= 1:
        if la == lb: r = sum(x != y for x, y in zip(a, b)) == 1
        else:
            s, t = (a, b) if la < lb else (b, a); r = any(t[:i] + t[i + 1:] == s for i in range(len(t)))
    if not r and min(la, lb) >= 3:
        c = 0
        while c < min(la, lb) and a[c] == b[c]: c += 1
        r = c >= max(la, lb) - 2 and c >= 2
    cache[k] = cache[(b, a)] = int(bool(r)); return cache[k]
def pr(la, lb): return [sum(near(a, b) == 2 for a in la for b in lb), sum(near(a, b) >= 1 for a in la for b in lb), len(la) * len(lb)]
out = {}
# 1. control: paragraph-first lines against far lines, and other lines against far lines; then the same with the first word of every line left out
for drop in (0, 1):
    acc = {k: [0, 0, 0] for k in ("first line of a paragraph with the line above", "first line of a paragraph with far lines", "other line with the line above", "other line with far lines")}
    for p in pages:
        L = [l.words[drop:] for l in plines(p)]; S = [bool(l.starts_paragraph) for l in plines(p)]
        for i in range(1, len(L)):
            k = "first line of a paragraph" if S[i] else "other line"
            t = pr(L[i], L[i - 1])
            for x in range(3): acc[k + " with the line above"][x] += t[x]
            for j in range(len(L)):
                if abs(i - j) >= 10 and (j % 3 == i % 3):
                    t = pr(L[i], L[j])
                    for x in range(3): acc[k + " with far lines"][x] += t[x]
    out["near_repeat_control_first_word_dropped" if drop else "near_repeat_control"] = {k: {"pairs": v[2], "exact_per_1000": round(1000 * v[0] / v[2], 1), "near_per_1000": round(1000 * v[1] / v[2], 1)} for k, v in acc.items()}
# 2. the right-set line on 108v
out["f108v_right_set_line"] = [[w, idx.get(w)] for l in plines(P["f108v"]) if l.kind == "Pr" for w in l.words]
# 3. likeness of facing pages, two sides of a leaf, same face of a sheet
top = [w for w, _ in Counter(w for p in pages for w in pw(p)).most_common(60)]
vec = {n: [Counter(pw(P[n]))[w] / len(pw(P[n])) for w in top] for n in P}
def cos(a, b): return round(sum(x * y for x, y in zip(vec[a], vec[b])) / math.sqrt(sum(x * x for x in vec[a]) * sum(y * y for y in vec[b])), 3)
names = list(P); allc = sorted([cos(a, b) for i, a in enumerate(names) for b in names[i + 1:]], reverse=True)
def rank(v): return 1 + sum(x > v for x in allc)
face = [("f103v","f104r"),("f106v","f107r"),("f107v","f108r"),("f108v","f111r"),("f111v","f112r"),("f112v","f113r")]
sheetface = [("f108v","f111r"),("f108r","f111v"),("f107v","f112r"),("f107r","f112v"),("f106v","f113r"),("f106r","f113v"),("f104v","f115r"),("f104r","f115v")]
out["facing_now"] = [[a, b, cos(a, b), rank(cos(a, b))] for a, b in face]
out["same_face_of_one_sheet"] = [[a, b, cos(a, b), rank(cos(a, b))] for a, b in sheetface]
out["pairs_total"] = len(allc); out["median_all_pairs"] = allc[len(allc) // 2]
# 4. m words not at a line end
out["m_not_line_final"] = [[p.name, l.number if hasattr(l, "number") else None, j + 1, len(l.words), w] for p in pages for l in plines(p) for j, w in enumerate(l.words[:-1]) if w.endswith("m")]
# 5. long blocks against the short paragraphs on the same pages
def paras(p):
    o = []
    for l in plines(p):
        if l.starts_paragraph or not o: o.append([])
        o[-1].append(l)
    return o
E1 = ["qokeey","qokeedy","qokedy","shedy","okeey","okedy","chedy"]
lb = {}
for n in ("f108v", "f111r", "f111v", "f108r", "f103r"):
    long_w = [w for par in paras(P[n]) if len(par) >= 8 for l in par for w in l.words]; short_w = [w for par in paras(P[n]) if len(par) < 8 for l in par for w in l.words]
    f = lambda ws: [len(ws), round(100 * sum("ed" in w for w in ws) / max(1, len(ws)), 1), round(100 * sum(w in E1 for w in ws) / max(1, len(ws)), 1)]
    lb[n] = {"paragraphs_of_8_lines_or_more [words, ed, family 1]": f(long_w), "shorter paragraphs": f(short_w)}
out["long_blocks_vs_short"] = lb
# 6. lines beginning with y, by place in paragraph
pos = Counter(); ys = Counter()
for p in pages:
    for par in paras(p):
        for j, l in enumerate(par):
            k = "first" if j == 0 else "last" if j == len(par) - 1 else "second" if j == 1 else "middle"
            pos[k] += 1; ys[k] += l.words[0][0] == "y"
out["lines_starting_y_by_place_in_paragraph"] = {k: [ys[k], pos[k]] for k in pos}
# 7. first word of first line vs words in first lines: tall signs anywhere in the first line (known outside), for the control
tl = [sum(any(c in "pf" for c in w) for w in l.words[1:]) for p in pages for par in paras(p) for l in par[:1]]; n1 = sum(len(l.words) - 1 for p in pages for par in paras(p) for l in par[:1])
ot = sum(any(c in "pf" for c in w) for p in pages for par in paras(p) for l in par[1:] for w in l.words[1:]); n2 = sum(len(l.words) - 1 for p in pages for par in paras(p) for l in par[1:])
out["words_with_p_or_f_after_first_word"] = {"first_lines_per_100": round(100 * sum(tl) / n1, 1), "other_lines_per_100": round(100 * ot / n2, 1)}
json.dump(out, open("results/relay_pass6_checks2.json", "w", encoding="utf-8"), indent=1, ensure_ascii=True, default=str)
print(json.dumps(out)[:6000])
