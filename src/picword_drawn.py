"""Round 17, family E: "a drawn thing has a word". Eligibility check (structure only) and planted proof on a
stand-in. NOT run on the real thing pages in this round (PICWORD-PLAN.md).

--eligibility: for each drawn thing, from data/picword/drawn.json and the loader's page tags only (section, writing
  style, scribe, sheet), counts its pages, sheets, matched pages without it and the matched sheet-sets that could
  stand in for it. No word is read.
--proof: the test machinery on a stand-in where whole sheets CAN be moved: the open herbal pages in Currier A by
  scribe 1. A made-up "thing" is put on 4 random sheets (like the 4 sheets of the stars-in-a-wheel pages) and a
  word is planted on its pages. Statistic: the best (share of thing pages holding the word) minus (share of the
  other pages holding it), over every word; a second fixed form does the same over word stems (a word of 3 or more
  signs minus its last sign). Chance test: the thing moved to other sets of 4 whole sheets of the same section,
  style and scribe, with total words within 30%; the smaller of the two forms' chance values, judged against the
  moved sets' own (min-p). No real page is a target here; the pages only supply ordinary text.

    python -I src/picword_drawn.py --eligibility
    python -I src/picword_drawn.py --proof --cell word_all --start 0 --count 100
"""
import argparse
import json
import math
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, glyphs, held_back_leaves, load

RESULTS = ROOT / "results"
DRAWN = json.loads((ROOT / "data/picword/drawn.json").read_text(encoding="utf-8"))
SEED = 20261757
K_SHEETS = 4
NB = 500
WORD_TOL = 0.30
LEAD_P = 0.05 / 4                 # strictest Holm step over the counted families A, C, E, F
CELLS = ("word_all", "stem_all", "word_2of3", "common_all", "null")
ENDINGS = ("y", "n", "l", "r")


def open_pages():
    pages = load()
    held = held_back_leaves()
    assert not any(p.leaf in held for p in pages)
    return pages


