"""Zodiac crib test: gather the planted-proof part files into results/zodiac_planted.json (the power table).

    python -I src/zodiac_planted_summary.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from zodiac_core import FAMILIES, N_RUNS, POWER_NEEDED, UNITS

ROOT = Path(__file__).resolve().parent.parent
FA_LIMIT = 0.1 / N_RUNS        # per-run false-alarm share allowed on planted no-name pages (0.1 / 48 = 0.0021)


def load(part):
    p = ROOT / f"results/zodiac_planted_{part}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def share(d):
    return None if d is None else d["share called a lead"]


def main():
    out = {"what": "Planted known-answer proof on FAKE pages shaped like the six open zodiac pages. Latin plain "
                   "text enciphered under each family; names put in labels; copying errors added. A case is a "
                   "'lead' if the full rule is met: at least 3 of 5 signs matched, no word shuffle of 1000 reaches "
                   "the planted score (p <= 1/1001, under the first Holm step 0.05/48), and at most 9 of 200 "
                   "wrong-sign shuffles reach it.",
           "levels": "pages (of 6) carrying their sign's name: 6 = all, 3 = half, 2 = a third, 1 = a sixth"}
    power, table = {}, {}
    for f in FAMILIES:
        for u in UNITS:
            row = {str(lv): share(load(f"main_{f}_{u}_{lv}")) for lv in (6, 3, 2, 1)}
            table[f"{f}/{u}"] = row
            power[f"{f}/{u}"] = row["6"]
    out["power table (share of planted cases called a lead)"] = table
    out["power with names on all pages, by family and unit"] = power
    nulls, total_cases, total_leads = {}, 0, 0
    names = [f"null_{f}_{u}" for f in FAMILIES for u in UNITS] + \
            [f"voynichnull_a_{u}" for u in UNITS] + [f"langnull_{l}_a_labels" for l in ("italian", "german")]
    for nm in names:
        d = load(nm)
        if d is None:
            continue
        nulls[nm] = {"cases": d["cases"], "called a lead (false alarms)": d["leads"],
                     "calibration": d.get("calibration")}
        total_cases += d["cases"]
        total_leads += d["leads"]
    out["no-name pages (false alarms)"] = nulls
    out["false-alarm share per run, all no-name cases"] = round(total_leads / total_cases, 5) if total_cases else None
    out["false-alarm limit per run"] = round(FA_LIMIT, 5)
    out["false alarms acceptable"] = bool(total_cases) and total_leads / total_cases <= FA_LIMIT
    extras = {}
    for nm in ("ring_a_labels_6", "ring_a_all_6", "voynich_a_labels_6", "voynich_a_all_6", "voynich_a_labels_3",
               "voynich_a_all_3", "lang_italian_a_labels_6", "lang_italian_c_labels_6", "lang_german_a_labels_6",
               "lang_german_c_labels_6"):
        extras[nm] = share(load(nm))
    out["other planted cases (share called a lead)"] = extras
    out["families worth running (power with names on all pages >= %.1f in either unit)" % POWER_NEEDED] = \
        [f for f in FAMILIES if any((power[f"{f}/{u}"] or 0) >= POWER_NEEDED for u in UNITS)]
    # how the planted cases fail, family by family (names on all pages)
    why = {}
    for f in FAMILIES:
        for u in UNITS:
            d = load(f"main_{f}_{u}_6")
            if d is None:
                continue
            cs = d["every case"]
            why[f"{f}/{u}"] = {
                "fewer than 3 signs matched": sum(not c["shape ok"] for c in cs),
                "a word shuffle reached the score": sum(c["main test passed (words moved)"] is False for c in cs),
                "wrong-sign check failed": sum(c["check passed (wrong signs)"] is False for c in cs),
                "lead": sum(c["lead"] for c in cs), "cases": len(cs),
                "average signs matched": round(sum(c["signs matched"] for c in cs) / len(cs), 2)}
    out["why planted cases fail (names on all pages)"] = why
    (ROOT / "results/zodiac_planted.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
