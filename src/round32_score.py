"""Round 32, step 2: ask the line habit of real ciphers. Nothing here reads the manuscript.

    cd C:/projects/voynich
    python -I src/round32_score.py proof                # known books only -> results/round32_proof.json
    python -I src/round32_score.py --run-round-32-once  # THE run. Only after ROUND32-PLAN.md is published

The checks and the pass rules are those of Round 29 (src/fakebooks_score.py), imported unchanged; that file imports the
measuring programs of the two held-back plans, also unchanged. The cipher books are locked until the published plan
holds the fingerprints of this file, of src/round32_make.py and of the list of books, and no earlier run is on record.
"""
import json
import math
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fakebooks_read as fr  # noqa: E402
import fakebooks_score as fs  # noqa: E402
import heldback_run as h1  # noqa: E402
import round32_make as mk  # noqa: E402
from loader import ROOT  # noqa: E402

RES = ROOT / "results"
PLAN = ROOT / "ROUND32-PLAN.md"
STARTED, RESULT, PROOF = RES / "round32_run_started.txt", RES / "round32_results.json", RES / "round32_proof.json"
FROZEN = {"src/fakebooks_score.py": "ae251341979f9f8d95fc7b2520a7dec5fc36f99ef0dcb6bcb6f4d6afc5712a9e",
          "src/fakebooks_read.py": "4a73611a62c869d6313ecd73c8b6bc0525570b45b970010d1a1010d7486a7475"}
KINDS = ("lexxx_reset", "lexxx_noreset", "coforfe_reset", "coforfe_noreset", "coforfe_nofill_reset",
         "coforfe_nofill_noreset", "naibbe_ordinary", "coforfe_rule")
DECIDE = ("lexxx_reset", "coforfe_reset", "coforfe_nofill_reset")       # the makers' own ciphers, reset on
SPELLING = ("coforfe_reset", "coforfe_noreset")                         # the only ones whose words remember a stretch of text
_open = False


def link(pages):
    """The tie between neighbouring words, in bits above the same words shuffled in their page: inside lines, and from
    the last word of a line to the first of the next line in the paragraph. Measured by the first plan's own code."""
    m3, m4, ends = h1.TieText(pages).m3_m4(1)
    return {"inside a line": round(m3, 4), "over the line break": None if math.isnan(m4) else round(m3 * m4, 4),
            "line breaks": ends}


def measure(pages, spelling=False):
    got = fs.measure(pages, ["P3"], part=True)              # every page the cipher fills
    answers = {"P3": fs.answer("P3", got["P3"], part=True)}
    if spelling:
        got.update(fs.measure(pages, ["P4"]))               # the 21 leaves, against the fresh-page range
        answers["P4"] = fs.answer("P4", got["P4"])
    return {"answers": answers, "checks": got, "link": link(pages)}


def score(kind, n):
    if not _open:
        raise PermissionError("the cipher books are locked until the plan is published")
    return {"kind": kind, "book": n, **measure(mk.load(kind, n), kind in SPELLING)}


def readable():
    """{kind: True if all its books read back at 95% or more from the text and the key alone}"""
    d = json.loads((mk.OUT / "readback.json").read_text(encoding="utf-8"))
    return {k: all(r["letters right"] >= mk.READABLE for r in d[k]) for k in KINDS}


def verdict(table):
    ok = readable()
    shown = [k for k in DECIDE if ok[k] and table[k]["P3"].count("shown") >= 4]
    return {"verdict": "nothing" if shown else "cannot tell", "shown by": shown,
            "cannot be read back, so not counted": [k for k in DECIDE if not ok[k]],
            "with the rule added": table["coforfe_rule"]["P3"].count("shown")}


# ------------------------------------------------------------------------------------------------ proof on known books
def deal(lines):
    return fr.as_pages(dict(zip(mk.places(), lines)))


def latin_lines(rng):
    words, lines = mk.plain_words("latin_1484_travel"), []
    while words:
        k = rng.randint(7, 11)
        lines.append(words[:k])
        words = words[k:]
    return lines


def avoid(lines, share, rng):
    """Plant the habit: a line that would start like the line above swaps its first word with another of its own words."""
    out = [list(l) for l in lines]
    for above, ws in zip(out, out[1:]):
        if ws[0][0] == above[0][0] and rng.random() < share:
            other = [i for i, w in enumerate(ws) if w[0] != ws[0][0]]
            if other:
                i = rng.choice(other)
                ws[0], ws[i] = ws[i], ws[0]
    return out


def short(m):
    return {"answer": m["answers"]["P3"], "line habit": m["checks"]["P3"]["value"], "range": m["checks"]["P3"]["95% range"],
            "line pairs": m["checks"]["P3"]["pairs"], **m["link"]}