def eligibility():
    pages = open_pages()
    meta = {p.name: {"section": p.section, "style": p.language or "none", "scribe": p.hand,
                     "sheet": f"{p.quire}{p.bifolio}"} for p in pages}
    rule = DRAWN["rule"]
    out = {"what": "family E eligibility (structure only; no word read)", "rule": rule["text"], "things": {}}
    for name, d in DRAWN["things"].items():
        if d.get("main"):
            continue
        tp = [x for x in d["pages"] if x in meta]
        missing = [x for x in d["pages"] if x not in meta]
        unknown = set(d["unknown"])
        strata = Counter((meta[x]["section"], meta[x]["style"], meta[x]["scribe"]) for x in tp)
        tsheets = sorted({meta[x]["sheet"] for x in tp})
        per = {}
        alt_sets = 1
        matched_free_sheets = set()
        for st in strata:
            spages = [x for x, m in meta.items() if (m["section"], m["style"], m["scribe"]) == st and x not in unknown]
            ssheets = sorted({meta[x]["sheet"] for x in spages})
            st_tsheets = sorted({meta[x]["sheet"] for x in tp if (meta[x]["section"], meta[x]["style"], meta[x]["scribe"]) == st})
            without = [x for x in spages if x not in tp]
            free = sorted({meta[x]["sheet"] for x in without} - set(tsheets))
            matched_free_sheets |= set(free)
            alt_sets *= math.comb(len(ssheets), len(st_tsheets))
            per["/".join(st)] = {"thing pages": sum(1 for x in tp if (meta[x]["section"], meta[x]["style"], meta[x]["scribe"]) == st),
                                 "thing sheets": st_tsheets, "matched pages without the thing": without,
                                 "matched sheets holding no thing page": free, "all sheets in this group": ssheets}
        alt_sets -= 1
        checks = {"(a) pages": len(tp) >= rule["min_pages"], "(b) sheets": len(tsheets) >= rule["min_sheets"],
                  "(c) matched sheets without": len(matched_free_sheets) >= rule["min_matched_sheets_without"],
                  "(d) alternative sets": alt_sets >= rule["min_alternative_sets"]}
        out["things"][name] = {"pages": len(tp), "not in the open pages": missing, "sheets": tsheets,
                               "groups (section/style/scribe)": per, "alternative sheet-sets": alt_sets,
                               "checks": checks, "kept": all(checks.values())}
    out["stars, fair form by writing style and scribe"] = stars_groups(meta)
    out["kept"] = [k for k, v in out["things"].items() if v["kept"]]
    if out["stars, fair form by writing style and scribe"]["kept"]:
        out["kept"].append("stars (fair form)")
    out["verdict for family E"] = "cannot tell" if not out["kept"] else "eligible: see plan"
    (RESULTS / "picword_drawn.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    for k, v in out["things"].items():
        print(k, v["pages"], "pages,", len(v["sheets"]), "sheets,", v["alternative sheet-sets"], "sets,", v["checks"], "kept" if v["kept"] else "DROPPED")
    sg = out["stars, fair form by writing style and scribe"]
    for k, v in sg["groups"].items():
        if v["star pages"]:
            print("stars", k, v)
    print("stars groups that count:", sg["groups that count"], "kept:", sg["kept"])
    print("kept:", out["kept"])


def stars_groups(meta):
    d, r = DRAWN["things"]["stars"], DRAWN["rule_stars"]
    star = [x for x in d["pages"] if x in meta]
    unknown = set(d["unknown"])
    groups = {}
    for x, m in meta.items():
        if x in unknown:
            continue
        groups.setdefault((m["style"], m["scribe"]), {"star": [], "none": []})["star" if x in star else "none"].append(x)
    res, total, kept = {}, 1, []
    for (style, scribe), g in sorted(groups.items()):
        ssheets = sorted({meta[x]["sheet"] for x in g["star"]})
        free = sorted({meta[x]["sheet"] for x in g["none"]} - set(ssheets))
        allsheets = sorted({meta[x]["sheet"] for x in g["star"] + g["none"]})
        alt = math.comb(len(allsheets), len(ssheets)) - 1 if ssheets else 0
        ok = (len(g["star"]) >= r["min_group_star_pages"] and len(free) >= r["min_group_free_sheets"]
              and alt >= r["min_group_alternative_sets"])
        sections = sorted({meta[x]["section"] for x in g["star"]})
        res[f"style {style} / scribe {scribe}"] = {"star pages": len(g["star"]), "star sheets": ssheets,
                                                    "star sections": sections, "pages with no star": len(g["none"]),
                                                    "no-star sheets holding no star page": len(free),
                                                    "alternative sheet-sets": alt, "group counts": ok}
        if ok:
            kept.append(f"{style}/{scribe}")
            total *= alt + 1
    enough = len(kept) >= r["min_groups"] and total - 1 >= r["min_alternative_sets"]
    return {"groups": res, "groups that count": kept, "alternative arrangements in all": total - 1 if kept else 0,
            "kept": enough}


# ------------------------------------------------------------------ proof on a stand-in
def standin():
    pages = open_pages()
    keep = [p for p in pages if p.section == "herbal" and p.language == "A" and p.hand == "1"]
    names = [p.name for p in keep]
    sheet = [f"{p.quire}{p.bifolio}" for p in keep]
    words = [[w for l in p.lines for w in l.words if "?" not in w] for p in keep]
    return names, sheet, words


def stem(w):
    g = glyphs(w)
    return "".join(g[:-1]) if len(g) >= 3 else w


def incidence(words, form):
    vocab, rows = {}, []
    for ws in words:
        items = {stem(w) for w in ws} if form == "stem" else set(ws)
        rows.append([vocab.setdefault(x, len(vocab)) for x in items])
    X = np.zeros((len(words), len(vocab)), dtype=np.float32)
    for i, r in enumerate(rows):
        X[i, r] = 1
    return X


def best_gap(X, sets):
    """sets: (S, pages) 0/1. -> (S,) best share-in-set minus share-outside over all items."""
    Z = sets.astype(np.float32)
    inside = (Z @ X) / Z.sum(1, keepdims=True)
    outside = ((1 - Z) @ X) / (1 - Z).sum(1, keepdims=True)
    return (inside - outside).max(1)


def sheet_sets(sheet, words, target_sheets, rng, nb):
    sheets = sorted(set(sheet))
    tot = {s: sum(len(words[i]) for i in range(len(sheet)) if sheet[i] == s) for s in sheets}
    want = sum(tot[s] for s in target_sheets)
    out, tries = [], 0
    while len(out) < nb and tries < nb * 200:
        tries += 1
        pick = list(rng.choice(len(sheets), size=K_SHEETS, replace=False))
        if abs(sum(tot[sheets[i]] for i in pick) - want) <= WORD_TOL * want:
            out.append({sheets[i] for i in pick})
    return out


def proof_case(cell, rng, names, sheet, words, freq_signs):
    sheets = sorted(set(sheet))
    target = set(rng.choice(sheets, size=K_SHEETS, replace=False))
    T = [i for i in range(len(names)) if sheet[i] in target]
    ws = [list(x) for x in words]
    vocab = Counter(w for x in words for w in set(x))
    if cell != "null":
        if cell == "common_all":
            npg = len(names)
            mids = [w for w, c in vocab.items() if 0.10 * npg <= c <= 0.30 * npg]
            plant = mids[rng.integers(len(mids))]
        else:
            while True:
                plant = "".join(freq_signs[i] for i in rng.integers(0, 12, size=5))
                if plant not in vocab and stem(plant) not in {stem(w) for w in vocab}:
                    break
        on = T
        if cell == "word_2of3":
            on = list(rng.choice(T, size=int(round(len(T) * 2 / 3)), replace=False))
        for i in on:
            w = plant if cell != "stem_all" else plant + ENDINGS[rng.integers(len(ENDINGS))]
            if ws[i]:
                ws[i][rng.integers(len(ws[i]))] = w
            else:
                ws[i].append(w)
    alts = sheet_sets(sheet, ws, target, rng, NB)
    sets = np.array([[1 if sheet[i] in s else 0 for i in range(len(names))] for s in [target] + alts])
    real, null = [], []
    for form in ("word", "stem"):
        g = best_gap(incidence(ws, form), sets)
        real.append(g[0])
        null.append(g[1:])
    null = np.array(null).T                                  # (nb, 2)
    nb = len(null)
    m = min((1 + int((null[:, j] >= real[j] - 1e-9).sum())) / (nb + 1) for j in range(2))
    own = [min(int((null[:, j] >= null[b, j] - 1e-9).sum()) / nb for j in range(2)) for b in range(nb)]
    p = (1 + sum(1 for x in own if x <= m + 1e-12)) / (nb + 1)
    return {"thing pages": len(T), "alternative sets": nb, "gap word": round(float(real[0]), 3),
            "gap stem": round(float(real[1]), 3), "minp": m, "p": p, "lead": bool(p <= LEAD_P)}


def proof(cell, start, count):
    names, sheet, words = standin()
    freq_signs = [s for s, _ in Counter(g for x in words for w in x for g in glyphs(w)).most_common()
                  if s not in ("c", "h", "i")]
    t0 = time.time()
    cases = [proof_case(cell, np.random.default_rng([SEED, CELLS.index(cell), i]), names, sheet, words, freq_signs)
             for i in range(start, start + count)]
    out = {"what": "family E planted proof on the stand-in (herbal, Currier A, scribe 1)", "cell": cell,
           "stand-in pages": len(names), "stand-in sheets": len(set(sheet)), "sheets per thing": K_SHEETS,
           "start": start, "count": count, "seconds": round(time.time() - t0, 1), "cases": cases}
    (RESULTS / f"picword_drawnproof_{cell}_{start}.json").write_text(json.dumps(out, indent=0), encoding="utf-8")
    print(cell, start, count, "leads", sum(c["lead"] for c in cases), f"{time.time() - t0:.1f}s",
          "pages", len(names), "sheets", len(set(sheet)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--eligibility", action="store_true")
    ap.add_argument("--proof", action="store_true")
    ap.add_argument("--cell", choices=CELLS)
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--count", type=int, default=100)
    a = ap.parse_args()
    if a.eligibility:
        eligibility()
    if a.proof:
        proof(a.cell, a.start, a.count)


if __name__ == "__main__":
    main()
