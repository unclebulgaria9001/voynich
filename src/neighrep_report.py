"""NEIGHREP step 3: table by cell, planted checks, match counts and Holm counts. FIRST HALF layout only.

    python -I src/neighrep_report.py      -> results/neighrep_summary.json (and a printed table)
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import neighrep_common as nc

PLAN = json.loads((nc.RESULTS / "neighrep_plan.json").read_text(encoding="utf-8"))
BOOK = json.loads((nc.RESULTS / "neighrep_book.json").read_text(encoding="utf-8"))
TOL = PLAN["tolerance"]
DRAWS = {k: np.array(v) for k, v in BOOK["bootstrap_draws"].items()}
MEAS = ["ratio", "raw_rate", "near_rate"]


def pval(x, d):
    if x is None:
        return 0.0
    B = len(d)
    return float(min(1.0, 2 * min(((d <= x).sum() + 1), ((d >= x).sum() + 1)) / (B + 1)))


def holm(ps):
    order = np.argsort(ps)
    m = len(ps)
    adj = np.zeros(m)
    run = 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (m - rank) * ps[i]))
        adj[i] = run
    return adj


cells = {}
for f in sorted(nc.RESULTS.glob("neighrep_*.json")):
    if not __import__("re").fullmatch(r"neighrep_[a-f]\d?\.json", f.name):
        continue
    cells.update(json.loads(f.read_text(encoding="utf-8"))["cells"])
planned = {f"{c['kind_number']}|{c['variant']}|{c['source']}" for c in PLAN["cells"]}
missing = sorted(planned - set(cells))

rows = {}
for cid, c in cells.items():
    s = c["samples"]
    row = {"kind_number": c["kind_number"], "kind": c["kind"], "variant": c["variant"], "source": c["source"],
           "role": c["role"], "samples": len(s)}
    for m in MEAS:
        vals = np.array([v[m] if v[m] is not None else np.nan for v in s.values()], dtype=float)
        med = float(np.nanmedian(vals)) if np.isfinite(vals).any() else None
        lo, hi = TOL[m]
        row[m] = {"median": med, "min": float(np.nanmin(vals)) if med is not None else None,
                  "max": float(np.nanmax(vals)) if med is not None else None,
                  "inside": bool(med is not None and lo <= med <= hi),
                  "share_of_samples_inside": float(np.mean([(lo <= x <= hi) for x in vals if np.isfinite(x)]))
                  if med is not None else 0.0,
                  "undefined_samples": int((~np.isfinite(vals)).sum()),
                  "p_two_sided": pval(med, DRAWS[m])}
    row["matches_both"] = row["ratio"]["inside"] and row["raw_rate"]["inside"]
    row["matches_all_three"] = row["matches_both"] and row["near_rate"]["inside"]
    row["matches_count"] = sum(row[m]["inside"] for m in MEAS)
    rows[cid] = row

# Holm over all match tests
match_ids = [cid for cid in rows if rows[cid]["role"] == "match"]
tests = [(cid, m) for cid in match_ids for m in MEAS]
ps = np.array([rows[cid][m]["p_two_sided"] for cid, m in tests])
adj = holm(ps)
for (cid, m), a in zip(tests, adj):
    rows[cid][m]["p_holm"] = float(a)
diff_raw = int((ps < 0.05).sum())
diff_holm = int((adj < 0.05).sum())


# planted checks
def s_of(cid):
    return cells[cid]["samples"]


checks = {}
plain = s_of("1|plain|latin_1484_travel")
sub = s_of("2|letters swapped|latin_1484_travel")
same = all(abs(plain[f"start{i}"]["raw_rate"] - sub[f"start{i}"]["raw_rate"]) < 1e-12 and
           abs(plain[f"start{i}"]["near_rate"] - sub[f"start{i}"]["near_rate"]) < 1e-12 for i in range(10))
dr = abs(rows["2|letters swapped|latin_1484_travel"]["ratio"]["median"] - rows["1|plain|latin_1484_travel"]["ratio"]["median"])
checks["P1_substitution"] = {"raw and near identical in all 10": same, "ratio median difference": dr,
                             "pass": bool(same and dr <= 0.1)}
p2 = {}
for lang in nc.LANGS:
    pl = s_of(f"1|plain|{lang}")
    for r in (0.005, 0.01):
        d = s_of(f"8|rate {r}|{lang}")
        rise = float(np.median([d[f"start{i}"]["raw_rate"] - pl[f"start{i}"]["raw_rate"] for i in range(10)]))
        higher = sum((d[f"start{i}"]["ratio"] or 0) > (pl[f"start{i}"]["ratio"] or 0) for i in range(10))
        p2[f"{lang} rate {r}"] = {"median rise": rise, "allowed": [0.5 * r, 1.5 * r], "ratio higher in": higher,
                                  "pass": bool(0.5 * r <= rise <= 1.5 * r and higher >= 9)}
checks["P2_doubling"] = {"cells": p2, "pass": all(v["pass"] for v in p2.values())}
p3 = {lang: rows[f"11|whole sample shuffled|{lang}"]["ratio"]["median"] for lang in nc.LANGS}
checks["P3_word_shuffle"] = {"median ratio": p3, "pass": all(0.8 <= v <= 1.2 for v in p3.values())}
trusted = all(v["pass"] for v in checks.values())

# verdict
full = [cid for cid in match_ids if rows[cid]["matches_all_three"]]
both = [cid for cid in match_ids if rows[cid]["matches_both"]]
prose_src = set(nc.LANGS)
lead_kinds = []
by_kv = {}
for cid in full:
    r = rows[cid]
    by_kv.setdefault((r["kind_number"], r["variant"]), []).append(r["source"])
for (k, v), srcs in by_kv.items():
    if any(s in prose_src for s in srcs):
        if sum(s in prose_src for s in srcs) >= 2:
            lead_kinds.append([k, v, srcs])
    else:
        lead_kinds.append([k, v, srcs])
if not trusted:
    verdict = "cannot tell (method not trusted)"
elif lead_kinds:
    verdict = "lead"
elif not both:
    verdict = "nothing"
else:
    verdict = "cannot tell"

out = {"half": "explore (first) layout only, Currier B", "missing_cells": missing, "trusted": trusted,
       "planted_checks": checks, "verdict": verdict, "lead_kinds": lead_kinds,
       "counts": {"match cells": len(match_ids), "match tests": len(tests),
                  "inside the range (tests)": int(sum(rows[c][m]["inside"] for c, m in tests)),
                  "cells matching both": len(both), "cells matching all three": len(full),
                  "tests that differ from the book, raw p<0.05": diff_raw,
                  "tests that differ from the book, Holm p<0.05": diff_holm,
                  "expected false 'differs' at 5% if every kind truly matched": round(0.05 * len(tests), 1)},
       "book": BOOK["book"], "tolerance": {m: TOL[m] for m in MEAS}, "rows": rows}
nc.save(nc.RESULTS / "neighrep_summary.json", out)

print("missing:", missing)
print("checks:", json.dumps(checks, indent=1))
print("verdict:", verdict, lead_kinds)
print(json.dumps(out["counts"], indent=1))
fmt = lambda x: "-" if x is None else f"{x:.3f}" if x >= 0.1 else f"{x:.4f}"
for cid, r in sorted(rows.items(), key=lambda kv: (kv[1]["kind_number"], kv[0])):
    print(f"{r['kind_number']:>2} {r['variant'][:38]:38} {r['source'][:22]:22} {r['role'][:5]:5} "
          f"ratio {fmt(r['ratio']['median']):>7} raw {fmt(r['raw_rate']['median']):>7} "
          f"near {fmt(r['near_rate']['median']):>7}  in {''.join('Y' if r[m]['inside'] else '.' for m in MEAS)}"
          f"  undef {r['ratio']['undefined_samples']}")
