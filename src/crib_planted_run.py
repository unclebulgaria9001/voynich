"""Plant-crib test: the proof on planted data. New file; nothing old is touched. Never reads the manuscript.

Runs every test on planted herbals (five ciphers, with and without an opening sign, several shares of right name
lists) and on null versions (lists dealt to the wrong pages, the name taken out of the text, gibberish), many seeds.
Split into small runs (each a few minutes); every run writes its own JSON. src/crib_planted_summary.py joins them.

    python -I src/crib_planted_run.py cheap  <group> <first seed> <last seed>
    python -I src/crib_planted_run.py table  <group> <first seed> <last seed>

groups (cheap): power_sub, power_homo, power_vsp, power_vcut, power_word, null_wrong, null_removed, null_gib
groups (table): t_power, t_null
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import crib_core as cc
import crib_plant as cp
from loader import ROOT

OUT = ROOT / "results"
SHARES = [0.05, 0.1, 0.2, 0.3, 0.4, 0.6]
SHORT = {"power_sub": "substitution", "power_homo": "homophonic", "power_vsp": "verbose_spaced",
         "power_vcut": "verbose_recut", "power_word": "wordcode"}


def conditions(group):
    """(cipher, opener, share, null) for a group. main_q is always = share, so both sets share one scale."""
    if group in SHORT:
        return [(SHORT[group], op, sh, None) for op in (False, True) for sh in SHARES]
    if group == "null_wrong":
        return [(c, True, 0.3, "wrong_pages") for c in cp.CIPHERS]
    if group == "null_removed":
        return [(c, True, 0.3, "name_removed") for c in cp.CIPHERS]
    if group == "null_gib":
        return [("substitution", op, 0.3, "gibberish") for op in (False, True)]
    if group == "t_power":
        return [(c, True, 0.3, None) for c in cp.CIPHERS] + [("substitution", True, 0.1, None),
                                                             ("substitution", True, 0.6, None)]
    if group == "t_null":
        return [("substitution", True, 0.3, "wrong_pages"), ("substitution", True, 0.3, "name_removed"),
                ("wordcode", True, 0.3, "name_removed"), ("substitution", True, 0.3, "gibberish")]
    raise ValueError(group)


def slim(res):
    out = {"n_pages": res.get("n_pages"), "related_pairs": res.get("related_pairs"),
           "overlap_pairs": res.get("overlap_pairs")}
    for u in cc.UNITS + [cc.CONTROL]:
        if u in res:
            out[u] = {t: {"p": v.get("p"), "stat": v.get("stat"), "null_mean": v.get("null_mean"),
                          "null_sd": v.get("null_sd")} for t, v in res[u].items()}
    return out


def run_cheap(group, s0, s1):
    rows = []
    t0 = time.time()
    for cipher, opener, share, null in conditions(group):
        for seed in range(s0, s1 + 1):
            case = cp.make_case(cipher, opener, share, seed, null=null, main_q=share)
            row = {"cipher": cipher if null != "gibberish" else "gibberish", "opener": opener, "share": share,
                   "null": null, "seed": seed, "truth_share": case["truth_share"]}
            for st in cc.SETS:
                pages, lists, ids = case[st]
                row[st] = slim(cc.cheap_tests(pages, lists, case["book"], case["opener"], ids,
                                              seed=cc.SEED + seed))
            rows.append(row)
    return {"group": group, "seeds": [s0, s1], "n_shuffle": cc.N_SHUFFLE_CHEAP, "seconds": round(time.time() - t0),
            "rows": rows}


T_MAIN_SHUFFLES = 200      # planted only: the real run uses crib_core.N_SHUFFLE_TABLE_MAIN (1000)
T_SECOND_SHUFFLES = 30     # planted only, judged by z against the shuffles (see CRIB-PLAN.md)


def run_table(group, s0, s1):
    rows = []
    t0 = time.time()
    for cipher, opener, share, null in conditions(group):
        for seed in range(s0, s1 + 1):
            case = cp.make_case(cipher, opener, share, seed, null=null, main_q=share)
            row = {"cipher": cipher if null != "gibberish" else "gibberish", "opener": opener, "share": share,
                   "null": null, "seed": seed}
            for st, n in (("main", T_MAIN_SHUFFLES), ("secondary", T_SECOND_SHUFFLES)):
                pages, lists, ids = case[st]
                row[st] = cc.table_test(pages, lists, case["book"], case["opener"], ids, n_shuffle=n,
                                        seed=cc.SEED + seed)
            rows.append(row)
            print(row["cipher"], null, share, seed, round(time.time() - t0), flush=True)
    return {"group": group, "seeds": [s0, s1], "main_shuffles": T_MAIN_SHUFFLES,
            "secondary_shuffles": T_SECOND_SHUFFLES, "seconds": round(time.time() - t0), "rows": rows}


def main():
    kind, group, s0, s1 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    res = run_cheap(group, s0, s1) if kind == "cheap" else run_table(group, s0, s1)
    path = OUT / f"crib_planted_{kind}_{group}_{s0}-{s1}.json"
    path.write_text(json.dumps(res, indent=1, default=float), encoding="utf-8")
    print(path.name, res["seconds"], "s")


if __name__ == "__main__":
    main()
