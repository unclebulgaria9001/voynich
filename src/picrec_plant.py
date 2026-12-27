"""Picture-count recipe tests (PICREC-PLAN.md): the planted proof, on FAKE passage lengths and FAKE labels only.

The fakes keep the real structure: the real Q1 units (17 groups on 6 pages), the two counters' real drawing counts
for each group, and for Q2 the real aligned rows, positions and agreed kinds. Only the passage lengths (Q1) and the
label yes/no (Q2) are made up. No typed word count of any real paragraph is read: the typed side is not loaded.

Q1 cells (passage words; the tie is a within-page correlation between drawings and log words):
  null           nothing planted (5,000 cases)
  tie            log words tied to the true drawing count, correlation 0.8 / 0.5 / 0.3 (strong / medium / weak);
                 true count = the average of the two counters' counts
  tie_unsure     the same, but the true count of each group is drawn from all readings either counter gave
                 (their count and their "other reasonable count"): the counters' own doubt
  page_size      layout only: bigger pages have longer passages AND more drawings, nothing inside a page (quiet)
  fill           layout only: the scribe fills the space beside each jar, so passages on a page are all about the
                 same size, whatever the drawings (quiet)
  top_longer     layout only: the first passage on a page is longer, the next shorter (correlation with order
                 0.8 / 0.5), nothing tied to drawings. On these pages top rows tend to have more drawings, so this
                 is the trap that can pass for a tie
  bottom_longer  layout only: the reverse (0.8)
Q2 cells (labels): planted ties between "no label" and row ends, or kind:
  A (real margins): each aligned row keeps its real number of unlabelled drawings (agreed by both counters); the plant
    only chooses WHICH drawings in a row are unlabelled. This is what a within-row test can see in the real counts.
  B (fake margins, for information only): every drawing is unlabelled with a base chance, more at row ends or on
    part-only drawings. Shows what the design could do if labelling varied inside rows.

    python -I src/picrec_plant.py
"""
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import picrec_core as pc
from loader import ROOT

RESULTS = ROOT / "results"
SEED = 20261241
STRENGTH = {"tie": {"strong": 0.8, "medium": 0.5, "weak": 0.3},
            "tie_unsure": {"strong": 0.8, "medium": 0.5, "weak": 0.3},
            "top_longer": {"strong": 0.8, "medium": 0.5},
            "bottom_longer": {"strong": 0.8}}
N_NULL, N_CELL = 5000, 2000
SPREAD = 0.3                     # spread of log passage words inside a page (about +-30%)
Q2_CASES, Q2_SHUF = 400, 400
LEAD = "lead (the frozen rule: both counters pass and beat the position guard)"


def zwithin(x, groups):
    x = np.asarray(x, float)
    z = np.zeros(len(x))
    for idx in groups:
        v = x[idx]
        if v.std() > 0:
            z[idx] = (v - v.mean()) / v.std()
    return z


def q1_case(rng, cell, r, units, q, opts):
    groups = q.groups
    n = len(units)
    page_ix = np.zeros(n, int)
    for k, idx in enumerate(groups):
        page_ix[idx] = k
    mu = np.log(40) + 0.3 * rng.standard_normal(len(groups))
    e = rng.standard_normal(n)
    if cell in ("tie", "tie_unsure"):
        if cell == "tie":
            truth = np.array([(u[2]["one"] + u[2]["two"]) / 2 for u in units])
        else:
            truth = np.array([o[rng.integers(len(o))] for o in opts], float)
        lw = mu[page_ix] + SPREAD * (r * zwithin(truth, groups) + np.sqrt(1 - r * r) * e)
    elif cell in ("top_longer", "bottom_longer"):
        order = np.zeros(n)
        for idx in groups:
            order[idx] = np.arange(len(idx))
        sign = -1 if cell == "top_longer" else 1
        lw = mu[page_ix] + SPREAD * (r * sign * zwithin(order, groups) + np.sqrt(1 - r * r) * e)
    elif cell == "page_size":
        pm = np.array([np.mean([(units[i][2]["one"] + units[i][2]["two"]) / 2 for i in idx]) for idx in groups])
        mu = np.log(40) + 0.6 * (pm - pm.mean()) / pm.std()
        lw = mu[page_ix] + SPREAD * e
    elif cell == "fill":
        lw = mu[page_ix] + 0.03 * e
    elif cell == "null":
        lw = mu[page_ix] + SPREAD * e
    else:
        raise ValueError(cell)
    words = np.maximum(3, np.round(np.exp(lw)))
    d = {c: [u[2][c] for u in units] for c in pc.COUNTERS}
    return pc.q1_result(q, d, words)


