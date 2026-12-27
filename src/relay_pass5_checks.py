"""Relay pass 5 quick checks (folios 85 to 101). Leads only, not findings."""
import json, random, csv, sys
from collections import Counter, defaultdict
sys.path.insert(0, "src")
from loader import load
random.seed(15)
pages = load()
P = {p.name: p for p in pages}
mine = [l[3:].split(" |")[0].strip() for l in open("results/relay/pass_5_text.txt", encoding="utf-8") if l.startswith("== ")]
if "fRos" in P and "fRos" not in mine: mine.insert(6, "fRos")
K = ["cheol", "sheol", "saiin", "s", "qokeol", "okeol"]
E = ["qokeey", "qokeedy", "qokedy", "shedy", "okeey", "okedy", "chedy"]
A2 = ["aiin", "ar", "al", "okaiin", "qokaiin", "otaiin", "or"]
def pw(p): return [w for l in p.lines if l.kind[:1] == "P" for w in l.words]
def pc(a, b): return round(100 * a / b, 1) if b else None
def row(n):
    p = P[n]; w = pw(p); c = Counter(w); N = len(w)
    pl = [l for l in p.lines if l.kind[:1] == "P" and l.words]
    firsts = [l.words[0] for l in pl if l.starts_paragraph]
    return {"sheet": p.quire + str(p.bifolio), "sec": p.section, "lang": p.language, "hand": p.hand, "words": N,
            "lines": len(pl), "paras": len(firsts), "first_words": firsts,
            "e_any": pc(sum("e" in x for x in w), N), "eo": pc(sum("eo" in x for x in w), N), "ed": pc(sum("ed" in x for x in w), N),
            "m_end_words": pc(sum(x.endswith("m") for x in w), N), "m_end": sum(x.endswith("m") for x in w),
            "m_lineend": sum(l.words[-1].endswith("m") for l in pl), "g_lineend": sum(l.words[-1].endswith("g") for l in pl),
            "daiin": pc(c["daiin"], N), "six": pc(sum(c[k] for k in K), N), "famE": pc(sum(c[k] for k in E), N),
            "famA2": pc(sum(c[k] for k in A2), N), "alar_end": pc(sum(x.endswith(("al", "ar")) for x in w), N),
            "otok": pc(sum(x.startswith(("ot", "ok")) for x in w), N), "q": pc(sum(x.startswith("q") for x in w), N),
            "y_start": pc(sum(x.startswith("y") for x in w), N), "x": sum("x" in x for l in p.lines for x in l.words),
            "single": sum(len(x) == 1 for l in p.lines for x in l.words),
            "kinds": dict(Counter(l.kind for l in p.lines))}
R = {n: row(n) for n in mine if n in P}
out = {"pages": R}
# all-book comparison rows for plants and recipes
allrow = {p.name: row(p.name) for p in pages if p.section in ("herbal", "pharmaceutical")}
def grp(names, m):
    v = [allrow[n][m] for n in names if allrow[n]["words"] >= 30 and allrow[n][m] is not None]
    return [len(v), round(sum(v) / len(v), 1), min(v), max(v)] if v else None
H = [p for p in pages if p.section == "herbal"]
first = [p.name for p in H if p.language == "A" and int("".join(ch for ch in p.leaf if ch.isdigit())) <= 57]
late = [p.name for p in H if p.language == "A" and int("".join(ch for ch in p.leaf if ch.isdigit())) >= 87]
lateB = [p.name for p in H if p.language == "B" and int("".join(ch for ch in p.leaf if ch.isdigit())) >= 87]
earlyB = [p.name for p in H if p.language == "B" and int("".join(ch for ch in p.leaf if ch.isdigit())) <= 57]
rec = [p.name for p in pages if p.section == "pharmaceutical"]
out["groups"] = {g: {m: grp(ns, m) for m in ("six", "famE", "famA2", "e_any", "eo", "ed", "m_end_words", "daiin", "alar_end", "otok", "q")}
                 for g, ns in (("A_plants_first_run", first), ("A_plants_late_mine", late), ("B_plants_early", earlyB), ("B_plants_late_mine", lateB), ("recipe_open", rec))}
# m endings as share of lines
out["m_lines"] = {n: [R[n]["m_lineend"], R[n]["lines"], R[n]["m_end"]] for n in R}
# labels
idx = {r["word"]: int(r["times_in_open_pages"]) for r in csv.DictReader(open("data/words/word_index.csv", encoding="utf-8"))}
textwords = Counter(w for p in pages for w in pw(p))
def lab(kindtest, names):
    return [(n, l.kind, w) for n in names for l in P[n].lines if kindtest(l.kind) for w in l.words]
def prof(ws):
    N = len(ws)
    return {"n": N, "d_start": sum(w.startswith("d") for w in ws), "dal_dar": sum(("dal" in w or "dar" in w) for w in ws),
            "o_start": sum(w.startswith("o") for w in ws), "otok": sum(w.startswith(("ot", "ok")) for w in ws),
            "q_start": sum(w.startswith("q") for w in ws), "y_start": sum(w.startswith("y") for w in ws),
            "y_end": sum(w.endswith("y") for w in ws), "ain_end": sum(w.endswith(("ain", "aiin")) for w in ws),
            "x": sum("x" in w for w in ws), "once_in_open_book": sum(idx.get(w, 0) <= 1 for w in ws),
            "never_in_running_text": sum(textwords[w] == 0 for w in ws)}
