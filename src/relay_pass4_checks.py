"""Relay pass 4 (bathing pages, folios 75 to 84): quick counts. Leads only, no pass marks.
Run: python -I src/relay_pass4_checks.py   -> results/relay_pass4_checks.json
"""
import json, math, random, re, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import load

random.seed(4)
pages = load()
P = {p.name: p for p in pages}
bath = [p for p in pages if re.match(r"f(7[5-9]|8[0-4])[rv]", p.name)]
names = [p.name for p in bath]

def para_words(p):
    return [w for l in p.lines if l.kind[:1] == "P" for w in l.words if "?" not in w]
def label_words(p):
    return [w for l in p.lines if l.kind[:1] == "L" for w in l.words if "?" not in w]

book = Counter(w for p in pages for w in p.words())
bookpara = [w for p in pages for w in para_words(p)]

# picture kind per page, written down from the photographs BEFORE running the word counts
KIND = {"f75r": "pool", "f75v": "pool", "f76r": "text", "f76v": "chain", "f77r": "singles",
        "f77v": "singles", "f78r": "pool", "f78v": "pool", "f79r": "chain", "f79v": "chain",
        "f81r": "pool", "f81v": "pool", "f82r": "mixed", "f82v": "mixed", "f84r": "pool", "f84v": "pool"}

MEAS = {
 "ol_qol": lambda w: w in ("ol", "qol"),
 "has_ol": lambda w: "ol" in w,
 "start_ol": lambda w: w.startswith("ol"),
 "start_l": lambda w: w.startswith("l"),
 "has_ed": lambda w: "ed" in w,
 "has_eed": lambda w: "eed" in w,
 "end_al_ar": lambda w: w.endswith(("al", "ar")),
 "end_aiin": lambda w: w.endswith("aiin"),
 "end_ain": lambda w: w.endswith("ain") and not w.endswith("aiin"),
 "end_m": lambda w: w.endswith("m"),
 "end_g": lambda w: w.endswith("g"),
 "has_eo": lambda w: "eo" in w,
 "start_qok": lambda w: w.startswith("qok"),
 "start_qot": lambda w: w.startswith("qot"),
 "start_ot_ok": lambda w: w.startswith(("ot", "ok")),
 "start_y": lambda w: w.startswith("y"),
 "daiin": lambda w: w == "daiin",
 "six_words": lambda w: w in ("cheol", "sheol", "saiin", "s", "qokeol", "okeol"),
 "shedy_chedy": lambda w: w in ("shedy", "chedy"),
}
out = {"pages": {}}
for p in bath:
    ws = para_words(p)
    row = {"sheet": p.bifolio, "hand": p.hand, "style": p.language, "kind": KIND.get(p.name), "n_para_words": len(ws),
           "n_label_words": len(label_words(p)),
           "paragraphs": sum(1 for l in p.lines if l.kind[:1] == "P" and l.starts_paragraph),
           "para_lines": sum(1 for l in p.lines if l.kind[:1] == "P"),
           "label_lines": sum(1 for l in p.lines if l.kind[:1] == "L")}
    for k, f in MEAS.items():
        row[k] = round(100 * sum(1 for w in ws if f(w)) / max(1, len(ws)), 1)
    # same word twice running
    rep = sum(1 for l in p.lines if l.kind[:1] == "P" for a, b in zip(l.words, l.words[1:]) if a == b)
    row["repeat_pairs"] = rep
    out["pages"][p.name] = row

# ---- sheet against picture kind: whole-page likeness (cosine on the 60 commonest bathing words)
allw = Counter(w for p in bath for w in para_words(p))
top = [w for w, _ in allw.most_common(60)]
def vec(p):
    c = Counter(para_words(p)); n = sum(c.values())
    return [c[w] / n for w in top]
V = {p.name: vec(p) for p in bath}
def cos(a, b):
    d = sum(x * y for x, y in zip(a, b)); na = math.sqrt(sum(x * x for x in a)); nb = math.sqrt(sum(x * x for x in b))
    return d / (na * nb)
groups = {"same_leaf": [], "same_sheet_other_leaf": [], "same_kind_other_sheet": [], "other": []}
pairs = []
for i, a in enumerate(bath):
    for b in bath[i + 1:]:
        c = cos(V[a.name], V[b.name])
        if a.leaf == b.leaf: g = "same_leaf"
        elif a.bifolio == b.bifolio: g = "same_sheet_other_leaf"
        elif KIND[a.name] == KIND[b.name]: g = "same_kind_other_sheet"
        else: g = "other"
        groups[g].append(c); pairs.append((a.name, b.name, g, round(c, 3)))
