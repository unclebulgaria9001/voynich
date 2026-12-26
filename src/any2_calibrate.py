"""Calibration runs for the any2 checks on controls (any2_controls.py), one kind at a time so that each run stays
short:

    python -I -X utf8 src/any2_calibrate.py <kind> [--seeds 1 2] [--langs latin italian ...]

For every control: the full decision (any2_run.analyse) and, apart from it, every cheap measure (so marks can be
read off for checks the decision did not reach). Writes results/any2_calib_<kind>.json.
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import any2_checks as ac  # noqa: E402
import any2_controls as ctl  # noqa: E402
import any2_run as run  # noqa: E402
from any2_lang import LANGS, flat  # noqa: E402
from loader import ROOT  # noqa: E402


def cheap(lines, rng):
    words = flat(lines)
    b = ac.basic(lines, rng)
    M = run.MARK
    out = {"basic": b, "numbers": ac.numbers_check(words, M), "random": ac.random_check(b, M)[1]}
    cb = ac.codebook_split(words, M)
    out["code book"] = {k: v for k, v in cb.items() if k != "C"}
    pc = ac.period_check(lines, M)
    out["period"] = {k: v for k, v in pc.items() if k not in ("by kind",)}
    out["change point (no key)"] = ac.change_point(ac.page_features(lines), rng)
    out["near copies"] = ac.near_copy(words, rng)
    out["word tie"] = run.word_tie(words, rng)
    out["rigidity"] = run.rigidity(lines)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("kind")
    ap.add_argument("--seeds", nargs="*", type=int, default=[1])
    ap.add_argument("--langs", nargs="*", default=LANGS)
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    langs = ["-"] if a.kind in ctl.LANG_FREE and a.kind != "catalogue" else (["latin"] if a.kind == "catalogue"
                                                                              else a.langs)
    rows = []
    for lg in langs:
        for seed in a.seeds:
            t0 = time.time()
            pages, info = ctl.make(a.kind, lg if lg != "-" else "latin", seed)
            rng = np.random.default_rng(1000 + seed)
            c = cheap(pages, rng)
            rec = run.analyse(pages, np.random.default_rng(2000 + seed))
            row = {"info": info, "expect": ctl.EXPECT[a.kind], "verdict": rec["verdict"],
                   "language": rec.get("language"), "method": rec.get("method"), "why": rec["why"],
                   "decision": {k: v for k, v in rec.items() if k not in ("basic",)}, "cheap": c,
                   "seconds": round(time.time() - t0, 1)}
            rows.append(row)
            print(a.kind, lg, seed, "|", rec["verdict"], "|", rec.get("language"), "|", rec["why"][:150], "|",
                  row["seconds"], "s", flush=True)
    out = ROOT / "results" / f"any2_calib_{a.kind}{a.tag}.json"
    out.write_text(json.dumps(rows, indent=1, ensure_ascii=False,
                              default=lambda o: float(o) if hasattr(o, "__float__") else str(o)),
                   encoding="utf-8", newline="\n")
    print("written", out)


if __name__ == "__main__":
    main()
