"""Round 19, the salt loop (SALT-PLAN.md): the planted proof, on MADE-UP books only.

A made-up book copies the real structure (data/salt/salt_structure.json): the same 55 usable leaves in the same 4
strata, the same sheets, positions, pages, paragraph lines and paragraph lengths. Its words come from the sheet test's
fake-leaf maker (src/sheet_plant.py): every word is drawn from a word list for its Currier style (all open paragraph
text of that style pooled, so the list carries no sheet, leaf or page information), with each leaf's own random
spelling habit (habit strength SIGMA 0.9, as in the sheet test). The words of a leaf are then dealt into its
paragraphs in order.

Cells:
  null          no salt, no sheet habit (the false-alarm check and null b)
  habit         no salt, but a sheet habit of the OTHER kind: the two leaves of one sheet share a habit
                (rho 0.5 strong or 0.3 medium), not a function of any salt source. The loop must stay quiet
  drift         no salt, but habits that drift through the book on top of a sheet habit (lengths 5 and 20 folios)
  salt          a planted salt on top of a medium sheet habit (rho 0.3, like the real book): one transformation type,
                one combination of it drawn at random (order, direction, switch, swap, modulus), and one salt source
                (the sources take turns). Strength = share of sheets in each stratum that carry it: strong 1, medium
                1/2, weak 1/4 (at least one). --noisy: a count source, whose values are given to the loop off by one,
                up or down, in a random third of units.
Two stages with separate seeds: "choose" (whole loop, decides what is worth running; src/salt_choose.py) and
"confirm" (only the frozen loop; gives the power and false-alarm numbers). An earlier pilot (results/salt_pilot) used
a faulty scaling and is not used for any number in the plan.

    python -I src/salt_plant.py --stage choose --cell salt --type 1 --strength medium --reps 30
    python -I src/salt_plant.py --stage confirm --cell null --reps 60
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import salt_core as sk
import sheet_plant as sp
from loader import ROOT

STRUCT = ROOT / "data/salt/salt_structure.json"
RESULTS = ROOT / "results"
SHUF = 99
SEED = 19270000                 # not the pilot's seed
CELLS = ["null", "habit_medium", "habit_strong", "drift_5", "drift_20", "salt"]
FRAC = {"strong": 1.0, "medium": 0.5, "weak": 0.25}
BASE_RHO = 0.3


def make_words(skel, lists, makers, rho, rng):
    """Leaf name -> pages -> paragraphs -> words, with the sheet test's habit model (shared field per sheet)."""
    L = skel.leaves
    design = {"usable leaves": [l["leaf"] for l in L]}
    by = {l["leaf"]: {"sheet": l["sheet"], "language": l["style"], "hand": l["stratum"].split("/")[2],
                      "quire": l["quire"], "paragraph_words": sum(sum(p["paragraph_words"]) for p in l["pages"])}
          for l in L}
    flat = sp.make_fake(design, by, lists, makers, "sheet" if rho > 0 else "null", rho, sp.SIGMA, rng)
    book = {}
    for l in L:
        ws = flat[l["leaf"]]
        pos = 0
        pages = []
        for p in l["pages"]:
            paras = []
            for n in p["paragraph_words"]:
                paras.append(list(ws[pos:pos + n]))
                pos += n
            pages.append(paras)
        book[l["leaf"]] = pages
    return book


def drift_words(skel, lists, makers, length, rng):
    """No salt, but habits that DRIFT through the book: own part 0.4, sheet part 0.3, drift part 0.3 of the variance;
    the drift part of two leaves d folios apart agrees as exp(-d / length)."""
    book = {}
    for style in ("A", "B"):
        mine = [l for l in skel.leaves if l["style"] == style]
        fm = makers[style]
        words, f = lists[style]
        D = fm.dims()
        drift = sp.ar1(120, D, np.exp(-1.0 / length), rng)
        sheet = {n: rng.standard_normal(D) for n in sorted({l["sheet"] for l in mine})}
        for l in mine:
            h = np.sqrt(0.4) * rng.standard_normal(D) + np.sqrt(0.3) * sheet[l["sheet"]] \
                + np.sqrt(0.3) * drift[l["folio"]]
            lp = np.log(f) + sp.SIGMA * fm.to_words(h[None, :])[0]
            p = np.exp(lp - lp.max())
            p /= p.sum()
            book[l["leaf"]] = [[[words[i] for i in rng.choice(len(words), size=n, p=p)]
                                for n in pg["paragraph_words"]] for pg in l["pages"]]
    return book


def drawn_counts():
    """The merged blind flower counts (drawn things only, src/salt_counts.py): the same values the real run would use."""
    v = json.loads((ROOT / "data/salt/drawn_counts.json").read_text(encoding="utf-8"))["values"]
    return {"drawn_flowers": {p: x["flowers"] for p, x in v.items()}}


