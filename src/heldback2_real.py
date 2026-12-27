"""HELDBACK2 (HELDBACK2-PLAN.md): the one-time SECOND run on the 21 held-back leaves that the first plan's run opens.
It runs straight after the first plan's run, in the same sitting, before anyone reads that run's output.

    cd C:/projects/voynich
    python -I src/heldback2_real.py --set fake --seed 3 --mode power   # TEST ONLY: a fake set drawn from OPEN leaves
    python -I src/heldback2_real.py --set fake --seed 103 --mode null  # TEST ONLY: the same with every lead removed
    python -I src/heldback2_real.py --set real --open-heldback-once    # THE run. Once. Only after the owner's yes.

Guards on --set real (all must hold, or the program stops before the loader is called):
  - the flag --open-heldback-once is given,
  - results/heldback2_go.txt exists (made by the person who runs it, only after the owner's written yes; this program
    never makes it),
  - results/heldback2_run_started.txt and results/heldback2_results.json do not exist (no second run),
  - this file's SHA-256 is written in HELDBACK2-PLAN.md,
  - src/heldback2_core.py, src/sheet_core.py, src/loader.py, data/holdout.json, the transliteration file,
    data/structure/bifolios.tsv, results/heldback_reserve.json and results/heldback2_proof.json have the SHA-256 values
    frozen below (so "open pages" still means the open pages of 27 December 2026: the first plan's leaves are not yet
    re-labelled as used),
  - the first plan's run has finished: results/heldback_run_started.txt and results/heldback_results.json exist, and
    the results file was written no more than MAX_GAP_MINUTES ago (the same sitting),
  - logs/heldback_access.log has exactly 8 lines: the 7 setup lines of 24 December 2026, unchanged, and one line
    from the first plan's run.
This program never opens or reads results/heldback_results.json beyond taking its SHA-256 (a fingerprint that says
nothing about what is inside), which it records so anyone can later check the file was not changed.

Then it writes the start time to results/heldback2_run_started.txt, loads the held-back leaves ONCE through
loader.load(which="heldback", reason=...) (one more line in the access log, the 9th), drops the 4 reserve leaves before
any statistic, runs the KEPT tests, writes results/heldback2_results.json, and prints only "done" (or an error type and
line number, with no data).
No word is given a meaning. Nothing here decodes anything.
"""
import argparse
import datetime
import hashlib
import json
import sys
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import HOLDOUT, ROOT, ZL, glyphs, load  # noqa: E402
import heldback2_core as core  # noqa: E402

# ----------------------------------------------------------------------------------------------- frozen settings
SHUFFLES = 10000
SEED = 20261229
# The tests kept by the power gate on the fake sets (results/heldback2_gate_final.json "kept"; H1b dropped after the
# matched-block check in results/heldback2_option3.json). Holm runs over exactly these.
KEPT = ["H1a", "T2", "T3", "T4", "T5", "T7", "T8"]
# The "open size" of each kept test, for the half-size rule of "not confirmed": the median effect on the 100 power
# fake sets (effects are in results/heldback2_proof_part_power_*.json).
OPEN_SIZE = {"H1a": 0.7532, "T2": 0.2843, "T3": 0.1047, "T4": 0.5624, "T5": 0.0674, "T7": 0.1528,
             "T8": 0.2961}
