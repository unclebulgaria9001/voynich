"""Relay pass 1 quick checks (folios 1r to 25r). Leads only, not findings."""
import json, random, math, csv, sys
from collections import Counter
sys.path.insert(0, "src")
from loader import load, glyphs
random.seed(15)
pages = load()
P = {p.name: p for p in pages}
names = [l.split("_",1)[1].replace(".jpg","") for l in open("results/relay/pass_1_files.txt").read().split() if l[0:3].isdigit() and int(l[:3])>=2]
mine = ["f"+n for n in names if "f"+n in P]
out = {"pages": mine}
def words(n, kinds=("P",)): return [w for l in P[n].lines if l.kind[:1] in kinds for w in l.words]
K = ["cheol","sheol","saiin","s","qokeol","okeol"]
rows = {}
for n in mine:
    w = words(n); c = Counter(w); N = len(w)
    rows[n] = {"hand": P[n].hand, "lang": P[n].language, "bifolio": getattr(P[n],"bifolio",None), "words": N,
        "paras": sum(1 for l in P[n].lines if l.starts_paragraph), "lines": sum(1 for l in P[n].lines if l.kind[:1]=="P"),
        "six": round(100*sum(c[k] for k in K)/N,1), "daiin": round(100*c["daiin"]/N,1),
        "m_end": round(100*sum(x.endswith("m") for x in w)/N,1), "qo": round(100*sum(x.startswith("qo") for x in w)/N,1),
        "e_any": round(100*sum("e" in x for x in w)/N,1), "ol_any": round(100*sum(x.endswith("ol") for x in w)/N,1),
        "cth_ckh": round(100*sum(("cth" in x or "ckh" in x) for x in w)/N,1)}
out["rows"] = rows
# paragraph first glyph
pf = Counter(); allpf = Counter()
for p in pages:
    if p.section!="herbal": continue
    for l in p.lines:
        if l.starts_paragraph and l.words:
            g = glyphs(l.words[0])[0]
            allpf[g]+=1
            if p.name in mine: pf[g]+=1
out["para_first_glyph_mine"] = dict(pf.most_common()); out["para_first_glyph_all_herbal"] = dict(allpf.most_common())
exc = [(p, l.words[0]) for p in mine for l in P[p].lines if l.starts_paragraph and l.words and glyphs(l.words[0])[0] not in ("p","t","k","f","cph","cth","ckh","cfh")]
out["para_first_not_tall"] = exc
# line position effects
first=Counter(); mid=Counter(); last_m=[0,0]; mid_m=[0,0]; last_g=[0,0]
for n in mine:
    for l in P[n].lines:
        if l.kind!="P0" or len(l.words)<3: continue
        first[glyphs(l.words[0])[0]]+=1
        for w in l.words[1:-1]:
            mid[glyphs(w)[0]]+=1; mid_m[1]+=1; mid_m[0]+=w.endswith("m")
        last_m[1]+=1; last_m[0]+=l.words[-1].endswith("m"); last_g[1]+=1; last_g[0]+=l.words[-1].endswith("g")
fn=sum(first.values()); mn=sum(mid.values())
out["line_first_glyph_pct"] = {g: [round(100*first[g]/fn,1), round(100*mid[g]/mn,1)] for g,_ in first.most_common(8)}
out["m_final"] = {"line_last": last_m, "mid": mid_m, "g_line_last": last_g}
# title / label words
idx = {r["word"]: r for r in csv.DictReader(open("data/words/word_index.csv", encoding="utf-8"))}
tl = {}
for n in mine:
    for l in P[n].lines:
        if l.kind in ("Pt","Pc") or l.kind[:1]=="L":
            tl[f"{n}.{l.number}.{l.kind}"] = [(w, int(idx[w]["times_in_open_pages"]) if w in idx else None, (idx[w]["pages_with_counts"][:60] if w in idx else "")) for w in l.words]
out["titles_labels"] = tl
# share of once-only words: title lines vs ordinary last lines of paragraphs
def once(ws): 
    ws=[w for w in ws if w in idx]; return [sum(int(idx[w]["times_in_open_pages"])==1 for w in ws), len(ws)]
tw=[w for n in mine for l in P[n].lines if l.kind in ("Pt","Pc") for w in l.words]
ow=[w for n in mine for l in P[n].lines if l.kind=="P0" for w in l.words]
out["once_only"] = {"title_lines": once(tw), "ordinary": once(ow)}
# same-leaf similarity
V = {n: Counter(words(n)) for n in mine}
def cos(a,b):
    d=sum(a[k]*b[k] for k in a if k in b); return d/math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in b.values()))
def leaf(n): return n[:-1]
def num(n): return int(n[1:-1])
pairs={"same_leaf":[], "facing":[], "other":[]}
for i,a in enumerate(mine):
    for b in mine[i+1:]:
        if a=="f1r" or b=="f1r": continue
        c=cos(V[a],V[b])
        if leaf(a)==leaf(b): pairs["same_leaf"].append(c)
        elif a.endswith("v") and b.endswith("r") and num(b)==num(a)+1: pairs["facing"].append(c)
        else: pairs["other"].append(c)
out["similarity"] = {k:[len(v), round(sum(v)/len(v),3)] for k,v in pairs.items()}
# shuffle: how often does a random set of the same size from all pairs beat same-leaf mean
allc = pairs["same_leaf"]+pairs["facing"]+pairs["other"]; obs=sum(pairs["same_leaf"])/len(pairs["same_leaf"]); k=len(pairs["same_leaf"])
out["similarity"]["perm_p_same_leaf"] = sum(sum(random.sample(allc,k))/k>=obs for _ in range(20000))/20000
obsf=sum(pairs["facing"])/len(pairs["facing"]); kf=len(pairs["facing"])
out["similarity"]["perm_p_facing"] = sum(sum(random.sample(allc,kf))/kf>=obsf for _ in range(20000))/20000
# feature-level recto/verso agreement
def corr(xs,ys):
    mx=sum(xs)/len(xs); my=sum(ys)/len(ys)
    return round(sum((x-mx)*(y-my) for x,y in zip(xs,ys))/math.sqrt(sum((x-mx)**2 for x in xs)*sum((y-my)**2 for y in ys)),2)
lv=[(n, n[:-1]+"v") for n in mine if n.endswith("r") and n[:-1]+"v" in mine and n!="f1r"]
fc=[(n[:-1]+"v", "f%dr"%(num(n)+1)) for n in mine if n.endswith("r") and "f%dr"%(num(n)+1) in mine and n[:-1]+"v" in mine]
out["feature_corr"] = {f: {"recto_verso": corr([rows[a][f] for a,b in lv],[rows[b][f] for a,b in lv]), "facing": corr([rows[a][f] for a,b in fc],[rows[b][f] for a,b in fc]), "n":[len(lv),len(fc)]} for f in ["m_end","qo","e_any","ol_any","cth_ckh","daiin","six"]}
json.dump(out, open("results/relay_pass1_checks.json","w"), indent=1)
for n in mine: print(n, rows[n])
for k in ["para_first_glyph_mine","para_first_glyph_all_herbal","para_first_not_tall","line_first_glyph_pct","m_final","titles_labels","once_only","similarity","feature_corr"]: print(k, out[k])
