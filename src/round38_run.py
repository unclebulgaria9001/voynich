"""Round 38, the message finder on the manuscript: ONE run on each typed copy. It refuses to start until both plans are published.

    python -I src/round38_run.py --first-copy-once          # ROUND38-PLAN.md
    python -I src/round38_run.py --second-copy-once         # ROUND38-SECOND-COPY-PLAN.md; also gives the verdict of the round

The door (src/book.py) allows one plan one set of read settings, so each copy has its own plan. No verdict is given, and no
figure is shown, before both copies are done. No word is printed or stored.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import book  # noqa: E402
import round38_core as core  # noqa: E402
import runlog  # noqa: E402

ROOT = runlog.ROOT
SEED = 20261238
WAYS = {"--first-copy-once": ("ZL3b", "ROUND38-PLAN.md", "ROUND38", "results/round38/first_copy.json"),
        "--second-copy-once": ("IT2a", "ROUND38-SECOND-COPY-PLAN.md", "ROUND38-SECOND-COPY", "results/round38/second_copy.json")}
VERDICT = "results/round38/result.json"
PAGES = [p["name"] for p in json.loads((ROOT / "data/outside/fakebooks/layout.json").read_text(encoding="utf-8"))["pages"] if p["leaf"] not in core.SEALED]
FROZEN = ("src/round38_run.py", "src/round38_core.py", "src/round38_proof.py", *core.FROZEN, "src/round34_books.py", "src/book.py", "src/loader.py",
          "src/runlog.py", "data/outside/fakebooks/layout.json", "results/round38/books_0.jsonl", "results/round38/books_1.jsonl", "results/round38/proof.json")


def problems(ways=WAYS):
    """Everything that is wrong before a word is read, in either plan. Empty means a run may start."""
    bad = []
    for copy, plan, name, _ in ways.values():
        path = ROOT / plan
        if not path.is_file():
            return [f"{plan} is not there"]
        text = path.read_text(encoding="utf-8")
        bad += [f"{plan} does not hold the line '{w}'" for w in ("Status: published", f"Plan id: {name}", f"Seed: {SEED}") if w not in text.splitlines()]
        bad += [f"the fingerprint of {f} is not in {plan}" for f in FROZEN if runlog.fingerprint(ROOT / f) not in text]
        if book.source(copy)["fingerprint"] not in text:
            bad.append(f"the fingerprint of {copy} is not in {plan}")
    if core.fd.prints() != core.FROZEN:
        bad.append("the finder is not the frozen one")
    return bad


def run_once(way, read=book.read, start=runlog.start, ways=WAYS, verdict_file=VERDICT):
    bad = problems(ways)
    copy, plan, name, result = ways[way]
    if (ROOT / result).exists():
        bad.append(f"{copy} was already run")
    second = way == "--second-copy-once"
    first = ROOT / ways["--first-copy-once"][3]
    if second and not first.exists():
        bad.append("the first copy comes first")
    if bad:
        raise SystemExit("refused: " + "; ".join(bad))
    reads = dict(pages=PAGES, copy=copy, line_kinds="all", loose_text=False, spaces="split", give="words")
    with start(kind="test", plan=plan, seed=SEED, real=True, reads=reads) as run:
        got = core.look(read(purpose="test", why=plan, **reads), copy)
        with run.result(result).open("x", encoding="utf-8", newline="\n") as f:
            json.dump({"plan": plan, "plan fingerprint": runlog.fingerprint(ROOT / plan), **got}, f, indent=1)
        run.reported_figures = 5
        if not second:
            run.counted_tests, run.verdicts = 0, {}
            return "the first copy is done; run the second"
        both = [json.loads(first.read_text(encoding="utf-8")), got]
        out = {"verdict": core.together(*both), "each copy says": [g["answer"] for g in both]}
        with run.result(verdict_file).open("x", encoding="utf-8", newline="\n") as f:
            json.dump(out, f, indent=1)
        run.counted_tests, run.verdicts = 1, {"is there a message of a kind the finder knows": out["verdict"]}
        return out | {"copies": both}


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in WAYS:
        raise SystemExit(__doc__)
    print(json.dumps(run_once(sys.argv[1]), indent=1))
