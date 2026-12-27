"""Relay pass 6 quick checks (starred text pages, folios 103 to 115). Leads only, not findings.
Star data below was entered by hand from the photographs (colour R = red, P = pale centre, H = unpainted;
place = (paragraph, line inside it); line 1 = the head of the paragraph). Lines for stars inside the long
blocks on 108v, 111r and 111v are approximate."""
import json, random, csv, sys, math
from collections import Counter
sys.path.insert(0, "src")
from loader import load
random.seed(16)
pages = [p for p in load() if p.section == "stars" and p.name[1:4].isdigit() and int(p.name[1:4]) >= 103]
allpages = load()
P = {p.name: p for p in pages}
idx = {r["word"]: int(r["times_in_open_pages"]) for r in csv.DictReader(open("data/words/word_index.csv", encoding="utf-8"))}
TALL = "tpkf"
def plines(p): return [l for l in p.lines if l.kind[:1] == "P"]
def paras(p):
    out = []
    for l in plines(p):
        if l.starts_paragraph or not out: out.append([])
        out[-1].append(l)
    return out
def pw(p): return [w for l in plines(p) for w in l.words]
def alt(first, n): return [("RP" if first == "R" else "PR")[i % 2] for i in range(n)]
def one(n, skip=()): return [(i, 1) for i in range(1, n + 1) if i not in skip]
S = {}
S["f103r"] = (list("RPPRPRPHRPHRPRPPRPP"), [(1,1),(2,1),(3,1),(3,2)] + [(i,1) for i in range(4,15)] + [(14,3),(15,1),(17,1),(18,1)])
S["f103v"] = (alt("R",14), [(i,1) for i in range(1,8)] + [(7,2)] + [(i,1) for i in range(8,14)])
S["f104r"] = (list("RPRRPRPRPRPRP"), one(13))
S["f104v"] = (alt("R",13), one(13))
S["f106r"] = (alt("R",15), one(15))
S["f106v"] = (alt("P",14), one(15, skip=(8,)))
S["f107r"] = (alt("R",15), [(1,1),(2,1),(3,1),(4,1),(4,4)] + [(i,1) for i in range(5,15)])
S["f107v"] = (alt("R",15), one(15))
S["f108r"] = (list("PPRPPPRPHRPRHPHR"), [(1,1),(2,1),(3,1),(3,3)] + [(i,1) for i in range(4,13)] + [(12,3),(13,1),(14,1)])
S["f108v"] = (list("RPRPRPRPPRPRPRPR"), [(i,1) for i in range(1,7)] + [(6,5),(6,8),(7,1),(7,5),(7,8),(7,11),(7,15),(7,18),(7,21),(7,23)])
S["f111r"] = (alt("R",17), [(1,1),(2,1),(2,3),(2,4),(2,7),(2,10),(2,12),(2,16),(2,18),(2,21),(2,23),(2,25),(3,1),(3,4),(4,1),(5,1),(6,1)])
S["f111v"] = (alt("R",19), [(1,1),(1,3),(1,6),(1,8),(1,11),(1,13),(1,16),(1,18),(1,21),(1,23),(2,1),(3,1),(4,1),(4,2),(5,1),(6,1),(6,4),(7,1),(8,1)])
S["f112r"] = (alt("R",12), [(1,1),(1,5)] + [(i,1) for i in range(2,12)])
S["f112v"] = (alt("R",13), one(13))
S["f113r"] = (alt("P",16), [(i,1) for i in range(1,9)] + [(i,1) for i in range(10,17)] + [(16,4)])
S["f113v"] = (alt("R",15), one(15))
S["f115r"] = (list("RHRPRRPRPRPRP"), one(13))
S["f115v"] = (alt("R",13), one(13))
LONG = ("f108v", "f111r", "f111v")
out = {"note": "hand-entered star data; all measures chosen after looking unless said; leads only"}

# A. page table
tab = {}
for p in pages:
    col, place = S[p.name]; assert len(col) == len(place), p.name
    pa = paras(p); L = plines(p)
    heads = {a for a, b in place if b == 1}
    tab[p.name] = {"quire": p.quire, "sheet": p.bifolio, "hand": p.hand, "style": p.language, "lines": len(L), "words": len(pw(p)),
                   "words_per_line": round(len(pw(p)) / len(L), 1), "typed_paragraphs": len(pa), "stars": len(col),
                   "lines_per_star": round(len(L) / len(col), 2), "stars_at_paragraph_heads": len(heads),
                   "stars_inside_paragraphs": sum(b > 1 for a, b in place), "paragraphs_with_no_star": [i for i in range(1, len(pa) + 1) if i not in heads],
                   "red": col.count("R"), "longest_paragraph_lines": max(len(x) for x in pa)}