def run_q1(units, q, opts):
    cells = [("null", "none", 0.0, N_NULL)]
    for cell, ss in STRENGTH.items():
        for s, r in ss.items():
            cells.append((cell, s, r, N_CELL))
    cells += [("page_size", "none", 0.0, N_CELL), ("fill", "none", 0.0, N_CELL)]
    out = {}
    for ci, (cell, s, r, reps) in enumerate(cells):
        rng = np.random.default_rng(SEED + 1009 * ci)
        p_one, p_two, p_max, verd = [], [], [], []
        for _ in range(reps):
            res = q1_case(rng, cell, r, units, q, opts)
            p_one.append(res["one"]["p"])
            p_two.append(res["two"]["p"])
            p_max.append(res["p (larger of the two, both must pass)"])
            verd.append(pc.q1_verdict(res))
        p_one, p_two, p_max = map(np.array, (p_one, p_two, p_max))
        key = f"{cell} {s}"
        out[key] = {"cases": reps, "correlation planted": r,
                    "lead (the frozen rule: both counters pass and beat the position guard)":
                        round(verd.count("lead") / reps, 4),
                    "cannot tell (both pass, position does as well)": round(verd.count("cannot tell") / reps, 4),
                    "both counters p <= 0.05 (before the guard)": round(float(np.mean(p_max <= pc.ALPHA)), 4),
                    "counter one alone p <= 0.05": round(float(np.mean(p_one <= pc.ALPHA)), 4),
                    "counter two alone p <= 0.05": round(float(np.mean(p_two <= pc.ALPHA)), 4)}
        print(key, out[key], flush=True)
    return out


# ----------------------------------------------------------------------------------------------- Q2
def q2_structure(counts):
    """Aligned rows on labelled pages: per row, list of (pos, agreed kind) and the real agreed unlabelled count."""
    rows = []
    for page, r, a, b in pc.aligned_rows(counts):
        if not pc.page_has_label(counts, page):
            continue
        n = a["n"]
        items = []
        nolab = 0
        for k in range(n):
            pos = "end" if n >= 3 and k in (0, n - 1) else ("middle" if n >= 3 else "short row")
            kind = a["kinds"][k] if a["kinds"][k] == b["kinds"][k] else None
            items.append((pos, kind))
            nolab += a["label"][k] == "no" and b["label"][k] == "no"
        rows.append({"items": items, "real unlabelled": int(nolab)})
    return rows


def q2_case_A(rng, rows, which, strength):
    """Real margins: each row keeps its real number of unlabelled drawings; which ones follows the plant."""
    out = []
    for r in rows:
        m, items = r["real unlabelled"], r["items"]
        w = np.array([strength if ((which == "end" and pos == "end") or (which == "kind" and k in pc.PART_KINDS))
                      else 1.0 for pos, k in items])
        lab = np.ones(len(items), int)
        if m:
            pick = rng.choice(len(items), size=m, replace=False, p=w / w.sum())
            lab[pick] = 0
        out.append([(int(l), pos, k) for l, (pos, k) in zip(lab, items)])
    return out


def q2_case_B(rng, rows, which, p_hit, base=0.1):
    out = []
    for r in rows:
        row = []
        for pos, k in r["items"]:
            hit = (which == "end" and pos == "end") or (which == "kind" and k in pc.PART_KINDS)
            row.append((int(rng.random() >= (p_hit if hit else base)), pos, k))
        out.append(row)
    return out