def noisy(salt_arr, skel, source, rng):
    """Off by one, up or down (never below 0), in a random third of the units of the source's grain."""
    g = sk.GRAIN[source]
    out = salt_arr.copy()
    if g == "leaf":
        groups = {}
        for k, (i, j, q) in enumerate(skel.paras):
            groups.setdefault(i, []).append(k)
    elif g in ("page", "page_noind"):
        groups = {}
        for k, (i, j, q) in enumerate(skel.paras):
            groups.setdefault((i, j), []).append(k)
    else:
        groups = {k: [k] for k in range(skel.n_para)}
    keys = list(groups)
    pick = rng.choice(len(keys), size=len(keys) // 3, replace=False)
    for x in pick:
        ks = groups[keys[x]]
        if out[ks[0]] < 0:
            continue
        step = rng.choice([-1, 1])
        out[ks] = np.maximum(out[ks] + step, 0)
    return out


def salted_leaves(skel, frac, rng):
    out = set()
    for s, sheets in skel.sheets.items():
        n = max(1, int(round(frac * len(sheets))))
        for x in rng.choice(len(sheets), size=n, replace=False):
            out.update(sheets[x])
    return out


def one_book(skel, lists, makers, cell, t, source, strength, is_noisy, seed, sources, types):
    rng = np.random.default_rng(seed)
    if cell.startswith("drift"):
        book = drift_words(skel, lists, makers, int(cell.split("_")[1]), rng)
    else:
        rho = {"null": 0.0, "habit_strong": 0.5, "habit_medium": 0.3}.get(cell, BASE_RHO)
        book = make_words(skel, lists, makers, rho, rng)
    drawn = drawn_counts()
    salt = sk.salts(book, skel, drawn)
    planted = None
    if cell == "salt":
        cs = sk.combos_for(t)
        c = sk._plain(cs[rng.integers(len(cs))])
        leaves = salted_leaves(skel, FRAC[strength], rng)
        book = sk.forward_book(book, skel, salt, t, c, source, leaves)
        salt = sk.salts(book, skel, drawn)          # first-sign salts are read from the written indicator
        if is_noisy:
            salt[source] = noisy(salt[source], skel, source, rng)
        planted = {"type": t, "source": source, "combo": c, "salted leaves": len(leaves)}
    anchors = skel.perm_anchors(SHUF, np.random.default_rng(seed + 1))
    return {**sk.run_loop(sk.Tables(book, skel, types), skel, salt, anchors, sources, types, planted), "planted": planted}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", required=True, choices=["choose", "confirm"])
    ap.add_argument("--cell", required=True, choices=CELLS)
    ap.add_argument("--type", type=int, default=None, help="1 to 4")
    ap.add_argument("--strength", default="strong", choices=list(FRAC))
    ap.add_argument("--noisy", action="store_true")
    ap.add_argument("--reps", type=int, default=10)
    a = ap.parse_args()
    skel = sk.Skeleton(json.loads(STRUCT.read_text(encoding="utf-8")))
    sources, types = sk.SOURCE_NAMES, sk.TYPES
    if a.stage == "confirm":
        ch = json.loads((RESULTS / "salt_choice.json").read_text(encoding="utf-8"))
        sources, types = ch["sources kept"], ch["types kept"]
    t = sk.TYPES[a.type - 1] if a.type else None
    pool = [s for s in sources if s in sk.COUNT_SOURCES] if a.noisy else sources
    lists = sp.word_lists()
    makers = {s: sp.FieldMaker(lists[s][0]) for s in lists}
    tag = a.cell if t is None else f"salt_T{a.type}_{a.strength}{'_noisy' if a.noisy else ''}"
    key = [["choose", "confirm"].index(a.stage), CELLS.index(a.cell), a.type or 0, list(FRAC).index(a.strength),
           int(a.noisy)]
    rows, t0 = [], time.time()
    for rep in range(a.reps):
        seed = int(np.random.SeedSequence([SEED] + key + [rep]).generate_state(1)[0])
        row = one_book(skel, lists, makers, a.cell, t, pool[rep % len(pool)], a.strength, a.noisy, seed, sources, types)
        rows.append({"rep": rep, "seed": seed, **row})
        n = row["named"]
        print(f"{a.stage} {tag} {rep}: z {row['max_z']:.2f} p {row['p']:.2f} far p {row['far_p']:.2f} named {n['type'][:2]} "
              f"{n['source']} planted {(row['planted'] or {}).get('source')} right {row.get('right')} "
              f"{time.time() - t0:.0f}s", flush=True)
    (RESULTS / f"salt_planted_{a.stage}_{tag}.json").write_text(json.dumps(
        {"stage": a.stage, "cell": a.cell, "type": t, "strength": a.strength if t else None, "noisy": a.noisy,
         "shuffles": SHUF, "sources": sources, "types": types, "seconds": round(time.time() - t0, 1), "rows": rows}),
        encoding="utf-8")


if __name__ == "__main__":
    main()
