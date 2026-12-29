"""Round 51, the trial: how alike are the word graphs of a book's two halves, at the same number of word pairs for every book?

    python -I src/round51_trial.py score 0|1|more   # the books the marks come from  -> results/round51/trial_*.jsonl
    python -I src/round51_trial.py marks            # one mark for each number of pairs -> results/round51/marks.json
    python -I src/round51_trial.py score 2          # books never scored before
    python -I src/round51_trial.py check            # do the marks hold there?        -> results/round51/check.json

A book with few pairs gives a low score by noise alone. So each half is cut to the same number of pairs, drawn at random, before the
graphs are made; the mean of five draws counts. The habit between touching signs is taken out (round51_signs.py). Made-up books only.
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round48_books as b  # noqa: E402
import round51_proof as r51  # noqa: E402
import round51_signs as signs  # noqa: E402

LEVELS, DRAWS, SEED = (400, 700, 1000, 1500), 5, 20261251          # pairs in each half; above 1500 there were too few made-up books for a mark
COVERED = ("word code", "sign groups, spaces real", "sign groups, spaces ignored", "syllables", "list over lines", "message in filler, 100%")
SHARE, MOST_WRONG = .8, .03            # the mark is this share of the lowest covered book; the check allows this share of covered books under it


def score(pages):
    """{"pairs": pairs of common words in the thinner half, "alike": {level: mean of five draws}}. No word is kept."""
    top = [w for w, _ in Counter(w for _, ls in pages for ws in ls for w in ws if w != "?").most_common(r51.SIZE)]
    at = {w: i for i, w in enumerate(top)}
    halves = [np.array([(at[x], at[y]) for ls in h for ws in ls for x, y in zip(ws, ws[1:]) if x in at and y in at]).reshape(-1, 2) for h in r51.halves(pages)]
    last, first, n = [w[-1] for w in top], [w[0] for w in top], min(map(len, halves))
    rng, out = np.random.default_rng(SEED), {}
    for level in LEVELS:
        if level > n:
            break
        got = []
        for _ in range(DRAWS):
            G = []
            for h in halves:
                C = np.zeros((len(top), len(top)))
                np.add.at(C, tuple(h[rng.choice(len(h), level, replace=False)].T), 1)
                G.append(signs.beyond_signs(C, last, first))
            A, B = G
            got.append(float((A * B).sum() / np.sqrt((A ** 2).sum() * (B ** 2).sum())))
        out[str(level)] = round(float(np.mean(got)), 4)
    return {"pairs": n, "alike": out}


def books(part):
    if part == "more":
        yield from r51.more()
        return
    kinds = defaultdict(list)
    for n, a in sorted(b.proof.truth().items()):
        kinds[b.fd.label(a)].append(n)
    for ns in kinds.values():
        for n in ns[int(part)::3]:
            yield n, lambda n=n: b.changed(b.rows(n), b.COPYING, 0, n)


def run(part):
    path = r51.OUT / f"trial_{part}.jsonl"
    done = {json.loads(x)["book"] for x in path.read_text(encoding="utf-8").splitlines()} if path.exists() else set()
    ans = b.proof.truth()
    with path.open("a", encoding="utf-8", newline="") as f:
        for name, make in books(part):
            if name not in done:
                a = ans.get(name)
                kind = ("word code" if a is None else b.fd.label(a))
                f.write(json.dumps({"book": name, "message": a is None or a["message"], "kind": kind, **score(r51.pages_of(b.typed(make(), name, "first")))}) + chr(10))
                f.flush()


def load(*parts):
    return [json.loads(x) for p in parts for x in (r51.OUT / f"trial_{p}.jsonl").read_text(encoding="utf-8").splitlines()]


def marks():
    got, out = load("0", "1", "more"), {}
    for level in map(str, LEVELS):
        yes = [g["alike"][level] for g in got if g["kind"] in COVERED and level in g["alike"]]
        no = [g["alike"][level] for g in got if not g["message"] and level in g["alike"]]
        out[level] = {"mark": round(SHARE * min(yes), 4), "covered books": len(yes), "lowest covered": min(yes),
                      "books with no message": len(no), "of these under the mark": sum(x < SHARE * min(yes) for x in no)}
    (r51.OUT / "marks.json").write_text(json.dumps(out, indent=1), encoding="utf-8", newline="")
    return out


def check():
    got, m, out = load("2"), json.loads((r51.OUT / "marks.json").read_text(encoding="utf-8")), {}
    for level, x in m.items():
        yes = [g for g in got if g["kind"] in COVERED and level in g["alike"]]
        low = [f'{g["kind"]}: {g["alike"][level]}' for g in yes if g["alike"][level] < x["mark"]]
        out[level] = {"covered books": len(yes), "wrongly under the mark": low, "holds": len(low) <= MOST_WRONG * len(yes),
                      "no message, under the mark": sum(g["alike"][level] < x["mark"] for g in got if not g["message"] and level in g["alike"]),
                      "no message": sum(not g["message"] and level in g["alike"] for g in got)}
    (r51.OUT / "check.json").write_text(json.dumps(out, indent=1), encoding="utf-8", newline="")
    return out


if __name__ == "__main__":
    if sys.argv[1] == "score":
        run(sys.argv[2])
    else:
        print(json.dumps({"marks": marks, "check": check}[sys.argv[1]](), indent=1))