def run_q2(counts):
    rows = q2_structure(counts)
    out = {"aligned rows on labelled pages": len(rows),
           "drawings in them": sum(len(r["items"]) for r in rows),
           "row-end drawings (rows of 3+)": sum(1 for r in rows for pos, k in r["items"] if pos == "end"),
           "drawings with an agreed part-only kind": sum(1 for r in rows for pos, k in r["items"] if k in pc.PART_KINDS),
           "rows whose real agreed unlabelled count is between 1 and n-1": sum(
               1 for r in rows if 0 < r["real unlabelled"] < len(r["items"])),
           "A (real margins)": {}, "B (fake margins, information only)": {}}
    cells_A = [("none", 1.0), ("strong", 20.0), ("medium", 5.0), ("weak", 2.0)]
    cells_B = [("none", 0.1), ("strong", 0.6), ("medium", 0.4), ("weak", 0.25)]
    for part, cells, maker in (("A (real margins)", cells_A, q2_case_A), ("B (fake margins, information only)",
                                                                          cells_B, q2_case_B)):
        for which in ("end", "kind"):
            for ci, (s, val) in enumerate(cells):
                rng = np.random.default_rng(SEED + 77 * ci + (0 if which == "end" else 5000) + (0 if part[0] == "A" else 9000))
                hits = holm_hits = 0
                for _ in range(Q2_CASES):
                    lab = maker(rng, rows, which, val)
                    pe = pc.q2_p(lab, "end", Q2_SHUF, rng)
                    pk = pc.q2_p(lab, "kind", Q2_SHUF, rng)
                    mine = pe if which == "end" else pk
                    hits += mine <= pc.ALPHA
                    holm_hits += min(pe, pk) <= pc.ALPHA / 2    # Holm over the two Q2 tests: smallest at 0.025
                key = f"{which} {s}"
                out[part][key] = {"cases": Q2_CASES, "planted": val,
                                  "own test p <= 0.05": round(hits / Q2_CASES, 4),
                                  "either Q2 test passes Holm over 2": round(holm_hits / Q2_CASES, 4)}
                print(part[:1], key, out[part][key], flush=True)
    return out


def main():
    t0 = time.time()
    counts = {c: pc.read_counter(RESULTS / "blindcount" / f"counter_{c}.json") for c in pc.COUNTERS}
    units = pc.q1_units(counts)
    q = pc.Q1([u[0] for u in units])
    opts = [pc.readings(counts, p, pc.JOIN[p]["groups"][g]["rows"]) for p, g, _, _ in units]
    q1 = run_q1(units, q, opts)
    q2 = run_q2(counts)
    power = min(q1["tie strong"][LEAD], q1["tie_unsure strong"][LEAD])
    out = {"what": "planted proof on fake passage lengths and fake labels with the real structure (PICREC-PLAN.md)",
           "seed": SEED, "Q1 units": len(units), "Q1 arrangements (exact null)": int(len(q.perms)),
           "Q1 readings per unit (tie_unsure)": {f"{p} group {g + 1}": o for (p, g, _, _), o in zip(units, opts)},
           "Q1": q1,
           "Q1 power at the strong tie (the power bar)": power,
           "Q1 false alarm (nothing planted)": q1["null none"][LEAD],
           "Q2": q2,
           "Q2 power at strong with the real margins (the power bar)": max(
               q2["A (real margins)"]["end strong"]["own test p <= 0.05"],
               q2["A (real margins)"]["kind strong"]["own test p <= 0.05"]),
           "seconds": round(time.time() - t0, 1)}
    (RESULTS / "picrec_planted.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("Q1 power bar:", power, " false alarm:", out["Q1 false alarm (nothing planted)"],
          " Q2 power bar:", out["Q2 power at strong with the real margins (the power bar)"], " s:", out["seconds"])


if __name__ == "__main__":
    main()
