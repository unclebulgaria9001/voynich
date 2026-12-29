"""Round 47, the first signs of the lines: the ONE run on the manuscript. It refuses to start until ROUND47-PLAN.md is published.

    python -I src/round47_run.py --run-round-47-once

The text comes through src/book.py only. It prints and stores numbers and the verdict. No word and no sign is printed or stored.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import book  # noqa: E402
import round47_core as core  # noqa: E402
import runlog  # noqa: E402
from loader import glyphs  # noqa: E402

ROOT = runlog.ROOT
SEED = 20261247
PLAN, RESULT, MARKS = "ROUND47-PLAN.md", "results/round47/result.json", "results/round47/marks.json"
SEALED = ("f8", "f48", "f49", "f51")
PAGES = [p["name"] for p in json.loads((ROOT / "data/outside/fakebooks/layout.json").read_text(encoding="utf-8"))["pages"] if p["leaf"] not in SEALED]
READS = dict(pages=PAGES, copy="ZL3b", line_kinds="all", loose_text=False, spaces="split", give="words")
FROZEN = ("src/round47_run.py", "src/round47_core.py", "src/round47_books.py", "src/round47_proof.py", "src/book.py", "src/loader.py", "src/runlog.py",
          "data/outside/fakebooks/layout.json", "results/linestarts_describe.json", "results/round47/books_try.jsonl", "results/round47/books_check.jsonl",
          MARKS, "results/round47/proof.json")


def stream(pages):
    """The first sign of every paragraph line. A line whose first sign cannot be read is left out."""
    no = {s: i for i, s in enumerate(core.SIGNS)}
    x, page, start, style = [], [], [], []
    for p in pages:
        if p.leaf in SEALED:
            continue
        fresh = True
        for l in p.lines:
            if l.kind[0] != "P" or not l.words:
                continue
            begins, fresh = bool(l.starts_paragraph) or fresh, False
            sign = no.get((glyphs(l.words[0]) or [""])[0])
            if sign is None and not begins:
                continue
            x.append(no["p"] if sign is None else sign)
            page.append(p.name), start.append(begins), style.append("B" if p.language == "B" else "A")
    return core.Stream(x, page, start, style)


def problems(plan=PLAN, result=RESULT):
    path = ROOT / plan
    if not path.is_file():
        return [f"{plan} is not there"]
    text = path.read_text(encoding="utf-8")
    bad = [f"the plan does not hold the line '{w}'" for w in ("Status: published", "Plan id: ROUND47", f"Seed: {SEED}") if w not in text.splitlines()]
    bad += [f"the fingerprint of {f} is not in the plan" for f in FROZEN if runlog.fingerprint(ROOT / f) not in text]
    if book.source("ZL3b")["fingerprint"] not in text:
        bad.append("the fingerprint of the typed copy is not in the plan")
    if (ROOT / result).exists():
        bad.append("Round 47 was already run")
    return bad


def run_once(read=book.read, start=runlog.start, plan=PLAN, result=RESULT):
    bad = problems(plan, result)
    if bad:
        raise SystemExit("refused: " + "; ".join(bad))
    marks = json.loads((ROOT / MARKS).read_text(encoding="utf-8"))
    with start(kind="test", plan=plan, seed=SEED, real=True, reads=READS) as run:
        s = stream(read(purpose="test", why=plan, **READS))
        got = core.look(s, np.random.default_rng(SEED))
        out = {"plan": plan, "plan fingerprint": runlog.fingerprint(ROOT / plan), "verdict": core.verdict(got, marks),
               "spreads above a writer with only the habit": {k: round(v, 3) for k, v in got.items()}, "marks": marks,
               "lines": len(s.x), "lines read": len(s.free), "gaps between paragraphs": len(s.over)}
        with run.result(result).open("x", encoding="utf-8", newline="\n") as f:
            json.dump(out, f, indent=1)
        run.counted_tests, run.reported_figures = 1, 6
        run.verdicts = {"do the first signs of the lines hold a message of a covered kind": out["verdict"]}
    return out


if __name__ == "__main__":
    if sys.argv[1:] != ["--run-round-47-once"]:
        raise SystemExit(__doc__)
    print(json.dumps(run_once(), indent=1))
