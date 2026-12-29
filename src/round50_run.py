"""Round 50: is there order along a hidden path in the book? Once on each typed copy. It refuses to start until both plans are public.

    python -I src/round50_run.py --first-copy-once          # ROUND50-PLAN.md
    python -I src/round50_run.py --second-copy-once         # ROUND50-SECOND-COPY-PLAN.md; also gives the verdicts

No figure is shown before both copies are done. No word is printed or stored: only the figures of src/round50_paths.py.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import book  # noqa: E402
import round34_core as r34  # noqa: E402
import round38_run as r38  # noqa: E402
import round38_second as r38b  # noqa: E402
import round50_paths as paths  # noqa: E402
import runlog  # noqa: E402

ROOT, SEED = runlog.ROOT, paths.SEED
FIRST, SECOND = "--first-copy-once", "--second-copy-once"
WAYS = {FIRST: ("ZL3b", "ROUND50-PLAN.md", "ROUND50", "results/round50/first_copy.json"),
        SECOND: ("IT2a", "ROUND50-SECOND-COPY-PLAN.md", "ROUND50-SECOND-COPY", "results/round50/second_copy.json")}
VERDICT = "results/round50/result.json"
FROZEN = ("src/round50_run.py", "src/round50_paths.py", "src/round50_trial.py", "results/round50/first_check.json", "results/round50/marks.json", "results/round50/check.json", "results/round50/books.json",
          "src/round53_joined.py", "src/round55_hide.py", "src/round55_fresh.py", "src/round56_pairs.py",
          "src/round52_strips.py", "src/round46_make3.py", "src/round46_make.py", "src/round51_proof.py", "src/round48_books.py",
          "src/round36_finder_text.py", "src/round34_core.py", "src/round38_run.py", "src/round38_second.py", "src/round38_core.py",
          "src/book.py", "src/loader.py", "src/runlog.py", "data/outside/fakebooks/layout.json")


def says(figure, mark):
    return "cannot tell" if figure is None else "lead" if figure > mark else "nothing"


def verdicts(a, b, marks, check):
    """For each path: both typed copies must say the same, or it is cannot tell. A kind of message is ruled out if a path that covers it says nothing
    and no path that covers it says lead. If the finder failed its trial there is no verdict but cannot tell."""
    ways = {}
    for m, x in marks.items():
        one, two = says(a[m], x["mark"]), says(b[m], x["mark"])
        ways[m] = one if one == two and check["passes"] else "cannot tell"
    kinds = {}
    for kind, x in check["message"].items():
        got = {ways[m] for m in x["covered by"]}
        kinds[kind] = "still open" if "nothing" not in got or "lead" in got else "ruled out"
    return ways, kinds


def pages_of(pages):
    """[(style, lines of words)] without the 4 sealed leaves. A word with an unreadable sign becomes a gap, and pages
    with no named style are a group of their own, as in the trial."""
    out = [(p.language or "", [["?" if "?" in w else w for w in l.words if w] for l in p.lines if l.kind[0] == "P" and l.words])
           for p in pages if p.leaf not in r38.core.SEALED]
    return [(s, ls) for s, ls in out if ls]


def sizes(pages):
    """How much there was to go by on each path: pairs of common words in the smaller half, and words with a k or t."""
    ways = {"every other": paths.every_other(pages), "down": paths.down(pages), "line starts": paths.line_starts(pages), "bursts": pages}
    out = {m: min(map(len, paths.joined.ready(p)["halves"])) for m, p in ways.items()}
    return {**out, "k or t": sum("k" in w or "t" in w for _, ls in pages for ws in ls for w in ws)}


def problems(ways):
    bad, (marks, check) = [], (json.loads((ROOT / f"results/round50/{f}.json").read_text(encoding="utf-8")) for f in ("marks", "check"))
    if not check["passes"] or {m for x in check["message"].values() for m in x["covered by"]} - set(marks):
        bad.append("the final check on made-up books is missing or was not passed")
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
        pages = pages_of(got if way == FIRST else r34.with_page_facts(got))
        score, went_by = paths.measures(pages), sizes(pages)
        with run.result(result).open("x", encoding="utf-8", newline="\n") as f:
            json.dump({"plan": plan, "plan fingerprint": runlog.fingerprint(ROOT / plan), "book": copy, "went by": went_by, **score}, f, indent=1)
        run.reported_figures = len(score) + len(went_by)
        if way == FIRST:
            run.counted_tests, run.verdicts = 0, {}
            return "the first copy is done; run the second"
        a = json.loads(first.read_text(encoding="utf-8"))
        marks, check = (json.loads((ROOT / f"results/round50/{f}.json").read_text(encoding="utf-8")) for f in ("marks", "check"))
        ways, kinds = verdicts(a, score, marks, check)
        out = {"paths": ways, "kinds of message": kinds, "figures": {m: [a[m], score[m], marks[m]["mark"]] for m in marks}}
        with run.result(verdict_file).open("x", encoding="utf-8", newline="\n") as f:
            json.dump(out, f, indent=1)
        run.counted_tests, run.verdicts = len(ways), ways
        return out


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in WAYS:
        raise SystemExit(__doc__)
    print(json.dumps(run_once(sys.argv[1]), indent=1))
