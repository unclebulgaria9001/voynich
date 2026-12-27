"""Relay pass 3 quick checks (folios 57v to 73). Leads only, not findings."""
import json, random, csv, sys
from collections import Counter, defaultdict
sys.path.insert(0, "src")
from loader import load, glyphs
random.seed(15)
pages = load()
P = {p.name: p for p in pages}
order = [p.name for p in pages]
i0, i1 = order.index("f57v"), order.index("f73v")
mine = order[i0:i1 + 1]
idx = {r["word"]: r for r in csv.DictReader(open("data/words/word_index.csv", encoding="utf-8"))}
def T(w): return int(idx[w]["times_in_open_pages"]) if w in idx else None
K = ["cheol", "sheol", "saiin", "s", "qokeol", "okeol"]
E = ["qokeey", "qokeedy", "qokedy", "shedy", "okeey", "okedy", "chedy"]
A2 = ["aiin", "ar", "al", "okaiin", "qokaiin", "otaiin", "or"]
def wl(n, kinds=None):
    return [w for l in P[n].lines if (kinds is None or l.kind[:1] in kinds) for w in l.words if w]
def feats(w):
    c = Counter(w); N = max(len(w), 1)
    f = lambda k: round(100 * k / N, 1)
    return {"words": len(w), "e_any": f(sum("e" in x for x in w)), "eo": f(sum("eo" in x for x in w)), "ed": f(sum("ed" in x for x in w)),
            "m_end": f(sum(x.endswith("m") for x in w)), "daiin": f(c["daiin"]), "six": f(sum(c[k] for k in K)),
            "famE": f(sum(c[k] for k in E)), "famA2": f(sum(c[k] for k in A2)), "qok": f(sum(x.startswith("qok") for x in w)),
            "o_start": f(sum(x.startswith("o") for x in w)), "ot_ok": f(sum(x[:2] in ("ot", "ok") for x in w)),
            "al_ar_end": f(sum(x.endswith(("al", "ar")) for x in w)), "y_start": f(sum(x.startswith("y") for x in w))}
out = {"mine": mine}
out["page"] = {n: {"section": P[n].section, "lang": P[n].language, "hand": P[n].hand, "sheet": P[n].quire + str(P[n].bifolio), "leaf": P[n].leaf,
                   "kinds": dict(Counter(l.kind for l in P[n].lines)), "words_by_kind": dict(Counter({k: 0 for k in []})),
                   "all": feats(wl(n)), "para": feats(wl(n, "P")), "circle": feats(wl(n, "CR")), "label": feats(wl(n, "L"))} for n in mine}
for n in mine:
    d = defaultdict(list)
    for l in P[n].lines: d[l.kind].append(len([w for w in l.words if w]))
    out["page"][n]["words_by_kind"] = dict(d)
# pools
def pool(pred): return [w for p in pages if pred(p) for l in p.lines if l.kind[:1] == "P" for w in l.words if w]
pools = {"herbal_A": lambda p: p.section == "herbal" and p.language == "A", "herbal_B": lambda p: p.section == "herbal" and p.language == "B",
         "stars_not58": lambda p: p.section == "stars" and p.leaf != "f58" and not p.name.startswith("f58"), "balneo": lambda p: p.section == "balneological",
         "pharma": lambda p: p.section == "pharmaceutical", "f58": lambda p: p.name in ("f58r", "f58v"), "f66r": lambda p: p.name == "f66r",
         "f66v": lambda p: p.name == "f66v", "f65v": lambda p: p.name == "f65v", "f57r": lambda p: p.name == "f57r"}
