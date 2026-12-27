"""Relay pass 2 quick checks (folios 25v to 57r). Leads only, not findings."""
import json, random, csv, sys, statistics as st
from collections import Counter, defaultdict
sys.path.insert(0, "src")
from loader import load, glyphs
random.seed(15)
pages = load()
P = {p.name: p for p in pages}
mine = ["f" + l.strip().split("_", 1)[1][:-4] for l in open("results/relay/pass_2_files.txt") if l.strip()]
H = [p.name for p in pages if p.section == "herbal"]
def words(n): return [w for l in P[n].lines if l.kind[:1] == "P" for w in l.words]
K = ["cheol", "sheol", "saiin", "s", "qokeol", "okeol"]
E = ["qokeey", "qokeedy", "qokedy", "shedy", "okeey", "okedy", "chedy"]
A2 = ["aiin", "ar", "al", "okaiin", "qokaiin", "otaiin", "or"]
def row(n):
    w = words(n); c = Counter(w); N = max(len(w), 1); p = P[n]
    ends = [l.words[-1] for l in p.lines if l.kind[:1] == "P" and l.words]
    return {"sheet": p.quire + str(p.bifolio), "leaf": p.leaf, "hand": p.hand, "lang": p.language, "words": len(w),
            "paras": sum(1 for l in p.lines if l.starts_paragraph), "lines": sum(1 for l in p.lines if l.kind[:1] == "P"),
            "e_any": round(100 * sum("e" in x for x in w) / N, 1), "eo": round(100 * sum("eo" in x for x in w) / N, 1),
            "m_end": round(100 * sum(x.endswith("m") for x in w) / N, 1), "daiin": round(100 * c["daiin"] / N, 1),
            "six": round(100 * sum(c[k] for k in K) / N, 1), "famE": round(100 * sum(c[k] for k in E) / N, 1),
            "famA2": round(100 * sum(c[k] for k in A2) / N, 1),
            "g_lineend": sum(x.endswith("g") for x in ends), "m_lineend": sum(x.endswith("m") for x in ends)}
R = {n: row(n) for n in H}
out = {"rows_mine": {n: R[n] for n in mine}}
MEAS = ["e_any", "eo", "m_end", "daiin", "six", "famE", "famA2"]
def mean(v): return round(sum(v) / len(v), 1) if v else None
# means by style, by style+hand, by sheet (my section)
by = defaultdict(list)
for n in mine: by[(R[n]["lang"], R[n]["hand"], R[n]["sheet"])].append(n)
out["by_sheet_mine"] = {f"{k[0]}|scribe{k[1]}|{k[2]}": {"pages": v, **{m: mean([R[n][m] for n in v]) for m in MEAS}} for k, v in sorted(by.items())}
for scope, pool in (("mine", mine), ("all_herbal", H)):
    g = defaultdict(list)
    for n in pool: g[(R[n]["lang"], R[n]["hand"])].append(n)
    out["by_style_scribe_" + scope] = {f"{k[0]}|scribe{k[1]}": {"n": len(v), **{m: [mean([R[n][m] for n in v]), min(R[n][m] for n in v), max(R[n][m] for n in v)] for m in MEAS}} for k, v in sorted(g.items())}
# does a measure go with the sheet beyond the leaf? compare a leaf with the other leaf of its sheet (style A scribe 1 herbal, all open)
def leafmeans(pool, m):
    d = defaultdict(list)
    for n in pool: d[(R[n]["sheet"], R[n]["leaf"])].append(R[n][m])
    return {k: sum(v) / len(v) for k, v in d.items()}
def corr(x, y):
    if len(x) < 3: return None
    mx, my = sum(x) / len(x), sum(y) / len(y)
    sx = sum((a - mx) ** 2 for a in x) ** .5; sy = sum((b - my) ** 2 for b in y) ** .5
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sx * sy) if sx and sy else None
def sheet_test(pool, m, tries=20000):
    lm = leafmeans(pool, m); sh = defaultdict(list)
    for (s, lf), v in lm.items(): sh[s].append(v)
    pairs = [v for v in sh.values() if len(v) == 2]
    if len(pairs) < 4: return {"pairs": len(pairs)}
    x = [a for a, b in pairs]; y = [b for a, b in pairs]
    obs = sum(abs(a - b) for a, b in pairs) / len(pairs)
    flat = x + y; cnt = 0
    for _ in range(tries):
        random.shuffle(flat)
        d = sum(abs(flat[2 * i] - flat[2 * i + 1]) for i in range(len(pairs))) / len(pairs)
        cnt += d <= obs
    return {"pairs": len(pairs), "mean_gap_same_sheet": round(obs, 2), "corr": round(corr(x, y), 2), "share_of_shuffles_as_small": round(cnt / tries, 4)}
def rv_test(pool, m):
    d = defaultdict(dict)
    for n in pool: d[R[n]["leaf"]][n[-1]] = R[n][m]
    pr = [(v["r"], v["v"]) for v in d.values() if "r" in v and "v" in v]
    return {"leaves": len(pr), "corr_recto_verso": round(corr([a for a, b in pr], [b for a, b in pr]) or 0, 2)}
