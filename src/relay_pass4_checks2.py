"""Relay pass 4, second set of quick counts. Run: python -I src/relay_pass4_checks2.py"""
import json, math, random, re, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import load
random.seed(44)
pages = load()
P = {p.name: p for p in pages}
bath = [p for p in pages if re.match(r"f(7[5-9]|8[0-4])[rv]", p.name)]
def pw(p): return [w for l in p.lines if l.kind[:1] == "P" for w in l.words if "?" not in w]
out = {}
allw = Counter(w for p in bath for w in pw(p))
def likeness(topn, half=None):
    top = [w for w, _ in allw.most_common(topn)]
    V = {}
    for p in bath:
        c = Counter(pw(p)); n = sum(c.values()); V[p.name] = [c[w] / n for w in top]
    def cos(a, b):
        d = sum(x * y for x, y in zip(a, b)); return d / math.sqrt(sum(x * x for x in a) * sum(y * y for y in b))
    return sorted(((round(cos(V[a.name], V[b.name]), 3), a.name, b.name) for i, a in enumerate(bath) for b in bath[i + 1:]), reverse=True)
for n in (30, 60, 150):
    pr = likeness(n)
    out[f"top8_pairs_top{n}"] = pr[:8]
    rank = {(a, b): i + 1 for i, (c, a, b) in enumerate(pr)}
    out[f"ranks_top{n}"] = {f"{a}-{b}": rank[(a, b)] for a, b in [("f78v", "f81r"), ("f77r", "f82r"), ("f77v", "f82v"), ("f77r", "f82v"), ("f77v", "f82r"), ("f77r", "f77v"), ("f82r", "f82v"), ("f79r", "f79v"), ("f76r", "f76v"), ("f76v", "f79r"), ("f76v", "f79v"), ("f75v", "f76r")]}
    out["n_pairs"] = len(pr)
# share of words with e; dal/dar words
for p in bath:
    ws = pw(p)
    out.setdefault("has_e", {})[p.name] = round(100 * sum("e" in w for w in ws) / len(ws), 1)
    out.setdefault("has_dal_dar", {})[p.name] = round(100 * sum(("dal" in w or "dar" in w) for w in ws) / len(ws), 1)
allp = [w for p in bath for w in pw(p)]
out["dal_dar_bath_paragraphs_pct"] = round(100 * sum(("dal" in w or "dar" in w) for w in allp) / len(allp), 1)
out["start_d_bath_paragraphs_pct"] = round(100 * sum(w.startswith("d") for w in allp) / len(allp), 1)
jar = "okshy saral dokal darol daldy dal shd dalkar qokal dly ory oty lchy dary dal daldy qoted rkal ykedy olkchy otoly".split()
out["jar_words_75v"] = {"n": len(jar), "dal_dar": sum(("dal" in w or "dar" in w) for w in jar), "start_d": sum(w.startswith("d") for w in jar), "start_o": sum(w.startswith("o") for w in jar)}
# labels: in own page's paragraphs against in another bathing page's paragraphs
lab = [(p.name, w) for p in bath for l in p.lines if l.kind[:1] == "L" for w in l.words if len(w) > 1 and "?" not in w]
sets = {p.name: set(pw(p)) for p in bath}
own = sum(w in sets[a] for a, w in lab)
oth = [sum(w in sets[b] for a, w in lab if a != b) / sum(1 for a, w in lab if a != b) for b in sets]
out["label_in_text"] = {"labels": len(lab), "in_own_page": own, "mean_share_in_another_bath_page": round(sum(oth) / len(oth), 3)}
# same for a control: random paragraph words of matching book-frequency? simple control: label word's book count
book = Counter(w for p in pages for w in p.words())
out["label_book_count_median"] = sorted(book[w] for a, w in lab)[len(lab) // 2]
# label words from bathing that occur as labels in zodiac / other sections
labs_all = Counter((p.section, w) for p in pages for l in p.lines if l.kind[:1] == "L" for w in l.words)
bl = {w for a, w in lab}
out["bath_label_also_label_elsewhere"] = sorted({(w, s) for (s, w) in labs_all if w in bl and s != "balneological"})
# paragraphs per page and mean lines per paragraph, by picture kind
KIND = {"f75r": "pool", "f75v": "pool", "f76r": "text", "f76v": "chain", "f77r": "singles", "f77v": "singles", "f78r": "pool", "f78v": "pool", "f79r": "chain", "f79v": "chain", "f81r": "pool", "f81v": "pool", "f82r": "mixed", "f82v": "mixed", "f84r": "pool", "f84v": "pool"}
out["para_lines"] = {}
for p in bath:
    runs = []; 
    for l in p.lines:
        if l.kind[:1] != "P": continue
        if l.starts_paragraph or not runs: runs.append(0)
        runs[-1] += 1
    out["para_lines"][p.name] = [KIND[p.name], runs]
# single-sign label columns anywhere in the book
out["single_sign_labels"] = {p.name: "".join(w for l in p.lines if l.kind[:1] == "L" for w in l.words if len(w) == 1) for p in pages if sum(1 for l in p.lines if l.kind[:1] == "L" for w in l.words if len(w) == 1) >= 3}
# pol-start paragraphs by page across the bathing pages; chance of 6 of 8
out["p_start_share_book_B"] = None
fw = [(p.name, p.language, l.words[0]) for p in pages for l in p.lines if l.kind[:1] == "P" and l.starts_paragraph and l.words]
out["pol_by_style"] = {s: [sum(w.startswith("pol") for a, t, w in fw if t == s), sum(1 for a, t, w in fw if t == s)] for s in ("A", "B", "")}
out["pol_words_anywhere_bath"] = [sum(w.startswith("pol") for w in allp), len(allp)]
json.dump(out, open(Path(__file__).resolve().parent.parent / "results/relay_pass4_checks2.json", "w"), indent=1)
for k, v in out.items(): print(k, json.dumps(v))
