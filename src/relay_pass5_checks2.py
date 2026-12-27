"""Relay pass 5 second quick checks. Leads only, not findings."""
import json, random, csv, sys
from collections import Counter
sys.path.insert(0, "src")
from loader import load
random.seed(15)
pages = load(); P = {p.name: p for p in pages}
def pw(p): return [w for l in p.lines if l.kind[:1] == "P" for w in l.words]
def leafno(p): return int("".join(ch for ch in p.leaf if ch.isdigit()))
idx = {r["word"]: int(r["times_in_open_pages"]) for r in csv.DictReader(open("data/words/word_index.csv", encoding="utf-8"))}
out = {}
H = [p for p in pages if p.section == "herbal" and len(pw(p)) >= 30]
def sh(p, f): w = pw(p); return round(100 * sum(f(x) for x in w) / len(w), 1)
first = [p for p in H if p.language == "A" and leafno(p) <= 57]; late = [p for p in H if p.language == "A" and leafno(p) >= 87]
rec = [p for p in pages if p.section == "pharmaceutical"]
for nm, f in (("eo", lambda x: "eo" in x), ("saiin_or_s", lambda x: x in ("saiin", "s")), ("six_eo_words_only", lambda x: x in ("cheol", "sheol", "qokeol", "okeol")),
              ("eo_not_in_six", lambda x: "eo" in x and x not in ("cheol", "sheol", "qokeol", "okeol")), ("daiin", lambda x: x == "daiin")):
    a = [sh(p, f) for p in first]; b = [sh(p, f) for p in late]; c = [sh(p, f) for p in rec]
    obs = sum(b) / len(b) - sum(a) / len(a); pool = a + b; ge = 0
    for _ in range(20000):
        random.shuffle(pool); ge += (sum(pool[:len(b)]) / len(b) - sum(pool[len(b):]) / len(a)) >= obs
    out[nm] = {"first_run_mean": round(sum(a) / len(a), 1), "first_run_max": max(a), "first_pages_at_or_over_late_min": sum(x >= min(b) for x in a),
               "late_mean": round(sum(b) / len(b), 1), "late_min": min(b), "recipe_mean": round(sum(c) / len(c), 1), "recipe_min": min(c), "page_shuffles_as_big": ge / 20000}
out["first_run_high_eo_pages"] = sorted([(p.name, sh(p, lambda x: "eo" in x), p.quire + str(p.bifolio), p.hand) for p in first], key=lambda t: -t[1])[:8]
# eo by scribe over all open pages
by = {}
for p in pages:
    w = pw(p)
    if len(w) < 30: continue
    by.setdefault((p.language, p.hand, p.section), []).append(sh(p, lambda x: "eo" in x))
out["eo_by_style_scribe_section"] = {"|".join(k): [len(v), round(sum(v) / len(v), 1), min(v), max(v)] for k, v in sorted(by.items())}
# Lc vs Lf rarity, length matched
recm = [p for p in rec]
Lc = [w for p in recm for l in p.lines if l.kind == "Lc" for w in l.words]; Lf = [w for p in recm for l in p.lines if l.kind == "Lf" for w in l.words]
obs = sum(idx.get(w, 0) <= 1 for w in Lc); pool = Lc + Lf; ge = 0
for _ in range(20000):
    random.shuffle(pool); ge += sum(idx.get(w, 0) <= 1 for w in pool[:len(Lc)]) >= obs
out["Lc_once_only"] = {"Lc": obs, "of": len(Lc), "Lf": sum(idx.get(w, 0) <= 1 for w in Lf), "of_Lf": len(Lf), "shuffles_as_high": ge / 20000,
                       "mean_len_Lc": round(sum(map(len, Lc)) / len(Lc), 2), "mean_len_Lf": round(sum(map(len, Lf)) / len(Lf), 2),
                       "Lf_once_by_len": {str(n): [sum(idx.get(w, 0) <= 1 for w in Lf if len(w) == n), sum(len(w) == n for w in Lf)] for n in range(2, 13)},
                       "Lc_once_by_len": {str(n): [sum(idx.get(w, 0) <= 1 for w in Lc if len(w) == n), sum(len(w) == n for w in Lc)] for n in range(2, 13)}}
mine = [l[3:].split(" |")[0].strip() for l in open("results/relay/pass_5_text.txt", encoding="utf-8") if l.startswith("== ")] + ["fRos"]
out["g_lineend"] = {n: sum(l.words[-1].endswith("g") for l in P[n].lines if l.kind[:1] == "P" and l.words) for n in mine}
out["nontall_para_starts"] = {n: [(l.number, l.kind, l.words[0]) for l in P[n].lines if l.starts_paragraph and l.words and l.words[0][0] not in "ptkf"] for n in mine}
out["nontall_para_starts"] = {k: v for k, v in out["nontall_para_starts"].items() if v}
out["single_sign_words"] = {n: [(l.number, l.kind, i, len(l.words), w) for l in P[n].lines for i, w in enumerate(l.words) if len(w) == 1] for n in ("f93r", "f101r", "f101v", "f86v6", "f85r1")}
out["fRos_line_kinds_in_order"] = [(l.number, l.kind, len(l.words)) for l in P["fRos"].lines if l.kind[:1] != "L"]
# m at line end by style, my pages
t = {"A": [0, 0], "B": [0, 0]}
for n in mine:
    p = P[n]
    for l in p.lines:
        if l.kind[:1] == "P" and l.words:
            for i, w in enumerate(l.words):
                if w.endswith("m"): t[p.language][0] += 1; t[p.language][1] += (i == len(l.words) - 1)
out["m_words_and_at_line_end_by_style"] = t
json.dump(out, open("results/relay_pass5_checks2.json", "w", encoding="utf-8"), indent=1)
for k, v in out.items(): print(k, json.dumps(v))