A1 = [n for n in H if R[n]["lang"] == "A" and R[n]["hand"] == "1" and R[n]["words"] >= 40]
B2 = [n for n in H if R[n]["lang"] == "B" and R[n]["hand"] == "2" and R[n]["words"] >= 40]
out["sheet_tests"] = {}
for nm, pool in (("A_scribe1_all_open_herbal", A1), ("A_scribe1_mine", [n for n in A1 if n in mine]), ("B_scribe2_all_open_herbal", B2)):
    out["sheet_tests"][nm] = {m: {**sheet_test(pool, m), **rv_test(pool, m)} for m in ("e_any", "m_end", "daiin", "famE", "famA2", "six")}
# lead 12: e_any by quire for style A scribe 1
q = defaultdict(list)
for n in A1: q[P[n].quire].append(R[n]["e_any"])
out["e_any_by_gathering_A1"] = {k: [len(v), mean(v), min(v), max(v)] for k, v in sorted(q.items())}
q = defaultdict(list)
for n in A1: q[R[n]["sheet"]].append(R[n]["m_end"])
out["m_end_by_sheet_A1"] = {k: [len(v), mean(v), min(v), max(v)] for k, v in sorted(q.items())}
out["m_end_high_pages_all"] = {n: [R[n]["m_end"], R[n]["sheet"], R[n]["lang"], R[n]["hand"]] for n in H if R[n]["words"] >= 40 and R[n]["m_end"] >= 8}
# lead 7: daiin rank
rk = sorted(H, key=lambda n: -R[n]["daiin"])
out["daiin_top12_herbal"] = [(n, R[n]["daiin"], R[n]["lang"]) for n in rk[:12]]
crea = ["f25v", "f33r", "f34v", "f35v", "f37v", "f43v", "f52r", "f53r", "f55v"]
out["daiin_creature_pages"] = {n: [R[n]["daiin"], rk.index(n) + 1, R[n]["lang"]] for n in crea}
out["daiin_mean_A_mine"] = mean([R[n]["daiin"] for n in mine if R[n]["lang"] == "A"]); out["daiin_mean_B_mine"] = mean([R[n]["daiin"] for n in mine if R[n]["lang"] == "B"])
# titles, labels
idx = {r["word"]: r for r in csv.DictReader(open("data/words/word_index.csv", encoding="utf-8"))}
tl = {}
for n in mine:
    for l in P[n].lines:
        if l.kind not in ("P0",):
            tl[f"{n}.{l.number}.{l.kind}"] = [(w, int(idx[w]["times_in_open_pages"]) if w in idx else None) for w in l.words]
out["special_lines"] = tl
def once(ws):
    ws = [w for w in ws if w in idx]; return [sum(int(idx[w]["times_in_open_pages"]) == 1 for w in ws), len(ws)]
out["once_share_ordinary_mine"] = once([w for n in mine for l in P[n].lines if l.kind == "P0" for w in l.words])
lastw = []
for n in mine:
    ls = [l for l in P[n].lines if l.kind == "P0" and l.words]
    for i, l in enumerate(ls):
        if i + 1 == len(ls) or ls[i + 1].starts_paragraph: lastw += l.words[-2:]
out["once_share_last2_of_paragraph_mine"] = once(lastw)
# lead 15: paragraphs not starting with a tall sign
TALL = ("p", "t", "k", "f", "cph", "cth", "ckh", "cfh")
out["para_first_not_tall"] = [(n, R[n]["lang"], l.number, l.words[0]) for n in mine for l in P[n].lines if l.starts_paragraph and l.words and glyphs(l.words[0])[0] not in TALL]
out["para_count_mine"] = sum(R[n]["paras"] for n in mine)
pf = defaultdict(Counter)
for n in mine:
    for l in P[n].lines:
        if l.starts_paragraph and l.words: pf[R[n]["lang"]][glyphs(l.words[0])[0]] += 1
out["para_first_glyph_by_style"] = {k: dict(v.most_common()) for k, v in pf.items()}
# lead 16: line-end g by leaf
g = defaultdict(lambda: [0, 0])
for n in mine:
    g[R[n]["leaf"] + "|" + R[n]["lang"] + R[n]["hand"]][0] += R[n]["g_lineend"]; g[R[n]["leaf"] + "|" + R[n]["lang"] + R[n]["hand"]][1] += R[n]["lines"]
out["g_lineend_by_leaf"] = {k: v for k, v in g.items()}
tot = defaultdict(lambda: [0, 0, 0])
for n in mine:
    k = R[n]["lang"] + R[n]["hand"]; tot[k][0] += R[n]["g_lineend"]; tot[k][1] += R[n]["m_lineend"]; tot[k][2] += R[n]["lines"]
out["lineend_g_m_lines_by_style_scribe"] = dict(tot)
# words per line and size by style
out["size_by_style_mine"] = {k: {"pages": len(v), "words": mean([R[n]["words"] for n in v]), "lines": mean([R[n]["lines"] for n in v]), "words_per_line": round(sum(R[n]["words"] for n in v) / sum(R[n]["lines"] for n in v), 1), "paras": mean([R[n]["paras"] for n in v])} for k, v in (("A", [n for n in mine if R[n]["lang"] == "A"]), ("B", [n for n in mine if R[n]["lang"] == "B"]))}
json.dump(out, open("results/relay_pass2_checks.json", "w"), indent=1)
print(json.dumps(out, indent=0)[:200])
