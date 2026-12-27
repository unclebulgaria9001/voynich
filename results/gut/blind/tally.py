"""Round 16 part one (blind gut read): score the models' breaks against the true boundaries.

Run: python -I tally.py   (reads the key, the brief, the loader's open pages and bifolios.tsv; writes tally.json)
Plain counts only. Fixed seed. Open pages only (loader.load()).
"""
import json, random, re, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
GUT = HERE.parent
VOY = Path("C:/projects/voynich")
sys.path.insert(0, str(VOY / "src"))
from loader import load  # open pages only

N = 171
POS = list(range(1, N))  # break at n = between page n and n+1

# ---- the models' breaks, read by hand from gut_<MODEL>.md (section 1) ----
BREAKS = {
    "FABLE52": [104, 153, 86, 127, 79, 120, 141, 147, 40, 124, 60, 68, 50, 54, 42],
    # Fable 5: its 15 numbered breaks (item 4 = both sides of page 80; item 6 = the A/B flip
    # blocks, which add 42, 50, 60, 68, 74, 76, 78)
    "FABLE5": [104, 40, 84, 79, 80, 86, 82, 121, 123, 127, 153, 141, 54, 147, 1,
               42, 50, 60, 68, 74, 76, 78],
    "OPUS55": [104, 153, 127, 80, 87, 79, 40, 60, 42, 50, 54, 120, 141, 147, 82],
    "OPUS45": [40, 79, 84, 102, 122, 127, 147, 4],
    "OPUS41": [104, 40, 153, 80, 121, 127, 86, 141, 147, 60, 50, 54, 42, 68, 74],
    "SONNET55": [104, 86, 153, 127, 79, 82, 50, 54, 60, 68, 40, 42, 4, 6, 141, 147, 123],
    # Sonnet 4.6 item 10 "between 86 and 93 (internal)" counted as 86
    "SONNET46": [79, 40, 84, 54, 104, 80, 83, 127, 139, 86],
    "HAIKU55": [79, 80, 84, 85, 90, 118, 122, 130, 152, 165],
    "HAIKU45": [40, 79, 62, 10, 82, 130, 50],
}
MISFITS = {
    "FABLE52": [80, 85, 123, 152, 83, 66, 107, 5, 44, 75],
    "FABLE5": [80, 83, 85, 97, 123, 88, 44, 1, 105, 164],
    "OPUS55": [80, 85, 83, 41, 42, 79, 97, 123, 153, 106, 107],
    "OPUS45": [80, 85, 123, 83, 87, 3, 153, 130],
    "OPUS41": [80, 83, 85, 97, 41, 42, 44, 91, 123, 106, 107, 77],
    "SONNET55": [80, 85, 83, 97, 140, 88, 89, 90, 91, 56, 58, 123, 153, 41, 42],
    "SONNET46": [80, 83, 85, 87, 93, 97, 123, 153, 66, 88],
    "HAIKU55": [80, 85, 123, 153, 2, 11, 37, 41, 102, 150],
    "HAIKU45": [80, 83, 84, 85, 41, 50, 128, 1],  # its "pages 160-171" range left out
}

key = json.loads((GUT / "gut_key.json").read_text(encoding="utf-8"))
key = {e["n"]: e for e in key}
pages = load()
assert len(pages) == N
for i, p in enumerate(pages, 1):
    assert p.name == key[i]["page"], (i, p.name, key[i]["page"])

BROAD = {"herbal": "plants", "astronomical": "sky and wheels", "cosmological": "sky and wheels",
         "zodiac": "sky and wheels", "balneological": "bathing", "pharmaceutical": "recipes",
         "stars": "starred text"}
def broad(i):
    p = pages[i - 1]
    if p.leaf == "f85-86":
        return "fold-out"
    s = key[i]["section"]
    if s == "text only":
        return {"f1r": "plants", "f66r": "plants", "f76r": "bathing"}.get(p.name, s)
    return BROAD[s]

attr = {
    "section": [broad(i) for i in range(1, N + 1)],
    "language": [key[i]["language"] or "none" for i in range(1, N + 1)],
    "scribe": [pages[i - 1].hand or "none" for i in range(1, N + 1)],
    "gathering": [pages[i - 1].quire for i in range(1, N + 1)],
}
true = {k: [n for n in POS if v[n - 1] != v[n]] for k, v in attr.items()}