MAX_GAP_MINUTES = 60
SETUP_LOG_LINES = 7
SETUP_LOG_SHA = "a75ad2a20314d15d3f0c532e23176a1b2d3f5699d41a42257926f94e80aa846c"   # the first 7 lines, as text
FIRST_RUN_MARK = "HELDBACK-PLAN one-time run of src/heldback_run.py"
FROZEN = {
    "src/heldback2_core.py": "702f7e70f5540882295e699123cedd704410a16fbf9d5b08c6583a6174484b77",
    "src/sheet_core.py": "205364888eb4e14f1832f4aeb626afb2755020e756b9f14fbb5be7f7d63249ef",
    "src/loader.py": "a9f70aab54527d3f1601826ffde2f0e4e8f6f1cd1b357642f4e53f8261dfe9ea",
    "data/holdout.json": "315d8c4ec523a766a13b81f798f19c9cbaa346c71fe81301f3911f014ddbf40e",
    "data/transliteration/ZL3b-n.txt": "bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc",
    "data/structure/bifolios.tsv": "8f336511dafbd9604e7838bb9f4a1c2a8f27505c412c1961bd18c4fc1adcbf30",
    "results/heldback_reserve.json": "966e5bf3e6ef7311315f41db88163057dac27e7c2685cb1174cbd0337a316bfe",
    "results/heldback2_proof.json": "5622e71013c5c0571c342a01f02e2aa834abf245bba8c8ac7aa1fc3b433d6505",
    "results/heldback2_gate_final.json": "5b760f9d59eaac7d9571c0bf553e89764a09bc876f313443adf863b99fca3281",
}
PLAN = ROOT / "HELDBACK2-PLAN.md"
RESULTS = ROOT / "results"
GO = RESULTS / "heldback2_go.txt"
STARTED = RESULTS / "heldback2_run_started.txt"
REAL_OUT = RESULTS / "heldback2_results.json"
FIRST_STARTED = RESULTS / "heldback_run_started.txt"
FIRST_OUT = RESULTS / "heldback_results.json"
ACCESS_LOG = ROOT / "logs/heldback_access.log"
RESERVE_FILE = RESULTS / "heldback_reserve.json"
TSV = ROOT / "data/structure/bifolios.tsv"
REAL_REASON = "HELDBACK2-PLAN one-time second run of src/heldback2_real.py, frozen code sha256 {sha}"


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def real_guards(args, me):
    problems = []
    if not args.open_heldback_once:
        problems.append("the flag --open-heldback-once was not given")
    if not GO.exists():
        problems.append("results/heldback2_go.txt does not exist; the owner has not said yes")
    if problems:                                       # stop here: no other file is even read
        return problems
    if STARTED.exists() or REAL_OUT.exists():
        problems.append("a HELDBACK2 run was already started (heldback2_run_started.txt or heldback2_results.json)")
    if not PLAN.exists() or me not in PLAN.read_text(encoding="utf-8"):
        problems.append("this file's SHA-256 is not written in HELDBACK2-PLAN.md")
    for rel, want in FROZEN.items():
        path = ROOT / rel
        if want is None or not path.exists() or sha256(path) != want:
            problems.append(f"{rel} is missing or differs from its frozen SHA-256")
    if not FIRST_STARTED.exists() or not FIRST_OUT.exists():
        problems.append("the first plan's run has not finished (heldback_run_started.txt / heldback_results.json)")
    else:
        age = (datetime.datetime.now().timestamp() - FIRST_OUT.stat().st_mtime) / 60
        if age > MAX_GAP_MINUTES or age < 0:
            problems.append(f"the first plan's results file is {age:.0f} minutes old; HELDBACK2 must run in the same "
                            f"sitting (within {MAX_GAP_MINUTES} minutes)")
    lines = ACCESS_LOG.read_text(encoding="utf-8").splitlines() if ACCESS_LOG.exists() else []
    if len(lines) != SETUP_LOG_LINES + 1:
        problems.append(f"logs/heldback_access.log has {len(lines)} lines, not 8 (7 setup + the first plan's run)")
    else:
        setup = "\n".join(lines[:SETUP_LOG_LINES]) + "\n"
        if hashlib.sha256(setup.encode("utf-8")).hexdigest() != SETUP_LOG_SHA:
            problems.append("the 7 setup lines of logs/heldback_access.log have changed")
        if FIRST_RUN_MARK not in lines[SETUP_LOG_LINES]:
            problems.append("line 8 of logs/heldback_access.log is not the first plan's run")
    if not KEPT or set(OPEN_SIZE) != set(KEPT):
        problems.append("the kept tests or their open sizes are not frozen")
    return problems


def pipeline(fresh, ref, table, shuffles, seed, late=None):
    """The one computation, shared by the real run and the fake test entry point."""
    old = core.LATE_SHEETS
    if late is not None:
        core.LATE_SHEETS = late
    try:
        res = core.run_all(fresh, ref, table, glyphs, shuffles, seed, tests=core.CANDIDATES)
    finally:
        core.LATE_SHEETS = old
    verdicts = core.verdicts(res, KEPT, OPEN_SIZE)
    for t in core.CANDIDATES:                    # dropped tests: a number only, no grade, outside Holm
        if t not in KEPT:
            verdicts[t] = {"p": res[t]["p"], "p Holm": None,
                           "verdict": "cannot tell (under the power bar, fixed in advance; number is exploratory)"}
    return {"tests kept": KEPT, "results": res, "holm and verdicts": verdicts}