def proof():
    was = {(b["maker"], b["seed"]): b["checks"] for b in
           json.loads((RES / "round29_results.json").read_text(encoding="utf-8"))["books"]}
    out = {"Round 29 values again": {}, "Latin in its own lines of 7 to 11 words, 5 books": {}}
    for maker, seed in (("skribe_odd", 1), ("skribe_odd", 2), ("linemaker2", 1), ("linemaker2", 2)):
        pages, part = fr.load_book(maker, seed), maker in fs.PART
        got = fs.measure(pages, ["P3", "P4"], part)
        out["Round 29 values again"][f"{maker}/{seed}"] = {
            h: {"recorded": was[maker, seed][h]["value"], "now": got[h]["value"]} for h in got}
        out["Round 29 values again"][f"{maker}/{seed}"]["link"] = link(pages)
    for name, share in (("as it is", 0.0), ("half of the repeats avoided", 0.5), ("all repeats avoided", 1.0)):
        rows = []
        for n in range(1, 6):
            rng = random.Random(3200 + n)
            rows.append(short(measure(deal(avoid(latin_lines(rng), share, rng)))))
        out["Latin in its own lines of 7 to 11 words, 5 books"][name] = rows
    words = [w for p in fr.load_book("linemaker2", 1) for l in p.lines for w in l.words]
    random.Random(32).shuffle(words)
    it, shape = iter(words), [[l["count"] for l in fr.paragraph_lines(p)] for p in fr.layout() if p["language"] in ("A", "B")]
    out["our line maker, every word shuffled"] = short(measure(deal([[next(it) for _ in range(k)] for pg in shape for k in pg])))
    out["read back"] = {"bar": mk.READABLE, "readable": readable(), **json.loads((mk.OUT / "readback.json").read_text(encoding="utf-8"))}
    try:
        score("lexxx_reset", 1)
    except PermissionError:
        out["the lock held"] = True
    return out


# ------------------------------------------------------------------------------------------------ the one run
def guards():
    if not PLAN.exists():
        return ["ROUND32-PLAN.md is not there"]
    text = PLAN.read_text(encoding="utf-8")
    bad = [f"the plan does not hold the line '{w}'" for w in ("Status: published", "Plan id: ROUND32")
           if w not in text.splitlines()]
    for f in ("src/round32_score.py", "src/round32_make.py", "data/outside/fakebooks32/list.json"):
        if fr.sha(ROOT / f) not in text:
            bad.append(f"the fingerprint of {f} is not in the plan")
    listed = json.loads((mk.OUT / "list.json").read_text(encoding="utf-8"))
    bad += [f"{b} is not the listed book" for b, want in listed["books"].items() if fr.sha(mk.OUT / b) != want]
    if listed["readback.json"] != fr.sha(mk.OUT / "readback.json") or listed["layout.json"] != fr.sha(fr.LAYOUT):
        bad.append("the reading-back file or the page shape is not the listed one")
    if set(listed["books"]) != {f"{k}/text_{n}.tsv" for k in KINDS for n in range(1, 6)}:
        bad.append("the list does not hold the 40 books")
    if STARTED.exists() or RESULT.exists():
        bad.append("Round 32 was already run")
    return bad


def main():
    global _open
    if sys.argv[1:] not in (["proof"], ["--run-round-32-once"]):
        raise SystemExit("say proof or --run-round-32-once")
    fs.check_frozen()
    wrong = [f for f, want in FROZEN.items() if fr.sha(ROOT / f) != want]
    if wrong:
        raise SystemExit(f"not the frozen files: {wrong}")
    import runlog
    if sys.argv[1] == "proof":
        with runlog.start(kind="build", seed=3200, reason="Round 32 proof on known books, no manuscript text is read") as run:
            PROOF.write_text(json.dumps(h1.jsonable(proof()), indent=1), encoding="utf-8", newline="\n")
            run.result(PROOF)
        return
    problems = guards()
    if problems:
        raise SystemExit("refused: " + "; ".join(problems))
    with runlog.start(kind="test", plan="ROUND32-PLAN.md", seed=fs.SEED2, real=False) as run:
        STARTED.write_text(runlog.now().isoformat(timespec="seconds") + "\n", encoding="utf-8")
        _open = True
        rows = []
        for k in KINDS:
            rows += [score(k, n) for n in range(1, 6)]
            print(k, "done", flush=True)
        table = {k: {h: [r["answers"][h] for r in rows if r["kind"] == k] for h in (("P3", "P4") if k in SPELLING else ("P3",))}
                 for k in KINDS}
        out = {"plan": fr.sha(PLAN), "line habit": verdict(table), "answers": table, "books": rows}
        RESULT.write_text(json.dumps(h1.jsonable(out), indent=1), encoding="utf-8", newline="\n")
        run.result(RESULT)
        run.counted_tests = sum(len(v) for t in table.values() for v in t.values())
        run.verdicts = {"a line avoids the first sign of the line above": out["line habit"]["verdict"]}


if __name__ == "__main__":
    main()