# direct A<->B swaps (both pages marked)
lang = attr["language"]
true_ab = [n for n in POS if lang[n - 1] in "AB" and lang[n] in "AB" and lang[n - 1] != lang[n]
           and lang[n - 1] != "none" and lang[n] != "none"]

# gaps: leaves skipped between neighbouring open pages
status = {}
for row in (VOY / "data/structure/bifolios.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    c = row.split("\t")
    status[c[0]] = c[7]
def leafnum(l):
    return int(re.match(r"f(\d+)", l).group(1)), int(re.findall(r"\d+", l)[-1])
gaps, gapinfo = [], {}
for n in POS:
    a, b = pages[n - 1].leaf, pages[n].leaf
    if a == b:
        continue
    lo, hi = leafnum(a)[1], leafnum(b)[0]
    skipped = [f"f{x}" for x in range(lo + 1, hi)]
    if skipped:
        gaps.append(n)
        gapinfo[n] = {f: status.get(f, "?") for f in skipped}
true["gap"] = gaps
true["gap (held back only)"] = [n for n in gaps if any(v == "held back" for v in gapinfo[n].values())]

# layout: mean words per line per page, from the brief the models saw
brief = (GUT / "gut_brief.txt").read_text(encoding="utf-8")
blocks = re.split(r"^== page (\d+) ==$", brief, flags=re.M)
wpl, nlines = {}, {}
for j in range(1, len(blocks), 2):
    n = int(blocks[j]); ls = [l for l in blocks[j + 1].splitlines() if l.strip()]
    nlines[n] = len(ls); wpl[n] = sum(len(l.split()) for l in ls) / max(1, len(ls))
jump = {n: abs(wpl[n + 1] - wpl[n]) for n in POS}

def within(bs, ts, d=1):
    return sum(1 for b in bs if any(abs(b - t) <= d for t in ts))

KINDS = ["section", "language", "scribe", "gathering", "gap", "gap (held back only)"]
rng = random.Random(20261227)
DRAWS = 10000
out = {"true": {k: true[k] for k in KINDS}, "true_AB_swaps": true_ab, "gapinfo": gapinfo,
       "models": {}, "panel": {}}
draws = {m: [sorted(rng.sample(POS, len(set(b)))) for _ in range(DRAWS)] for m, b in BREAKS.items()}

for m, bs in BREAKS.items():
    bs = sorted(set(bs)); r = {"n_breaks": len(bs)}
    for k in KINDS:
        ex = len(set(bs) & set(true[k])); w1 = within(bs, true[k])
        ge_ex = sum(1 for d in draws[m] if len(set(d) & set(true[k])) >= ex) / DRAWS
        ge_w1 = sum(1 for d in draws[m] if within(d, true[k]) >= w1) / DRAWS
        r[k] = {"exact": ex, "within1": w1, "chance_share_as_good_exact": ge_ex,
                "chance_share_as_good_within1": ge_w1,
                "chance_mean_within1": round(sum(within(d, true[k]) for d in draws[m]) / DRAWS, 2)}
    r["layout_mean_jump_at_breaks"] = round(sum(jump[b] for b in bs) / len(bs), 3)
    out["models"][m] = r

# panel: all models together
for k in KINDS:
    ex = sum(len(set(b) & set(true[k])) for b in BREAKS.values())
    w1 = sum(within(sorted(set(b)), true[k]) for b in BREAKS.values())
    tot_ex = [sum(len(set(draws[m][i]) & set(true[k])) for m in BREAKS) for i in range(DRAWS)]
    tot_w1 = [sum(within(draws[m][i], true[k]) for m in BREAKS) for i in range(DRAWS)]
    out["panel"][k] = {"breaks": sum(len(set(b)) for b in BREAKS.values()), "exact": ex, "within1": w1,
                       "chance_mean_exact": round(sum(tot_ex) / DRAWS, 1),
                       "chance_mean_within1": round(sum(tot_w1) / DRAWS, 1),
                       "chance_share_as_good_exact": sum(t >= ex for t in tot_ex) / DRAWS,
                       "chance_share_as_good_within1": sum(t >= w1 for t in tot_w1) / DRAWS}
out["panel"]["layout"] = {"mean_jump_all_positions": round(sum(jump.values()) / len(jump), 3),
                          "mean_jump_at_panel_breaks": round(sum(jump[b] for bs in BREAKS.values() for b in set(bs)) /
                                                             sum(len(set(b)) for b in BREAKS.values()), 3)}
lay_null = []
for i in range(DRAWS):
    tot = [jump[b] for m in BREAKS for b in draws[m][i]]
    lay_null.append(sum(tot) / len(tot))
out["panel"]["layout"]["chance_share_as_high"] = sum(x >= out["panel"]["layout"]["mean_jump_at_panel_breaks"]
                                                     for x in lay_null) / DRAWS

# recall: true boundaries found by >= 5 of 9 models (exactly / within 1)
votes_ex = Counter(b for bs in BREAKS.values() for b in set(bs))
def votes_w1(t):
    return sum(1 for bs in BREAKS.values() if any(abs(b - t) <= 1 for b in bs))
out["recall"] = {}
for k in KINDS:
    out["recall"][k] = {"n_true": len(true[k]),
                        "found_by_5_exact": [t for t in true[k] if votes_ex[t] >= 5],
                        "found_by_5_within1": [t for t in true[k] if votes_w1(t) >= 5],
                        "votes": {t: [votes_ex[t], votes_w1(t)] for t in true[k]}}
# every position with any exact vote, and what is true there
tab = []
for n in sorted(votes_ex, key=lambda x: (-votes_ex[x], x)):
    tab.append({"pos": n, "between": f"{key[n]['page']} | {key[n+1]['page']}", "votes": votes_ex[n],
                "kinds": [k for k in KINDS[:5] if n in true[k]],
                "layout_jump": round(jump[n], 2)})
out["break_votes"] = tab
# section changes and A/B swaps with few votes
out["true_table"] = [{"pos": n, "between": f"{key[n]['page']} | {key[n+1]['page']}",
                      "kinds": [k for k in KINDS[:5] if n in true[k]], "votes_exact": votes_ex[n],
                      "votes_within1": votes_w1(n)}
                     for n in POS if any(n in true[k] for k in KINDS[:5])]
# misfits
mc = Counter(p for v in MISFITS.values() for p in set(v))
out["misfits"] = [{"n": n, "page": key[n]["page"], "section": key[n]["section"], "votes": c,
                   "by": [m for m, v in MISFITS.items() if n in v], "lines": nlines[n],
                   "words_per_line": round(wpl[n], 1)} for n, c in mc.most_common()]
# overlap between kinds of true boundary
out["overlap"] = {f"{a}&{b}": len(set(true[a]) & set(true[b])) for i, a in enumerate(KINDS[:5])
                  for b in KINDS[i + 1:5]}
(HERE / "tally.json").write_text(json.dumps(out, indent=1), encoding="utf-8")

# short printout
print("TRUE:", {k: true[k] for k in KINDS}); print("A/B swaps:", true_ab)
print("overlap:", out["overlap"])
for m, r in out["models"].items():
    print(m, r["n_breaks"], {k: (r[k]["exact"], r[k]["within1"], r[k]["chance_mean_within1"],
                                 r[k]["chance_share_as_good_within1"]) for k in KINDS}, r["layout_mean_jump_at_breaks"])
print("PANEL", json.dumps(out["panel"], indent=0))
print("RECALL", {k: (v["n_true"], v["found_by_5_exact"], v["found_by_5_within1"]) for k, v in out["recall"].items()})
for t in out["true_table"]: print(t)
print("VOTES"); [print(t) for t in tab]
print("MISFITS"); [print(t) for t in out["misfits"]]
print("GAPS", gapinfo)

# breaks that land on no true boundary of any kind (exactly), per model and panel
anyt = set().union(*(set(true[k]) for k in KINDS[:5]))
out["off_any"] = {m: sorted(set(b) - anyt) for m, b in BREAKS.items()}
out["on_any_exact"] = {m: len(set(b) & anyt) for m, b in BREAKS.items()}
out["any_true_positions"] = len(anyt)
# language-or-scribe changes that are NOT section changes, and section changes that are not language/scribe
out["style_not_section"] = [n for n in sorted(set(true["language"]) | set(true["scribe"])) if n not in true["section"]]
out["section_not_style"] = [n for n in true["section"] if n not in true["language"] and n not in true["scribe"]]
(HERE / "tally.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
print("ANY TRUE positions", len(anyt), "on-any exact", out["on_any_exact"], "off", out["off_any"])
print("style not section", out["style_not_section"]); print("section not style", out["section_not_style"])
