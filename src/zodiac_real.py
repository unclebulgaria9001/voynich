"""Zodiac crib test: THE ONE REAL RUN. Do not run until ZODIAC-PLAN.md is published and the owner has said yes.

It refuses to run unless results/zodiac_go.txt exists, and refuses to run again once results/zodiac_real.json exists.
It reads only the six OPEN zodiac pages (f70v2, f70v1, f71r, f71v, f73r, f73v); the held-back leaf f72 is never
loaded. It writes numbers only: no sign-for-letter table and no words are ever written or printed.

    python -I src/zodiac_real.py                    # everything (8 parts in a row)
    python -I src/zodiac_real.py --part latin       # one language; when all 8 part files exist, the result is made
"""
import argparse
import json
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from zodiac_core import (ALPHA, FAMILIES, MIN_SIGNS, N_RUNS, N_SIGN_SHUFFLES, N_WORD_SHUFFLES, POWER_NEEDED, SEED,
                         SIGN_CHECK, UNITS, Run, holm, p_sign, p_word, real_pages)
from zodiac_cribs import LANGUAGES

ROOT = Path(__file__).resolve().parent.parent
GO = ROOT / "results/zodiac_go.txt"
OUT = ROOT / "results/zodiac_real.json"
PLANTED = ROOT / "results/zodiac_planted.json"


def part_path(lang):
    return ROOT / f"results/zodiac_real_part_{lang}.json"


def run_part(lang, pages):
    if part_path(lang).exists():
        print("part already done:", lang)
        return
    runs = {}
    for fam in FAMILIES:
        for unit in UNITS:
            t0 = time.time()
            name = f"{lang}/{fam}/{unit}"
            run = Run(pages, lang, fam, unit)
            d = run.describe(run.true)
            rng = random.Random(f"{SEED}/{name}")
            if d["score"]:
                pw, cw, _ = p_word(run, d["score"], N_WORD_SHUFFLES, rng)      # main null
                ps, cs, _ = p_sign(run, d["score"], N_SIGN_SHUFFLES, rng)      # check null
            else:
                ps, cs, pw, cw = 1.0, N_SIGN_SHUFFLES, 1.0, N_WORD_SHUFFLES
            runs[name] = {"language": lang, "family": fam, "unit": unit,
                          "signs matched": d["signs matched"], "pages matched": d["pages matched"],
                          "matched pages": d["matched pages"], "letters fixed": d["letters fixed"],
                          "word-name pairs in the graph": sum(len(g.nodes) for g in run.graphs),
                          "p words moved (main)": pw, "word shuffles at or above": cw,
                          "p wrong signs (check)": ps, "wrong-sign shuffles at or above": cs,
                          "seconds": round(time.time() - t0, 1)}
            print(name, {k: runs[name][k] for k in ("signs matched", "p words moved (main)", "p wrong signs (check)",
                                                    "seconds")},
                  flush=True)
    part_path(lang).write_text(json.dumps(runs, indent=1), encoding="utf-8")


def combine():
    runs = {}
    for lang in LANGUAGES:
        runs.update(json.loads(part_path(lang).read_text(encoding="utf-8")))
    assert len(runs) == N_RUNS, len(runs)
    planted = json.loads(PLANTED.read_text(encoding="utf-8"))
    power = planted["power with names on all pages, by family and unit"]
    fa_ok = planted["false alarms acceptable"]
    passes = holm({k: v["p words moved (main)"] for k, v in runs.items()}, ALPHA)
    lead_runs, mixed_runs = [], []
    for k, v in runs.items():
        v["passes Holm"] = passes[k]
        v["check ok"] = v["p wrong signs (check)"] <= SIGN_CHECK
        v["enough signs"] = v["signs matched"] >= MIN_SIGNS
        v["planted power ok"] = power[f"{v['family']}/{v['unit']}"] >= POWER_NEEDED and fa_ok
        if v["passes Holm"] and v["check ok"] and v["enough signs"] and v["planted power ok"]:
            lead_runs.append(k)
        elif v["passes Holm"]:
            mixed_runs.append(k)
    seeable = [k for k, v in runs.items() if v["planted power ok"]]
    if lead_runs:
        verdict = "lead"
    elif mixed_runs or not seeable:
        verdict = "cannot tell"
    else:
        verdict = "nothing"
    out = {"verdict": verdict, "lead runs": lead_runs,
           "runs passing Holm but failing another rule": mixed_runs,
           "runs the planted proof says could see a planted name": len(seeable),
           "counted runs": N_RUNS, "Holm family error rate": ALPHA,
           "wrong-sign shuffles": N_SIGN_SHUFFLES, "word shuffles": N_WORD_SHUFFLES, "seed": SEED,
           "note": "Numbers only. No table, word or meaning is written. A lead is a statistical match, not a reading.",
           "runs": runs}
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "runs"}, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", choices=LANGUAGES)
    a = ap.parse_args()
    if not GO.exists():
        sys.exit("Refused: results/zodiac_go.txt does not exist. The plan must be published and approved first.")
    if OUT.exists():
        sys.exit("Refused: results/zodiac_real.json already exists. The real run happens once only.")
    if not PLANTED.exists():
        sys.exit("Refused: results/zodiac_planted.json (the planted proof) is missing.")
    pages = real_pages()
    for lang in ([a.part] if a.part else LANGUAGES):
        run_part(lang, pages)
    if all(part_path(l).exists() for l in LANGUAGES):
        combine()


if __name__ == "__main__":
    main()
