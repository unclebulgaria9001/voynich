"""Round 59: could one sign stand for one letter, under five ways of cutting the signs? Once on each typed copy. It refuses to start until both plans are public.

    python -I src/round59_run.py --first-copy-once          # ROUND59-PLAN.md
    python -I src/round59_run.py --second-copy-once         # ROUND59-SECOND-COPY-PLAN.md; also gives the verdict

No figure is shown before both copies are done. No word is printed or stored: only the figures of src/round59_letters.py.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import book  # noqa: E402
import round38_run as r38  # noqa: E402
import round38_second as r38b  # noqa: E402
import round59_letters as letters  # noqa: E402
import runlog  # noqa: E402

ROOT, SEED = runlog.ROOT, 20261259
FIRST, SECOND = "--first-copy-once", "--second-copy-once"
WAYS = {FIRST: ("ZL3b", "ROUND59-PLAN.md", "ROUND59", "results/round59/first_copy.json"),
        SECOND: ("IT2a", "ROUND59-SECOND-COPY-PLAN.md", "ROUND59-SECOND-COPY", "results/round59/second_copy.json")}
VERDICT = "results/round59/result.json"
FROZEN = ("src/round59_run.py", "src/round59_letters.py", "results/round59/books.json", "results/round59/marks.json", "results/round59/forecast.json",
          "src/round34_core.py", "src/round38_proof.py", "src/round38_run.py", "src/round38_second.py", "src/round38_core.py", "src/book.py", "src/loader.py", "src/runlog.py",
          "data/outside/fakebooks/layout.json")


def verdict(a, b, m, place="mark, at place"):
    """{way: what both typed copies say}. If they differ, the weaker one counts."""
    out = {}
    for way in letters.CUTS:
        out[way] = letters.SAID[min(letters.SAID.index(letters.says(c[way], m, place)) for c in (a, b))]
    return out


def lines_of(pages):
    """Lines of paragraph text without the 4 sealed leaves. A word with an unreadable sign breaks the line in two."""
    out = []
    for p in pages:
        if p.leaf in r38.core.SEALED:
            continue
        for l in p.lines:
            if l.kind[0] != "P":
                continue
            part = [[]]
            for w in l.words:
                if re.fullmatch("[a-z]+", w or ""):
                    part[-1].append(w)
                elif w:
                    part.append([])
            out += [x for x in part if x]
    return out


def measure(lines):
    return {way: {s: letters.figures(letters.cut_book(lines, way), s) for s in letters.SPACES} for way in letters.CUTS}


def problems(ways):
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
    return bad


def run_once(way, read=book.read, start=runlog.start, ways=WAYS, verdict_file=VERDICT):
    bad = problems(ways)
    copy, plan, _, result = ways[way]
    first = ROOT / ways[FIRST][3]
    if (ROOT / result).exists():
        bad.append(f"{copy} was already run")
    if way == SECOND and not first.exists():
        bad.append("the first copy comes first")
    if bad:
        raise SystemExit("refused: " + "; ".join(bad))
    pages = [p for p in r38.PAGES if way == FIRST or p != r38b.GONE]
    reads = dict(pages=pages, copy=copy, line_kinds="all", loose_text=False, spaces="split", give="words")
    with start(kind="test", plan=plan, seed=SEED, real=True, reads=reads) as run:
        got = read(purpose="test", why=plan, **reads)
        score = measure(lines_of(got))
        with run.result(result).open("x", encoding="utf-8", newline="\n") as f:
            json.dump({"plan": plan, "plan fingerprint": runlog.fingerprint(ROOT / plan), "book": copy, **score}, f, indent=1)
        run.reported_figures = len(score) * len(letters.SPACES)
        if way == FIRST:
            run.counted_tests, run.verdicts = 0, {}
            return "the first copy is done; run the second"
        a = json.loads(first.read_text(encoding="utf-8"))
        m = json.loads((ROOT / "results/round59/marks.json").read_text(encoding="utf-8"))
        said = {**verdict(a, score, m), **{f"Latin: {k}": v for k, v in verdict(a, score, m, "mark, at place, Latin").items()}}
        out = {"verdicts": said, "mark": m["mark"], "mark, at place": m["mark, at place"], "mark, at place, Latin": m["mark, at place, Latin"], "mark, alphabetical": m["mark, alphabetical"], "scores": [{k: x[k] for k in score} for x in (a, score)]}
        with run.result(verdict_file).open("x", encoding="utf-8", newline="\n") as f:
            json.dump(out, f, indent=1)
        run.counted_tests, run.verdicts = len(out["verdicts"]), out["verdicts"]
        return out


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in WAYS:
        raise SystemExit(__doc__)
    print(json.dumps(run_once(sys.argv[1]), indent=1))
