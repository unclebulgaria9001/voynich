"""Round 36: grade the frozen finder on the 480 sealed books. Run once, after ROUND36-FINDER.md and the finder's answers are public.

    python -I src/round36_grade.py          # opens data/round36_answers/answers.jsonl, writes results/round36_finder/grade.json

It changes nothing in the finder. The marks below are in the published page.
"""
import hashlib
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402
import round36_finder as fd  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results/round36_finder"
GIVEN = "6d6d56ea6cf26abdeb29a40f1baa6c30c3b258b57bcc11f27bca9df0ddb1253b"        # sealed_answers.json, the finder's own answers
LEAST, COUNTS, SEEN = .80, .70, .80                      # the same-words score; the level of simple counts; the share found of a kind
FALSE_ALARMS, WRONG_NO = 12, 12                          # at most this many of 240 each (1 in 20)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def same_words(rows, col):
    """For each message book: its chance to score above a no-message book made of the same kind of words."""
    empty = [r for r in rows if not r[0]["message"]]
    out = []
    for r in rows:
        if r[0]["message"]:
            same = [e for e in empty if fd.stock(e[0]) == fd.stock(r[0])] or empty
            out.append(fd.area([r[col]], [e[col] for e in same]))
    return out


def middle_range(rows, seed=20261236, n=2000):
    """95 in 100 range of the mean, drawing message and no-message books again."""
    rng, yes, no, got = random.Random(seed), [r for r in rows if r[0]["message"]], [r for r in rows if not r[0]["message"]], []
    for _ in range(n):
        got.append(np.mean(same_words(rng.choices(yes, k=len(yes)) + rng.choices(no, k=len(no)), 1)))
    return [round(float(v), 3) for v in np.quantile(got, [.025, .975])]


def main():
    frozen = json.loads((OUT / "frozen.json").read_text(encoding="utf-8"))["files"]
    if sha(OUT / "sealed_answers.json") != GIVEN or any(sha(ROOT / f) != v for f, v in frozen.items()):
        raise SystemExit("refused: the finder or its answers have changed")
    if (OUT / "grade.json").exists():
        raise SystemExit("refused: already graded")
    given = {g["book"]: g for g in json.loads((OUT / "sealed_answers.json").read_text(encoding="utf-8"))}
    surface = {s["book"]: s["surface"] for s in fd.read_lines(OUT / "sealed_scores.jsonl")}
    truth = {a["book"]: a for a in fd.read_lines(ROOT / "data/round36_answers/answers.jsonl")}
    if not set(given) == set(surface) == set(truth) or len(given) != 480:
        raise SystemExit("refused: the book names do not match")
    taught, keys = fd.books(), None
    keys = sorted(taught[0]["surface"])
    names = sorted(given)
    base = fd.straight(np.array([[s["surface"][k] for k in keys] for s in taught]), np.array([float(s["answer"]["message"]) for s in taught]),
                       np.array([[surface[b][k] for k in keys] for b in names]))
    rows = [(truth[b], given[b]["score"], given[b]["answer"], float(v)) for b, v in zip(names, base)]
    table = fd.table(rows)
    score, simple, span, a = float(np.mean(same_words(rows, 1))), float(np.mean(same_words(rows, 3))), middle_range(rows), table["all"]
    passed = {"tells message from no message": score >= LEAST and span[0] > max(COUNTS, simple), "false alarms": a["false alarms"] <= FALSE_ALARMS,
              "wrong 'no message'": a["called no message"] <= WRONG_NO}
    good = [k for k, d in table["message"].items() if d["said message"] >= SEEN * d["books"]]
    out = {"finder, same words": round(score, 3), "95 in 100 range": span, "simple counts, same words": round(simple, 3), "passed": passed,
           "kinds it sees well": good, "table": table}
    with (OUT / "grade.json").open("x", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