recm = [n for n in mine if n in P and P[n].section == "pharmaceutical"]
Lc = [w for n, k, w in lab(lambda k: k == "Lc", recm)]
Lf = [w for n, k, w in lab(lambda k: k == "Lf", recm)]
Lc_first = [l.words[0] for n in recm for l in P[n].lines if l.kind == "Lc" and l.words]
ros = [w for n, k, w in lab(lambda k: k[:1] == "L", ["fRos"])] if "fRos" in P else []
rosring = [w for l in P["fRos"].lines if l.kind[:1] == "C" for w in l.words] if "fRos" in P else []
ring_other = [w for n in ("f85r2", "f86v4") for l in P[n].lines if l.kind[:1] == "C" for w in l.words]
block_other = [w for n in ("f85r2", "f86v4", "f86v3") for l in P[n].lines if l.kind[:1] == "P" for w in l.words]
alllab = [w for p in pages for l in p.lines if l.kind[:1] == "L" for w in l.words]
recpar = [w for n in recm for w in pw(P[n])]
out["labels"] = {"Lc_words": Lc, "Lc": prof(Lc), "Lf": prof(Lf), "fRos_labels": prof(ros), "fRos_rings": prof(rosring),
                 "rings_85r2_86v4": prof(ring_other), "blocks_85r2_86v4_86v3": prof(block_other),
                 "all_labels_open_book": prof(alllab), "recipe_paragraph_words_mine": prof(recpar)}
# shuffle: is Lc different from Lf on dal/dar, d start, o start? (3 tests)
pool = [(w, 1) for w in Lc] + [(w, 0) for w in Lf]
def stat(ws, f): return sum(f(w) for w in ws)
tests = {"dal_dar": lambda w: "dal" in w or "dar" in w, "d_start": lambda w: w.startswith("d"), "o_start": lambda w: w.startswith("o"),
         "ain_end": lambda w: w.endswith(("ain", "aiin"))}
sh = {}
for nm, f in tests.items():
    obs = stat(Lc, f); ge = le = 0; ws = [w for w, _ in pool]
    for _ in range(20000):
        random.shuffle(ws); s = stat(ws[:len(Lc)], f); ge += s >= obs; le += s <= obs
    sh[nm] = {"Lc": obs, "of": len(Lc), "Lf": stat(Lf, f), "of_Lf": len(Lf), "shuffles_as_high": ge / 20000, "shuffles_as_low": le / 20000}
out["Lc_vs_Lf_shuffle_4_tests"] = sh
# labels reused in own page paragraphs / anywhere
reuse = {}
for n in recm + ["fRos"]:
    if n not in P: continue
    ls = [w for l in P[n].lines if l.kind[:1] == "L" for w in l.words]; own = set(pw(P[n]) + [w for l in P[n].lines if l.kind[:1] == "C" for w in l.words])
    reuse[n] = {"labels": len(ls), "in_own_page_text": sum(w in own for w in ls), "repeated_within_page_labels": sum(c > 1 for c in Counter(ls).values())}
out["label_reuse"] = reuse
# label words shared between recipe pages and fRos, and label words that are also labels elsewhere
labpages = defaultdict(set)
for p in pages:
    for l in p.lines:
        if l.kind[:1] == "L":
            for w in l.words: labpages[w].add(p.name)
out["recipe_labels_also_labels_elsewhere"] = {w: sorted(labpages[w]) for w in set(Lc + Lf) if len(labpages[w]) > 1}
out["fRos_labels_also_labels_elsewhere"] = {w: sorted(labpages[w]) for w in set(ros) if len(labpages[w]) > 1}
# closing lines (lead 14)
cl = {}
for n in R:
    for l in P[n].lines:
        if l.kind in ("Pr", "Pc", "Pt"):
            cl[f"{n}.{l.number}.{l.kind}"] = [(w, idx.get(w)) for w in l.words]
out["closing_lines"] = cl
# x words and single signs on fold-out
out["x_words"] = {n: [w for l in P[n].lines for w in l.words if "x" in w] for n in R if R[n]["x"]}
out["pol_openers"] = {n: [w for w in R[n]["first_words"] if w.startswith("pol")] for n in R if any(w.startswith("pol") for w in R[n]["first_words"])}
out["first_word_first_sign"] = dict(Counter(w[0] for n in R for w in R[n]["first_words"]))
json.dump(out, open("results/relay_pass5_checks.json", "w", encoding="utf-8"), indent=1, ensure_ascii=True)
# short print
for n in R:
    r = R[n]
    print(n, r["sheet"], r["sec"][:4], r["lang"], r["hand"], "w", r["words"], "ln", r["lines"], "par", r["paras"], "e", r["e_any"], "eo", r["eo"], "ed", r["ed"],
          "m", r["m_end"], "mLE", r["m_lineend"], "six", r["six"], "famE", r["famE"], "famA2", r["famA2"], "daiin", r["daiin"], "alar", r["alar_end"], "otok", r["otok"], "q", r["q"], "x", r["x"], "sgl", r["single"])
for k in ("groups", "labels", "Lc_vs_Lf_shuffle_4_tests", "label_reuse", "recipe_labels_also_labels_elsewhere", "fRos_labels_also_labels_elsewhere", "closing_lines", "x_words", "pol_openers", "first_word_first_sign"):
    print(k, json.dumps(out[k], ensure_ascii=True))
