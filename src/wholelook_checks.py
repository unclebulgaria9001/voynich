"""Quick checks for WHOLE-LOOK.md. Leads only, no pass marks. Open pages only (loader.load()).
Run: python -I src/wholelook_checks.py   (writes results/wholelook_checks.json)"""
import sys, json, random, itertools
from pathlib import Path
from collections import Counter
sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import load
ROOT = Path(__file__).resolve().parent.parent
random.seed(7)
P = {p.name: p for p in load()}
W = {n: Counter(w for l in p.lines for w in l.words) for n, p in P.items()}
npages = Counter(w for c in W.values() for w in c)
out = {}
def rare(n, cap=10): return {w for w in W[n] if npages[w] <= cap and len(w) > 1}
def shared(a, b): return len(rare(a) & rare(b))
def rate(n, ws): 
    t = sum(W[n].values()); return round(100 * sum(W[n][w] for w in ws) / t, 1) if t else 0
def pct(pairs, pool_a, pool_b):
    base = [shared(a, b) for a in pool_a for b in pool_b if a != b]
    got = [shared(a, b) for a, b in pairs if a in W and b in W]
    return {"pairs": len(got), "mean": round(sum(got) / max(1, len(got)), 2),
            "base_mean": round(sum(base) / len(base), 2), "base_pairs": len(base), "got": got}
sec = lambda s, lang=None: [n for n, p in P.items() if p.section == s and (lang is None or p.language == lang)]
HA, HB, PH = sec("herbal", "A"), sec("herbal", "B"), sec("pharmaceutical")
# 1 look-alike pairs named by the outside catalogue (big plant ~ small fragment)
look = [("f4v","f101r"),("f10v","f89v1"),("f10v","f89v2"),("f13v","f100v"),("f24r","f89v1"),("f24r","f89v2"),
        ("f30r","f89r1"),("f30r","f89r2"),("f30v","f101r"),("f96v","f100r"),("f90v1","f100v"),("f90v2","f100v"),("f1v","f101v")]
out["lookalike_herbal_pharma"] = pct(look, HA, PH)
out["lookalike_big_big"] = {"f17v-f96v": shared("f17v","f96v"), "f39r-f95r2": shared("f39r","f95r2"), "f57r-f65r": shared("f57r","f65r"),
    "baseHA": pct([], HA, HA)["base_mean"], "baseHB": pct([], HB, HB)["base_mean"]}
# 2 drawn-feature groups in herbal A (from the picture descriptions), far-apart pages only
groups = {"red-white berries": ["f9r","f16r","f17v","f22r","f93v","f96v","f35v"],
          "scaly cone head": ["f11r","f11v","f13v","f38v","f54r","f93r"],
          "star or hand leaves": ["f7r","f16r","f25v","f23r","f93v","f96r","f2r"],
          "face in plant": ["f2v","f14v","f24r","f53r","f52r"],
          "two plants": ["f13v","f23r","f27r","f52r","f87v"]}
farbase = [shared(a, b) for a, b in itertools.combinations(HA, 2) if P[a].leaf != P[b].leaf]
out["feature_groups"] = {"base_mean_herbalA_other_leaf": round(sum(farbase)/len(farbase), 2)}
for g, ps in groups.items():
    v = [shared(a, b) for a, b in itertools.combinations([p for p in ps if p in W], 2)]
    out["feature_groups"][g] = round(sum(v)/len(v), 2)
# 3 second run of plants against first run and recipe pages
K = ["cheol", "sheol", "saiin", "s", "qokeol", "okeol"]
first = [n for n in HA if int(''.join(ch for ch in P[n].leaf if ch.isdigit()) or 0) < 60]
second = [n for n in HA if n not in first]
def pool(ns, ws): 
    t = sum(sum(W[n].values()) for n in ns); return round(100*sum(W[n][w] for n in ns for w in ws)/t, 2)
out["second_run"] = {"words": K, "first_run_A": [len(first), pool(first, K)], "second_run_A": [len(second), pool(second, K)], "recipe": [len(PH), pool(PH, K)],
                     "per_page_second": {n: rate(n, K) for n in second}, "first_run_pages_over_5pct": [n for n in first if rate(n, K) > 5]}
# 4 star pages and bathing pages: two flavours against the sheet
E = ["qokeey","qokeedy","qokedy","shedy","okeey","okedy","chedy"]; A2 = ["aiin","ar","al","okaiin","qokaiin","otaiin","or"]
out["stars_flavour"] = {n: [P[n].bifolio, P[n].hand, rate(n, E), rate(n, A2)] for n in sec("stars")}
out["bath_ol"] = {n: [P[n].bifolio, rate(n, ["ol","qol"]), rate(n, ["qokeedy","qokeey","qokaiin"])] for n in sec("balneological")}
out["herbalB_flavour"] = {n: [P[n].bifolio, P[n].hand, rate(n, E), rate(n, A2)] for n in HB}
# 5 paragraphs typed on each star page
out["star_paragraphs"] = {n: sum(1 for l in P[n].lines if l.starts_paragraph) for n in sec("stars")}
# 6 daiin share, plant pages
d = sorted(((rate(n, ["daiin"]), n) for n in HA + HB), reverse=True)
out["daiin_top"] = d[:6]
# 7 f58 against others: nearest sections by shared common words
def cos(a, b):
    ks = set(a) | set(b); num = sum(a[k]*b[k] for k in ks)
    return num / ((sum(v*v for v in a.values())**.5) * (sum(v*v for v in b.values())**.5))
def secvec(s, lang=None, skip=()):
    c = Counter()
    for n in sec(s, lang):
        if n not in skip: c.update(W[n])
    return c
f58 = W["f58r"] + W["f58v"]
out["f58_nearest"] = {k: round(cos(f58, v), 2) for k, v in {"herbal A": secvec("herbal","A"), "herbal B": secvec("herbal","B"), "recipe": secvec("pharmaceutical"),
    "stars B": secvec("stars","B"), "bathing": secvec("balneological"), "astro": secvec("astronomical"), "cosmo": secvec("cosmological"), "zodiac": secvec("zodiac")}.items()}
# 8 labels: first sign
lab = [w for p in P.values() for l in p.lines if l.kind[:1] == "L" for w in l.words]
txt = [w for p in P.values() for l in p.lines if l.kind[:1] == "P" for w in l.words]
out["label_first_o"] = [len(lab), round(100*sum(w[0] == "o" for w in lab)/len(lab), 1), round(100*sum(w[0] == "o" for w in txt)/len(txt), 1)]
(ROOT / "results/wholelook_checks.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
print(json.dumps(out, separators=(",", ":")))