out["A_page_table"] = tab
st = [t["stars"] for t in tab.values()]; pr = [t["typed_paragraphs"] for t in tab.values()]; ln = [t["lines"] for t in tab.values()]
def sd(v): m = sum(v) / len(v); return round(math.sqrt(sum((x - m) ** 2 for x in v) / len(v)), 2)
out["A_spread"] = {"stars_total": sum(st), "paragraphs_total": sum(pr), "stars_min_max_sd": [min(st), max(st), sd(st)], "paragraphs_min_max_sd": [min(pr), max(pr), sd(pr)],
                   "lines_min_max": [min(ln), max(ln)], "lines_per_star_all": round(sum(ln) / sum(st), 2),
                   "lines_per_star_three_long_pages": round(sum(tab[n]["lines"] for n in LONG) / sum(tab[n]["stars"] for n in LONG), 2),
                   "lines_per_star_other_15": round(sum(tab[n]["lines"] for n in tab if n not in LONG) / sum(tab[n]["stars"] for n in tab if n not in LONG), 2)}

# B. kind of star against its paragraph (head stars only). 3 tests, shuffle colours inside each page.
rows = []
for p in pages:
    col, place = S[p.name]; pa = paras(p)
    for c, (a, b) in zip(col, place):
        if b != 1: continue
        ws = [w for l in pa[a - 1] for w in l.words]
        rows.append((p.name, c == "R", len(ws), ws[0][0], ws[-1], len(pa[a - 1])))
def stat(rows, f):
    r = [f(x) for x in rows if x[1]]; o = [f(x) for x in rows if not x[1]]
    return sum(r) / len(r) - sum(o) / len(o)
tests = {"words_in_paragraph": lambda x: x[2], "first_sign_is_p": lambda x: x[3] == "p", "last_word_ends_y": lambda x: x[4].endswith("y")}
B = {"head_stars": len(rows), "red": sum(x[1] for x in rows)}
for nm, f in tests.items():
    obs = stat(rows, f); ge = 0
    for _ in range(5000):
        sh = []
        for n in P:
            rr = [x for x in rows if x[0] == n]; cs = [x[1] for x in rr]; random.shuffle(cs)
            sh += [(x[0], c) + x[2:] for x, c in zip(rr, cs)]
        ge += abs(stat(sh, f)) >= abs(obs)
    r = [f(x) for x in rows if x[1]]; o = [f(x) for x in rows if not x[1]]
    B[nm] = {"red_mean": round(sum(r) / len(r), 3), "other_mean": round(sum(o) / len(o), 3), "shuffles_as_big_of_5000": ge}
B["first_sign_by_colour"] = {"red": dict(Counter(x[3] for x in rows if x[1])), "other": dict(Counter(x[3] for x in rows if not x[1]))}
out["B_star_kind_three_tests"] = B

# C. stars inside paragraphs on the 15 ordinary pages: do they sit at lines that start with a tall sign?
C = {"starred_inner_lines": [], "inner_lines_tall": 0, "inner_lines_not_tall": 0, "starred_tall": 0, "starred_not_tall": 0}
for p in pages:
    if p.name in LONG: continue
    col, place = S[p.name]; pa = paras(p); inner = {(a, b) for a, b in place if b > 1}
    for i, par in enumerate(pa, 1):
        for j, l in enumerate(par, 1):
            if j == 1: continue
            t = l.words[0][0] in TALL
            C["inner_lines_tall" if t else "inner_lines_not_tall"] += 1
            if (i, j) in inner:
                C["starred_tall" if t else "starred_not_tall"] += 1; C["starred_inner_lines"].append([p.name, i, j, " ".join(l.words[:3])])
N = C["inner_lines_tall"] + C["inner_lines_not_tall"]; K = C["inner_lines_tall"]; n = C["starred_tall"] + C["starred_not_tall"]; k = C["starred_tall"]
C["chance_of_k_or_more_tall"] = round(sum(math.comb(K, i) * math.comb(N - K, n - i) for i in range(k, n + 1)) / math.comb(N, n), 6)
# long pages: tall-initial inner lines, for the record
C["long_pages_inner_tall_lines"] = {nm: [[i, j, l.words[0]] for i, par in enumerate(paras(P[nm]), 1) for j, l in enumerate(par, 1) if j > 1 and l.words[0][0] in TALL] for nm in LONG}
out["C_inner_stars_and_tall_lines"] = C