PW = {k: pool(v) for k, v in pools.items()}
out["pool_feats"] = {k: feats(v) for k, v in PW.items()}
# circle + label text of my section as pools
out["pool_feats"]["mine_circle_text"] = feats([w for n in mine for w in wl(n, "CR")])
out["pool_feats"]["mine_labels"] = feats([w for n in mine for w in wl(n, "L")])
out["pool_feats"]["mine_paragraphs_wheel_pages"] = feats([w for n in mine if P[n].section in ("astronomical", "cosmological", "zodiac") for w in wl(n, "P")])
out["pool_feats"]["book_paragraphs"] = feats([w for p in pages for l in p.lines if l.kind[:1] == "P" for w in l.words if w])
out["pool_feats"]["book_labels"] = feats([w for p in pages for l in p.lines if l.kind[:1] == "L" for w in l.words if w])
# lead 3: where does f58 fall among length-matched random samples of each pool, per feature
def samp_range(src, n, feat, tries=400):
    v = sorted(feats(random.sample(src, n))[feat] for _ in range(tries)); return [v[int(.025 * tries)], v[tries // 2], v[int(.975 * tries)]]
n58 = len(PW["f58"])
out["lead3_f58_vs_samples"] = {ft: {"f58r": out["page"]["f58r"]["para"][ft], "f58v": out["page"]["f58v"]["para"][ft],
    **{k: samp_range(PW[k], min(350, len(PW[k])), ft) for k in ("herbal_A", "herbal_B", "stars_not58", "balneo", "pharma")}} for ft in ("ed", "e_any", "famE", "famA2", "qok", "m_end", "al_ar_end", "daiin", "ot_ok")}
# cosine on word counts, f58 vs pools, with pools sampled to equal size
def cos(a, b):
    ca, cb = Counter(a), Counter(b); num = sum(ca[k] * cb[k] for k in ca)
    return num / ((sum(v * v for v in ca.values()) ** .5) * (sum(v * v for v in cb.values()) ** .5))
out["lead3_cosine_f58_vs_equal_samples"] = {k: round(sum(cos(PW["f58"], random.sample(PW[k], n58)) for _ in range(200)) / 200, 3) for k in ("herbal_A", "herbal_B", "stars_not58", "balneo", "pharma")}
out["lead3_cosine_58r_58v"] = round(cos(wl("f58r", "P"), wl("f58v", "P")), 3)
# line-end m on f58
for n in ("f58r", "f58v", "f66r", "f66v", "f65v"):
    ends = [l.words[-1] for l in P[n].lines if l.kind[:1] == "P" and l.words]
    out["page"][n]["lineend_m"] = [sum(x.endswith("m") for x in ends), len(ends)]; out["page"][n]["lineend_g"] = [sum(x.endswith("g") for x in ends), len(ends)]
    out["page"][n]["paras"] = sum(1 for l in P[n].lines if l.starts_paragraph)
    out["page"][n]["para_first"] = [l.words[0] for l in P[n].lines if l.starts_paragraph and l.words]
# labels: lead 6 and 9
lab = [(n, l.kind, w) for n in mine for l in P[n].lines if l.kind[:1] == "L" for w in l.words if w]
out["labels_n_words"] = len(lab)
bykind = defaultdict(list)
for n, k, w in lab: bykind[P[n].section + "|" + k].append(w)
out["labels_by_section_kind"] = {k: {"n": len(v), "o_start": sum(x.startswith("o") for x in v), "ot_ok": sum(x[:2] in ("ot", "ok") for x in v), "y_start": sum(x.startswith("y") for x in v),
                                     "once_only": sum(T(x) == 1 for x in v), "single_sign": sum(len(glyphs(x)) == 1 for x in v)} for k, v in bykind.items()}
reuse = {}
for n in mine:
    lw = set(w for l in P[n].lines if l.kind[:1] == "L" for w in l.words if len(glyphs(w)) > 1)
    ow = Counter(w for l in P[n].lines if l.kind[:1] != "L" for w in l.words)
    if lw: reuse[n] = {"label_words": len(lw), "also_in_other_text_same_page": sorted(w for w in lw if ow[w])}
out["lead9_label_reuse_same_page"] = reuse
lc = Counter(w for n, k, w in lab if len(glyphs(w)) > 1)
where = defaultdict(set)
for n, k, w in lab: where[w].add(n)
out["labels_on_2plus_pages_of_section"] = {w: sorted(where[w]) for w, c in lc.items() if len(where[w]) > 1}
out["labels_repeated_same_page"] = {n: {w: c for w, c in Counter(w for l in P[n].lines if l.kind[:1] == "L" for w in l.words if len(glyphs(w)) > 1).items() if c > 1} for n in mine}
# zodiac label lines: words per figure label
out["zodiac_label_lines"] = {n: [len(l.words) for l in P[n].lines if l.kind == "Lz"] for n in mine if P[n].section == "zodiac"}
# f66r columns
p = P["f66r"]; L = [l for l in p.lines if l.kind[:1] == "L"]; words15 = [l.words[0] for l in L[:15] if l.words]
signs = [l.words[0] if l.words else "" for l in L[15:]]
firsts = [glyphs(l.words[0])[0] for l in p.lines if l.kind[:1] == "P" and l.words]
out["f66r"] = {"col_words": [(w, T(w)) for w in words15], "col_signs": signs, "n_signs_nonblank": sum(1 for s in signs if s), "n_para_lines": len(firsts), "line_first_signs": firsts,
               "sign_counts": dict(Counter(s for s in signs if s)), "col_words_in_page_text": [w for w in words15 if w in wl("f66r", "P")]}
ns = [s for s in signs if s]
out["f66r"]["match_first_sign_by_offset"] = {off: sum(1 for i, s in enumerate(ns) if 0 <= i + off < len(firsts) and glyphs(s)[0] == firsts[i + off]) for off in range(-3, 4)}
out["f66r"]["match_with_blanks_kept"] = {off: sum(1 for i, s in enumerate(signs) if s and 0 <= i + off < len(firsts) and glyphs(s)[0] == firsts[i + off]) for off in range(-3, 4)}
fc = Counter(firsts); out["f66r"]["chance_match_expected"] = round(sum(fc[glyphs(s)[0]] / len(firsts) for s in ns), 1)
# f57v sign ring
for l in P["f57v"].lines:
    if l.kind == "Cc": out.setdefault("f57v_rings", []).append({"words": len(l.words), "single_signs": sum(len(glyphs(w)) == 1 for w in l.words), "text": " ".join(l.words)[:160]})
# closing / short lines (lead 14) and non-tall paragraph starts (lead 15)
TALL = ("p", "t", "k", "f", "cph", "cth", "ckh", "cfh")
out["para_first_not_tall"] = [(n, l.kind, l.number, l.words[0]) for n in mine for l in P[n].lines if l.starts_paragraph and l.words and glyphs(l.words[0])[0] not in TALL]
out["para_count"] = sum(1 for n in mine for l in P[n].lines if l.starts_paragraph)
out["short_lines"] = {f"{n}.{l.number}.{l.kind}": [(w, T(w)) for w in l.words] for n in mine for l in P[n].lines if l.kind[:1] == "P" and l.kind not in ("P0", "Pb") or (l.kind == "P0" and len(l.words) <= 3 and n in mine)}
# first word of every ring text
out["ring_first_words"] = {f"{n}.{l.number}": [l.words[0], len(l.words)] for n in mine for l in P[n].lines if l.kind == "Cc" and l.words}
json.dump(out, open("results/relay_pass3_checks.json", "w"), indent=1)
for k in ("pool_feats", "lead3_f58_vs_samples", "lead3_cosine_f58_vs_equal_samples", "lead3_cosine_58r_58v", "labels_by_section_kind", "lead9_label_reuse_same_page", "labels_on_2plus_pages_of_section", "labels_repeated_same_page", "f66r", "f57v_rings", "para_first_not_tall", "para_count", "short_lines", "ring_first_words", "zodiac_label_lines"):
    print(k, json.dumps(out[k]))
for n in mine: print(n, {k: v for k, v in out["page"][n].items() if k not in ("all", "circle", "label", "para")}, "ALL", out["page"][n]["all"])
