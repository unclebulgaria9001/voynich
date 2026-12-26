"""Plant-crib test: join the planted runs into power and false-alarm tables. New file; reads only results/.

    python -I src/crib_planted_summary.py      -> results/crib_planted.json

Power  = share of planted cases where a test family passes (any counted unit, in the given set).
False alarm = the same on the null cases. Pass marks are crib_core's (the manuscript's, which are stricter than a
one-language planted case needs: the manuscript has 3 languages, so 18 runs per family instead of 6 here).
A pass counts as "a lead" only if the random-word control of the same run has p > 0.05, as on the manuscript.
"""
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import crib_core as cc
from loader import ROOT

RES = ROOT / "results"
Z_TABLE = 2.94          # planted one-table only: z for a one-sided normal tail of 0.00167 (the table pass mark)


def family_pass(setres, test, mark=cc.PASS_CHEAP):
    """(raw pass, lead pass) for one set: any counted unit at the mark; lead also needs a clean control."""
    if not setres or setres.get(cc.CONTROL) is None:
        return False, False
    ctrl = (setres[cc.CONTROL].get(test) or {}).get("p")
    raw = any(((setres.get(u) or {}).get(test) or {}).get("p") is not None
              and setres[u][test]["p"] <= mark for u in cc.UNITS)
    lead = raw and not (ctrl is not None and ctrl <= cc.CONTROL_CLEAN)
    return raw, lead


def unit_pass(setres, test, unit, mark=cc.PASS_CHEAP):
    p = (((setres or {}).get(unit) or {}).get(test) or {}).get("p")
    return p is not None and p <= mark


def summarise_cheap(rows):
    groups = defaultdict(list)
    for r in rows:
        groups[(r["cipher"], r["opener"], r["share"], r["null"])].append(r)
    out = []
    for (cipher, opener, share, null), rs in sorted(groups.items(), key=lambda x: str(x[0])):
        entry = {"cipher": cipher, "opener": opener, "share": share, "null": null, "cases": len(rs),
                 "truth_share_mean": round(sum(r["truth_share"] for r in rs) / len(rs), 3)}
        anyfam = {"raw": 0, "lead": 0}
        for t in cc.CHEAP_TESTS:
            fam = {}
            for st in cc.SETS:
                raw = sum(family_pass(r[st], t)[0] for r in rs)
                lead = sum(family_pass(r[st], t)[1] for r in rs)
                fam[st] = {"raw": round(raw / len(rs), 3), "lead": round(lead / len(rs), 3),
                           "by_unit": {u: round(sum(unit_pass(r[st], t, u) for r in rs) / len(rs), 3)
                                       for u in cc.UNITS + [cc.CONTROL]}}
            both_raw = sum(any(family_pass(r[st], t)[0] for st in cc.SETS) for r in rs)
            both_lead = sum(any(family_pass(r[st], t)[1] for st in cc.SETS) for r in rs)
            fam["either_set"] = {"raw": round(both_raw / len(rs), 3), "lead": round(both_lead / len(rs), 3)}
            # the uncorrected 0.01 mark too, to show how much the correction costs
            fam["either_set_at_0.01"] = round(sum(any(family_pass(r[st], t, 0.01)[0] for st in cc.SETS)
                                                  for r in rs) / len(rs), 3)
            entry[t] = fam
        anyfam["raw"] = round(sum(any(family_pass(r[st], t)[0] for st in cc.SETS for t in cc.CHEAP_TESTS)
                                  for r in rs) / len(rs), 3)
        anyfam["lead"] = round(sum(any(family_pass(r[st], t)[1] for st in cc.SETS for t in cc.CHEAP_TESTS)
                                   for r in rs) / len(rs), 3)
        entry["any_cheap_family"] = anyfam
        out.append(entry)
    return out


def min_p_nulls(rows):
    """For each family, the smallest p over the 6 counted runs of every null case; and the mark that would hold
    false alarms to 1 in 100 on these nulls (the 1st percentile of that smallest p)."""
    out = {}
    nulls = [r for r in rows if r["null"]]
    for t in cc.CHEAP_TESTS:
        mins = []
        for r in nulls:
            ps = [((r[st].get(u) or {}).get(t) or {}).get("p") for st in cc.SETS for u in cc.UNITS]
            ps = [p for p in ps if p is not None]
            if ps:
                mins.append(min(ps))
        mins.sort()
        k = max(0, int(math.floor(0.01 * len(mins))) - 1)
        out[t] = {"null_cases": len(mins), "share_min_p_at_or_below_pass_mark":
                  round(sum(m <= cc.PASS_CHEAP for m in mins) / max(len(mins), 1), 4),
                  "share_min_p_at_or_below_0.01": round(sum(m <= 0.01 for m in mins) / max(len(mins), 1), 4),
                  "first_percentile_of_min_p": mins[k] if mins else None}
    return out


def summarise_table(rows):
    groups = defaultdict(list)
    for r in rows:
        groups[(r["cipher"], r["opener"], r["share"], r["null"])].append(r)
    out = []
    for key, rs in sorted(groups.items(), key=lambda x: str(x[0])):
        e = {"cipher": key[0], "opener": key[1], "share": key[2], "null": key[3], "cases": len(rs)}
        for st in cc.SETS:
            zs, beat_all = [], 0
            for r in rs:
                t = r[st]
                if t.get("null_sd"):
                    zs.append((t["stat"] - t["null_mean"]) / t["null_sd"])
                if t.get("p") is not None and t["p"] <= 1.0 / (t["n_shuffles_done"] + 1) + 1e-12:
                    beat_all += 1
            e[st] = {"z": [round(z, 2) for z in zs], "share_z_at_least_%.2f" % Z_TABLE:
                     round(sum(z >= Z_TABLE for z in zs) / max(len(zs), 1), 3),
                     "share_beat_every_shuffle": round(beat_all / len(rs), 3),
                     "shuffles": rs[0][st].get("n_shuffles_done")}
        out.append(e)
    return out


def main():
    cheap, table = [], []
    for f in sorted(RES.glob("crib_planted_cheap_*.json")):
        cheap += json.loads(f.read_text(encoding="utf-8"))["rows"]
    for f in sorted(RES.glob("crib_planted_table_*.json")):
        table += json.loads(f.read_text(encoding="utf-8"))["rows"]
    res = {"pass_cheap": cc.PASS_CHEAP, "pass_table": cc.PASS_TABLE, "z_table_planted": Z_TABLE,
           "control_clean": cc.CONTROL_CLEAN, "cheap_cases": len(cheap), "table_cases": len(table),
           "cheap": summarise_cheap(cheap), "null_min_p": min_p_nulls(cheap), "table": summarise_table(table)}
    (RES / "crib_planted.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print("cheap cases", len(cheap), "table cases", len(table))
    for e in res["cheap"]:
        line = " ".join(f"{t[:5]}={e[t]['either_set']['lead']:.2f}" for t in cc.CHEAP_TESTS)
        print(f"{e['cipher']:15s} op={int(e['opener'])} share={e['share']:<5} null={str(e['null']):13s} "
              f"n={e['cases']:3d} {line} any={e['any_cheap_family']['lead']:.2f}")
    print(json.dumps(res["null_min_p"], indent=1))
    for e in res["table"]:
        print(e["cipher"], e["null"], e["share"], {st: (e[st]["share_z_at_least_%.2f" % Z_TABLE],
                                                       e[st]["share_beat_every_shuffle"]) for st in cc.SETS})


if __name__ == "__main__":
    main()
