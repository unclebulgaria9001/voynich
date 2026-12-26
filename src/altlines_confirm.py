"""ALTLINES confirm: the one run on the bathing check half (tie_split 'check' leaves), as fixed in
results/altlines_plan.json (3-test family, Holm) plus results/altlines_plan_amendment.json (descriptive extras).

    python -I src/altlines_confirm.py   -> results/altlines_confirm.json
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from altlines_common import (SEED, WORD, bands_of, explore_cuts, from_pages, holm, lag_stats,  # noqa: E402
                             pages_of, pair_index, present, run_stats, save)

S = 10000


def main():
    rng = np.random.default_rng(SEED + 999)
    pages = pages_of("balneological", "check")
    t = from_pages(pages)
    x = present(t, WORD)
    cuts = explore_cuts()
    strata = t.page * 100 + bands_of(t.nwords, cuts) * 10 + t.place()
    st = lag_stats(t)
    r_page = run_stats(x, st, t.page, S, rng, two_sided=("M1", "M3"))
    r_match = run_stats(x, {"M2": st["M2"]}, strata, S, rng)
    fam = [("1 qokedy M2, page shuffle", r_page["M2"]), ("2 qokedy M2, matched null", r_match["M2"]),
           ("3 qokedy C, page shuffle", r_page["C"])]
    adj = holm([r["p"] for _n, r in fam])
    family = []
    for (n, r), a in zip(fam, adj):
        family.append({"test": n, **r, "holm_confirm": a, "same sign as first find": r["observed"] > r["shuffle_mean"]})
    passed = all(f["same sign as first find"] and f["holm_confirm"] < 0.01 for f in family[:2])
    xi = present(t, WORD, "interior")
    r_int = run_stats(xi, {"M2": st["M2"], "C": st["C"]}, t.page, S, rng)
    desc = {}
    for k in (1, 2, 3, 4):
        a, b = pair_index(t, k)
        desc[f"gap {k}"] = {"pairs": int(len(a)), "P(word at i+k | word at i)": round(float(x[b][x[a] == 1].mean()), 3),
                            "P(word at i+k | not at i)": round(float(x[b][x[a] == 0].mean()), 3)}
    out = {"pages": [p.name for p in pages], "lines": len(t), "paragraphs": int(len(np.unique(t.para))),
           "lines with qokedy": int(x.sum()), "band cut points (from explore)": cuts,
           "family": family, "confirm pass (plan rule)": passed,
           "descriptive (amendment 1)": {"M1": r_page["M1"], "M3": r_page["M3"],
                                         "interior only": r_int, "conditional rates": desc,
                                         "lines with qokedy as interior word": int(xi.sum())},
           "note": "The first find (cycles test D) used these pages too, so this half is not fully fresh."}
    print(save("altlines_confirm.json", out))
    import json
    print(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main()
