"""Relay pass 2, second batch of quick checks. Leads only."""
import json, random, sys, math
from collections import defaultdict
sys.path.insert(0, "src")
from loader import load
random.seed(15)
P = {p.name: p for p in load()}
R = json.load(open("results/relay_pass2_checks.json"))
H = [n for n, p in P.items() if p.section == "herbal"]
def words(n): return [w for l in P[n].lines if l.kind[:1] == "P" for w in l.words]
def val(n, m):
    w = words(n); N = max(len(w), 1)
    if m == "m_end": return 100 * sum(x.endswith("m") for x in w) / N
    if m == "e_any": return 100 * sum("e" in x for x in w) / N
    if m == "eo": return 100 * sum("eo" in x for x in w) / N
    E = ["qokeey", "qokeedy", "qokedy", "shedy", "okeey", "okedy", "chedy"]; A2 = ["aiin", "ar", "al", "okaiin", "qokaiin", "otaiin", "or"]
    if m == "A2minusE": return 100 * (sum(x in A2 for x in w) - sum(x in E for x in w)) / N
out = {}
# 1. side of the sheet: sheets (style A scribe 1) with all four pages open
sh = defaultdict(dict)
for n in H:
    p = P[n]
    if p.language == "A" and p.hand == "1": sh[p.quire + str(p.bifolio)][n] = p
full = {k: v for k, v in sh.items() if len(v) == 4}
def num(lf): return int("".join(c for c in lf if c.isdigit()))
res = {}
for m in ("m_end", "e_any"):
    same_face, same_leaf, facing, rows = [], [], [], {}
    for k, v in full.items():
        leaves = sorted({p.leaf for p in v.values()}, key=num); a, b = leaves
        x = {s: val(s, m) for s in v}
        ar, av, br, bv = x[a + "r"], x[a + "v"], x[b + "r"], x[b + "v"]
        same_face += [abs(ar - bv), abs(av - br)]; same_leaf += [abs(ar - av), abs(br - bv)]; facing += [abs(ar - br), abs(av - bv)]
        rows[k] = [round(t, 1) for t in (ar, av, br, bv)]
    res[m] = {"sheets": len(full), "gap_same_side_of_sheet": round(sum(same_face) / len(same_face), 2), "gap_same_leaf": round(sum(same_leaf) / len(same_leaf), 2),
              "gap_other_pairing": round(sum(facing) / len(facing), 2), "rows_ar_av_br_bv": rows}
out["side_of_sheet_A1"] = res
# 2. style B scribe 2: do recto and verso of a leaf agree? shuffle pages across leaves
B2 = [n for n in H if P[n].language == "B" and P[n].hand == "2"]
for m in ("A2minusE", "e_any"):
    lv = defaultdict(list)
    for n in B2: lv[P[n].leaf].append(val(n, m))
    pairs = [v for v in lv.values() if len(v) == 2]
    obs = sum(abs(a - b) for a, b in pairs) / len(pairs); flat = [x for pr in pairs for x in pr]; c = 0; T = 50000
    for _ in range(T):
        random.shuffle(flat); c += sum(abs(flat[2 * i] - flat[2 * i + 1]) for i in range(len(pairs))) / len(pairs) <= obs
    out["B2_recto_verso_" + m] = {"leaves": len(pairs), "mean_gap": round(obs, 1), "share_of_shuffles_as_small": c / T,
                                  "leaf_means": {k: round(sum(v) / len(v), 1) for k, v in sorted(lv.items(), key=lambda t: num(t[0]))}}
# 3. layout by eye (pass 2 reader): plant at the right with the text in a column down the left
left_col = ["f29v", "f30r", "f30v", "f35r", "f35v", "f37r", "f37v", "f52v", "f53v", "f54v", "f56r", "f56v", "f40v"]
mine = list(R["rows_mine"])
a = sum(1 for n in mine if P[n].language == "A" and n in left_col); b = sum(1 for n in mine if P[n].language == "A") - a
c_ = sum(1 for n in mine if P[n].language == "B" and n in left_col); d = sum(1 for n in mine if P[n].language == "B") - c_
def hyper(a, b, c, d): return math.comb(a + b, a) * math.comb(c + d, c) / math.comb(a + b + c + d, a + c)
p0 = hyper(a, b, c_, d); tot = 0
for x in range(0, a + c_ + 1):
    y = a + c_ - x
    if x <= a + b and y <= c_ + d and y >= 0:
        pr = hyper(x, a + b - x, y, c_ + d - y)
        if pr <= p0 + 1e-12: tot += pr
out["layout_left_column"] = {"A_yes": a, "A_no": b, "B_yes": c_, "B_no": d, "fisher_two_sided": round(tot, 4)}
wl = {}
for g, pool in (("A_left_column", [n for n in mine if P[n].language == "A" and n in left_col]), ("A_other", [n for n in mine if P[n].language == "A" and n not in left_col]), ("B", [n for n in mine if P[n].language == "B"])):
    L = sum(R["rows_mine"][n]["lines"] for n in pool); W = sum(R["rows_mine"][n]["words"] for n in pool)
    wl[g] = {"pages": len(pool), "words_per_line": round(W / L, 1), "m_end_mean": round(sum(R["rows_mine"][n]["m_end"] for n in pool) / len(pool), 1)}
out["layout_words_per_line"] = wl
# 4. "eo" by scribe within style B (all open herbal)
eo = defaultdict(dict)
for n in H:
    if P[n].language == "B": eo["scribe" + P[n].hand][n] = round(val(n, "eo"), 1)
out["eo_styleB_by_scribe"] = eo
json.dump(out, open("results/relay_pass2_checks2.json", "w"), indent=1)
print(json.dumps(out))