# D. words ending in m (leads 13, 39)
D = {}
tm = tl = 0
for p in pages:
    L = plines(p); m = [(i, j) for i, l in enumerate(L) for j, w in enumerate(l.words) if w.endswith("m")]
    fin = sum(1 for i, j in m if j == len(L[i].words) - 1); tm += len(m); tl += fin
    D[p.name] = {"m_words": len(m), "per_100_words": round(100 * len(m) / len(pw(p)), 1), "line_final": fin, "lines_ending_in_m_per_100": round(100 * fin / len(L), 1), "sheet": p.bifolio}
out["D_m_endings"] = {"pages": D, "all_m_words": tm, "line_final": tl, "lines_total": sum(ln)}

# E. lead 14: last lines of paragraphs
def once(ws): return [sum(idx.get(w, 1) == 1 for w in ws), len(ws)]
last_short, last_any, last2, ordinary = [], [], [], []
for p in pages:
    med = sorted(len(l.words) for l in plines(p))[len(plines(p)) // 2]
    for par in paras(p):
        for j, l in enumerate(par):
            if j == len(par) - 1 and len(par) > 1:
                last_any += l.words
                if len(l.words) <= med / 2: last_short += l.words
                last2 += l.words[-2:]
            else: ordinary += l.words
out["E_closing_lines_once_only"] = {"short_closing_lines(half_median_or_less)": once(last_short), "all_closing_lines": once(last_any), "last_two_words_of_paragraphs": once(last2), "other_lines": once(ordinary),
                                    "f108v_right_set_line": [[w, idx.get(w)] for l in plines(P["f108v"]) if l.kind != "P" and l.kind[:1] == "P" for w in l.words] or "kind not marked",
                                    "kinds_seen": dict(Counter(l.kind for p in pages for l in plines(p)))}

# F. leads 15, 20: paragraph first words
F = {"paragraphs": 0, "not_tall": [], "special_code_first_word": [], "first_sign": Counter()}
for p in pages:
    for i, par in enumerate(paras(p), 1):
        w = par[0].words[0]; F["paragraphs"] += 1; F["first_sign"][w[0] if w[0].isascii() else "code"] += 1
        if w[0] not in TALL: F["not_tall"].append([p.name, i, w])
        if not w.isascii(): F["special_code_first_word"].append([p.name, i, w.encode("unicode_escape").decode()])
F["first_sign"] = dict(F["first_sign"]); F["pol_openers"] = {p.name: sum(par[0].words[0].startswith("pol") for par in paras(p)) for p in pages}
F["pol_openers_total"] = sum(F["pol_openers"].values()); F["pol_words_not_opening"] = sum(w.startswith("pol") for p in pages for w in pw(p)) - F["pol_openers_total"]
out["F_paragraph_first_words"] = F

# G/H. per-page shares
E1 = ["qokeey","qokeedy","qokedy","shedy","okeey","okedy","chedy"]; A2 = ["aiin","ar","al","okaiin","qokaiin","otaiin","or"]; K6 = ["cheol","sheol","saiin","s","qokeol","okeol"]
meas = {"otok_start": lambda w: w[:2] in ("ot", "ok"), "q_start": lambda w: w[0] == "q", "y_start": lambda w: w[0] == "y", "e": lambda w: "e" in w, "eo": lambda w: "eo" in w, "ed": lambda w: "ed" in w,
        "al_ar_end": lambda w: w.endswith(("al", "ar")), "family_1": lambda w: w in E1, "family_2": lambda w: w in A2, "six_words": lambda w: w in K6, "ol_qol": lambda w: w in ("ol", "qol"),
        "daiin": lambda w: w == "daiin", "once_only": lambda w: idx.get(w, 1) == 1, "g_end": lambda w: w.endswith("g"), "x": lambda w: "x" in w, "single_sign": lambda w: len(w) == 1, "code": lambda w: not w.isascii()}
H = {p.name: {k: round(100 * sum(f(w) for w in pw(p)) / len(pw(p)), 1) for k, f in meas.items()} for p in pages}
out["H_shares_per_100_words"] = H
out["H_section_means"] = {k: round(sum(H[n][k] for n in H) / len(H), 1) for k in meas}
out["H_three_long_pages_vs_rest"] = {k: [round(sum(H[n][k] for n in LONG) / 3, 1), round(sum(H[n][k] for n in H if n not in LONG) / 15, 1)] for k in meas}
out["G_counts"] = {"g_line_ends": sum(l.words[-1].endswith("g") for p in pages for l in plines(p)), "x_words": [[p.name, w] for p in pages for w in pw(p) if "x" in w],
                   "code_words": [[p.name, w.encode("unicode_escape").decode()] for p in pages for w in pw(p) if not w.isascii()],
                   "y_first_of_inner_lines": [sum(l.words[0][0] == "y" for p in pages for par in paras(p) for l in par[1:]), sum(len(par) - 1 for p in pages for par in paras(p))],
                   "y_elsewhere": [sum(w[0] == "y" for p in pages for l in plines(p) for w in l.words[1:]), sum(len(l.words) - 1 for p in pages for l in plines(p))]}
# recto/verso and sheet-partner agreement on each measure, and whole-page likeness
names = list(P); top = [w for w, _ in Counter(w for p in pages for w in pw(p)).most_common(60)]
vec = {n: [Counter(pw(P[n]))[w] / len(pw(P[n])) for w in top] for n in names}
def cos(a, b): return sum(x * y for x, y in zip(a, b)) / math.sqrt(sum(x * x for x in a) * sum(y * y for y in b))
leaf = lambda n: n[1:4]
pair_kind = {}
for i, a in enumerate(names):
    for b in names[i + 1:]:
        k = "same leaf" if leaf(a) == leaf(b) else "same sheet, other leaf" if P[a].bifolio and P[a].bifolio == P[b].bifolio else "other"
        pair_kind.setdefault(k, []).append((round(cos(vec[a], vec[b]), 3), a, b))
out["L_likeness"] = {k: {"pairs": len(v), "mean": round(sum(x[0] for x in v) / len(v), 3)} for k, v in pair_kind.items()}
allp = sorted([x for v in pair_kind.values() for x in v], reverse=True)
out["L_likeness"]["top_8_pairs"] = allp[:8]; out["L_likeness"]["f108v_f111r"] = [x for x in allp if x[1:] == ("f108v", "f111r")], [i for i, x in enumerate(allp, 1) if x[1:] == ("f108v", "f111r")]
out["L_likeness"]["long_pages_among_themselves"] = [x for x in allp if x[1] in LONG and x[2] in LONG]
# shuffle leaf names: is same-leaf likeness high?
leaves = sorted({leaf(n) for n in names}); obs = out["L_likeness"]["same leaf"]["mean"]; ge = 0
for _ in range(5000):
    nn = names[:]; random.shuffle(nn); m = [cos(vec[nn[i]], vec[nn[i + 1]]) for i in range(0, 18, 2)]; ge += sum(m) / 9 >= obs
out["L_likeness"]["random_pairings_as_alike_as_same_leaf_of_5000"] = ge

# J. near-repeats. "near" = same word, or one differs from the other by one sign changed, added or dropped, or only in its last two signs.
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
def window_rate(seq, win=25):
    ex = nr = 0
    for i, w in enumerate(seq):
        prev = seq[max(0, i - win):i]; v = max((near(w, u) for u in prev), default=0)
        ex += v == 2; nr += v >= 1
    return ex, nr
J = {"definition": "exact = same word among the 25 words before; near = exact, or one sign different, or same but for the last two signs", "pages": {}}
te = tn = tw = 0; se = sn = 0
for p in pages:
    seq = pw(p); e, n_ = window_rate(seq); te += e; tn += n_; tw += len(seq)
    she = shn = 0
    for _ in range(40):
        s2 = seq[:]; random.shuffle(s2); a, b = window_rate(s2); she += a; shn += b
    se += she / 40; sn += shn / 40
    J["pages"][p.name] = {"exact_per_100": round(100 * e / len(seq), 1), "near_per_100": round(100 * n_ / len(seq), 1), "shuffled_exact": round(100 * she / 40 / len(seq), 1), "shuffled_near": round(100 * shn / 40 / len(seq), 1)}
J["all"] = {"words": tw, "exact_per_100": round(100 * te / tw, 1), "near_per_100": round(100 * tn / tw, 1), "shuffled_exact": round(100 * se / tw, 1), "shuffled_near": round(100 * sn / tw, 1)}
# pair rates between a line and the line above, by what lies between them
def pair_rate(la, lb):
    e = sum(near(a, b) == 2 for a in la for b in lb); n_ = sum(near(a, b) >= 1 for a in la for b in lb); return e, n_, len(la) * len(lb)
acc = {k: [0, 0, 0] for k in ("same line", "line above, same paragraph", "line above, across a paragraph break", "last line of a page and first of the next", "same page, 10 or more lines apart")}
def add(k, t):
    for i in range(3): acc[k][i] += t[i]
order = [p.name for p in pages]
for pi, p in enumerate(pages):
    L = plines(p)
    for i, l in enumerate(L):
        ws = l.words
        e = sum(near(ws[a], ws[b]) == 2 for a in range(len(ws)) for b in range(a)); n_ = sum(near(ws[a], ws[b]) >= 1 for a in range(len(ws)) for b in range(a))
        add("same line", (e, n_, len(ws) * (len(ws) - 1) // 2))
        if i: add("line above, across a paragraph break" if l.starts_paragraph else "line above, same paragraph", pair_rate(ws, L[i - 1].words))
        for j in range(0, i - 9, 7): add("same page, 10 or more lines apart", pair_rate(ws, L[j].words))
    if pi + 1 < len(pages) and int(leaf(pages[pi + 1].name)) - int(leaf(p.name)) <= 1 or (p.name == "f108v"):
        if pi + 1 < len(pages): add("last line of a page and first of the next", pair_rate(plines(pages[pi + 1])[0].words, L[-1].words))
J["pairs_of_words"] = {k: {"pairs": v[2], "exact_per_1000": round(1000 * v[0] / max(v[2], 1), 1), "near_per_1000": round(1000 * v[1] / max(v[2], 1), 1)} for k, v in acc.items()}
# shuffle check for the paragraph-break gap: move the break labels among adjacent-line pairs inside each page
adj = []
for p in pages:
    L = plines(p)
    for i in range(1, len(L)): adj.append((p.name, bool(L[i].starts_paragraph), pair_rate(L[i].words, L[i - 1].words)))
def gap(lab):
    a = [t for (n_, _, t), b in zip(adj, lab) if b]; c = [t for (n_, _, t), b in zip(adj, lab) if not b]
    return sum(t[1] for t in c) / sum(t[2] for t in c) - sum(t[1] for t in a) / sum(t[2] for t in a)
labs = [b for _, b, _ in adj]; obs = gap(labs); ge = 0
for _ in range(2000):
    sh = []
    for n_ in order:
        x = [b for (m, b, _) in adj if m == n_]; random.shuffle(x); sh += x
    ge += gap(sh) >= obs
J["break_gap_shuffles_as_big_of_2000"] = ge; J["adjacent_line_pairs"] = [len(adj), sum(labs)]
# doubled words (same word twice running) and where
dbl = [[p.name, w] for p in pages for l in plines(p) for a, w in enumerate(l.words[1:]) if w == l.words[a]]
J["same_word_twice_running_in_a_line"] = len(dbl); J["doubled_words_top"] = Counter(w for _, w in dbl).most_common(8)
J["same_word_ends_line_and_starts_next"] = [sum(L[i].words[0] == L[i - 1].words[-1] for p in pages for L in [plines(p)] for i in range(1, len(L))), sum(len(plines(p)) - 1 for p in pages)]
out["J_near_repeats"] = J

# K. do pages run on?
Kk = {}
for p in pages:
    L = plines(p); med = sorted(len(l.words) for l in L)[len(L) // 2]
    Kk[p.name] = {"first_word": L[0].words[0].encode("unicode_escape").decode(), "first_is_tall_or_code": L[0].words[0][0] in TALL or not L[0].words[0][0].isascii(), "last_line_words": len(L[-1].words), "median_line_words": med, "first_line_starts_paragraph": bool(L[0].starts_paragraph)}
out["K_page_starts_and_ends"] = Kk
# closing lines of paragraphs: how short
cl = [len(par[-1].words) / max(1, sorted(len(l.words) for l in plines(p))[len(plines(p)) // 2]) for p in pages for par in paras(p) if len(par) > 1]
out["K_closing_line_length_over_median"] = {"paragraphs": len(cl), "under_0.8": sum(x < 0.8 for x in cl), "0.8_or_more": sum(x >= 0.8 for x in cl)}
# book-wide comparison numbers for a few shares
bw = [w for p in allpages for l in p.lines if l.kind[:1] == "P" for w in l.words]
out["book_paragraph_shares"] = {k: round(100 * sum(meas[k](w) for w in bw) / len(bw), 1) for k in ("otok_start", "eo", "ed", "e", "al_ar_end", "y_start", "six_words", "family_1", "family_2")}
json.dump(out, open("results/relay_pass6_checks.json", "w", encoding="utf-8"), indent=1, ensure_ascii=True, default=str)
print("ok", len(pages), sum(st))