def describe(pages):
    out = []
    for p in pages:
        out.append({"page": p.name, "leaf": p.leaf, "section": p.section, "language": p.language, "hand": p.hand,
                    "paragraph words": sum(len(l.words) for l in p.lines if l.kind[:1] == "P"),
                    "label words": sum(len(l.words) for l in p.lines if l.kind[:1] == "L"),
                    "ring words": sum(len(l.words) for l in p.lines if l.kind[:1] in "CR")})
    return out


def jsonable(x):
    import numpy as np
    if isinstance(x, dict):
        return {str(k): jsonable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [jsonable(v) for v in x]
    if isinstance(x, np.floating):
        return float(x)
    if isinstance(x, np.integer):
        return int(x)
    if isinstance(x, np.bool_):
        return bool(x)
    return x


def real_run(args):
    me = sha256(__file__)
    problems = real_guards(args, me)
    if problems:
        raise SystemExit("REFUSED, nothing loaded:\n- " + "\n- ".join(problems))
    start = now()
    first_sha = sha256(FIRST_OUT)
    STARTED.write_text(f"start {start}\nscript sha256 {me}\nfirst plan results sha256 {first_sha}\n",
                       encoding="utf-8", newline="\n")
    reserve = set(json.loads(RESERVE_FILE.read_text(encoding="utf-8"))["reserve leaves"])
    opened = set(json.loads(RESERVE_FILE.read_text(encoding="utf-8"))["opened leaves"])
    pages = load(which="heldback", reason=REAL_REASON.format(sha=me))
    fresh = [p for p in pages if p.leaf not in reserve]          # reserve leaves dropped before any statistic
    del pages
    if {p.leaf for p in fresh} != opened:
        raise RuntimeError("the opened leaves differ from results/heldback_reserve.json")
    ref = load()                                                 # open pages only (holdout.json checked unchanged)
    table = core.read_table(TSV)
    body = pipeline(fresh, ref, table, SHUFFLES, SEED)
    out = {"what": "HELDBACK2-PLAN.md one-time second run on the 21 leaves opened by the first plan's run",
           "mode": "real", "start time": start, "end time": now(), "script sha256": me,
           "plan sha256": sha256(PLAN), "first plan results sha256 (not read)": first_sha,
           "frozen files": {rel: sha256(ROOT / rel) for rel in FROZEN},
           "reserve leaves (dropped before any statistic)": sorted(reserve),
           "settings": {"shuffles": SHUFFLES, "seed": SEED, "kept": KEPT, "open size": OPEN_SIZE,
                        "alpha": core.ALPHA},
           "pages": describe(fresh), **body}
    REAL_OUT.write_text(json.dumps(jsonable(out), indent=1) + "\n", encoding="utf-8", newline="\n")
    print("done")


def fake_run(args):
    import heldback2_fake as hf                                  # fake sets come from OPEN pages only
    fresh, ref, table, late, desc = hf.build(args.seed, args.mode)
    body = pipeline(fresh, ref, table, args.shuffles, SEED + args.seed, late=late)
    out = {"what": "HELDBACK2 run script on a FAKE set drawn from open leaves (test only)", "mode": args.mode,
           "seed": args.seed, "fake set": desc, "script sha256": sha256(__file__), "pages": describe(fresh), **body}
    path = RESULTS / f"heldback2_fake_{args.mode}_{args.seed}.json"
    path.write_text(json.dumps(jsonable(out), indent=1) + "\n", encoding="utf-8", newline="\n")
    for t, v in body["holm and verdicts"].items():
        holm_p = "-" if v["p Holm"] is None else f"{v['p Holm']:.5f}"
        print(t, f"p {v['p']:.5f}", f"Holm {holm_p}", v["verdict"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", choices=("fake", "real"), required=True)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--mode", choices=("power", "null"), default="power")
    ap.add_argument("--shuffles", type=int, default=SHUFFLES)
    ap.add_argument("--open-heldback-once", action="store_true")
    args = ap.parse_args()
    if args.set == "fake":
        fake_run(args)
        return
    try:
        real_run(args)
    except SystemExit:
        raise
    except Exception as e:                                      # no data in the message
        tb = traceback.extract_tb(e.__traceback__)[-1]
        print(f"error {type(e).__name__} at line {tb.lineno}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