out["likeness"] = {g: [len(v), round(sum(v) / len(v), 3) if v else None] for g, v in groups.items()}
# also same sheet split by same kind or not
ss = [(a, b, c) for a, b, g, c in pairs if g in ("same_leaf", "same_sheet_other_leaf")]
out["same_sheet_same_kind"] = [round(sum(c for a, b, c in ss if KIND[a] == KIND[b]) / max(1, sum(1 for a, b, c in ss if KIND[a] == KIND[b])), 3), sum(1 for a, b, c in ss if KIND[a] == KIND[b])]
out["same_sheet_diff_kind"] = [round(sum(c for a, b, c in ss if KIND[a] != KIND[b]) / max(1, sum(1 for a, b, c in ss if KIND[a] != KIND[b])), 3), sum(1 for a, b, c in ss if KIND[a] != KIND[b])]
out["pairs_same_sheet"] = [x for x in pairs if x[2] in ("same_leaf", "same_sheet_other_leaf")]

# shuffle: (1) shuffle sheet names over leaves, (2) shuffle kind over pages; statistic = mean likeness inside groups
leaves = sorted({p.leaf for p in bath})
leaf_sheet = {p.leaf: p.bifolio for p in bath}
def stat_sheet(ls):
    v = [cos(V[a.name], V[b.name]) for i, a in enumerate(bath) for b in bath[i + 1:] if a.leaf != b.leaf and ls[a.leaf] == ls[b.leaf]]
    return sum(v) / len(v) if v else 0
obs = stat_sheet(leaf_sheet); n = 20000; hit = 0
sheets = [leaf_sheet[l] for l in leaves]
for _ in range(n):
    s = sheets[:]; random.shuffle(s)
    if stat_sheet(dict(zip(leaves, s))) >= obs: hit += 1
out["shuffle_sheet_over_leaves"] = {"observed_mean_likeness_two_leaves_one_sheet": round(obs, 3), "tries": n, "as_high": hit}
def stat_kind(k):
    v = [cos(V[a.name], V[b.name]) for i, a in enumerate(bath) for b in bath[i + 1:] if a.leaf != b.leaf and k[a.name] == k[b.name]]
    return sum(v) / len(v)
obs = stat_kind(KIND); hit = 0; ks = [KIND[x] for x in names]
for _ in range(n):
    s = ks[:]; random.shuffle(s)
    if stat_kind(dict(zip(names, s))) >= obs: hit += 1
out["shuffle_kind_over_pages"] = {"observed_mean_likeness_same_kind_other_leaf": round(obs, 3), "tries": n, "as_high": hit}
# recto-verso of a leaf
def stat_leaf(order):
    m = dict(zip(names, order))
    v = [cos(V[m[a.name]], V[m[b.name]]) for i, a in enumerate(bath) for b in bath[i + 1:] if a.leaf == b.leaf]
    return sum(v) / len(v)
obs = stat_leaf(names); hit = 0
for _ in range(n):
    s = names[:]; random.shuffle(s)
    if stat_leaf(s) >= obs: hit += 1
out["shuffle_pages_same_leaf"] = {"observed": round(obs, 3), "tries": n, "as_high": hit}

# ---- labels
lab = [(p.name, l.kind, w) for p in bath for l in p.lines if l.kind[:1] == "L" for w in l.words]
real = [x for x in lab if len(x[2]) > 1 and "?" not in x[2]]
single = [x for x in lab if len(x[2]) == 1]
out["labels"] = {"label_words": len(real), "single_sign_labels": len(single),
   "start_o": sum(1 for x in real if x[2].startswith("o")), "start_ot_ok": sum(1 for x in real if x[2].startswith(("ot", "ok"))),
   "start_d": sum(1 for x in real if x[2].startswith("d")), "start_q": sum(1 for x in real if x[2].startswith("q")),
   "once_in_book": sum(1 for x in real if book[x[2]] == 1),
   "also_in_page_paragraphs": sum(1 for x in real if x[2] in set(para_words(P[x[0]]))),
   "para_start_o_pct_bath": round(100 * sum(1 for p in bath for w in para_words(p) if w.startswith("o")) / sum(len(para_words(p)) for p in bath), 1),
   "para_start_q_pct_bath": round(100 * sum(1 for p in bath for w in para_words(p) if w.startswith("q")) / sum(len(para_words(p)) for p in bath), 1),
   "para_once_pct_bath": round(100 * sum(1 for p in bath for w in para_words(p) if book[w] == 1) / sum(len(para_words(p)) for p in bath), 1)}
bykind = {}
for pg, k, w in real:
    d = bykind.setdefault(k, {"n": 0, "start_o": 0, "start_d": 0, "start_s": 0, "once": 0})
    d["n"] += 1; d["start_o"] += w.startswith("o"); d["start_d"] += w.startswith("d"); d["start_s"] += w.startswith("s"); d["once"] += book[w] == 1
out["labels_by_typed_kind"] = bykind
out["labels_by_page"] = {pg: [w for a, k, w in lab if a == pg] for pg in names if any(a == pg for a, k, w in lab)}
out["label_reused"] = {w: sorted({a for a, k, x in real if x == w}) for w in {x[2] for x in real} if sum(1 for a, k, x in real if x == w) > 1}
out["label_in_own_page_text"] = [(a, w) for a, k, w in real if w in set(para_words(P[a]))]

# ---- paragraph first words
fw = [(p.name, l.words[0]) for p in bath for l in p.lines if l.kind[:1] == "P" and l.starts_paragraph and l.words]
out["first_words"] = {n_: [w for a, w in fw if a == n_] for n_ in names}
allfw = [(p.name, p.section, l.words[0]) for p in pages for l in p.lines if l.kind[:1] == "P" and l.starts_paragraph and l.words]
out["first_word_pol"] = {"bath": [sum(1 for a, w in fw if w.startswith("pol")), len(fw)],
    "f79r": [sum(1 for a, w in fw if a == "f79r" and w.startswith("pol")), sum(1 for a, w in fw if a == "f79r")],
    "book": [sum(1 for a, s, w in allfw if w.startswith("pol")), len(allfw)],
    "by_section": {s: [sum(1 for a, t, w in allfw if t == s and w.startswith("pol")), sum(1 for a, t, w in allfw if t == s)] for s in sorted({t for a, t, w in allfw})}}
out["first_sign_of_paragraph_bath"] = dict(Counter(w[0] for a, w in fw).most_common())
# line-first signs in the bathing section vs rest of word starts
lf = Counter(l.words[0][0] for p in bath for l in p.lines if l.kind[:1] == "P" and l.words and not l.starts_paragraph)
out["line_first_sign_bath"] = dict(lf.most_common(12))
out["word_first_sign_bath_not_line_first"] = dict(Counter(w[0] for p in bath for l in p.lines if l.kind[:1] == "P" for w in l.words[1:]).most_common(12))
# line-last words ending m / g / y
ll = [l.words[-1] for p in bath for l in p.lines if l.kind[:1] == "P" and l.words]
other = [w for p in bath for l in p.lines if l.kind[:1] == "P" for w in l.words[:-1]]
out["line_end"] = {"lines": len(ll), "end_m": sum(w.endswith("m") for w in ll), "end_g": sum(w.endswith("g") for w in ll),
                   "other_words": len(other), "other_end_m": sum(w.endswith("m") for w in other), "other_end_g": sum(w.endswith("g") for w in other)}
# rare-sign codes and lone signs
out["x_sign"] = {p.name: sum(w.count("x") for w in p.words()) for p in bath if any("x" in w for w in p.words())}
json.dump(out, open(Path(__file__).resolve().parent.parent / "results/relay_pass4_checks.json", "w"), indent=1)
cols = ["sheet", "hand", "kind", "n_para_words", "paragraphs", "para_lines", "label_lines", "ol_qol", "has_ol", "start_l", "has_ed", "has_eed", "end_al_ar", "end_aiin", "end_ain", "end_m", "has_eo", "start_qok", "start_qot", "start_ot_ok", "start_y", "daiin", "six_words", "shedy_chedy", "repeat_pairs"]
print("page " + " ".join(cols))
for n_ in names: print(n_, *[out["pages"][n_][c] for c in cols])
for k in out:
    if k not in ("pages", "labels_by_page", "first_words"): print(k, json.dumps(out[k]))
print(json.dumps(out["labels_by_page"])); print(json.dumps(out["first_words"]))
