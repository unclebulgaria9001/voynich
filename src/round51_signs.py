"""Round 51, the second measure: are the two halves' word graphs still alike once the known habit between signs is taken out?

    python -I src/round51_signs.py test    # the self test
    python -I src/round51_signs.py 0|1|more

In the manuscript the last sign of a word goes with the first sign of the next. That habit alone would make two halves alike with no
message behind it. So here "chance" for a pair of words also knows how often a word ending in the one sign stands before a word starting
with the other. What is left over is about the words themselves. Made-up books only; results/round51/signs_*.jsonl.
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round48_books as b  # noqa: E402
import round51_proof as r51  # noqa: E402


def beyond_signs(C, last, first):
    """How far each count lies from what the two words and their touching signs explain."""
    L = (np.asarray(last)[:, None] == np.unique(last)[None]).astype(float)       # word by last sign
    F = (np.asarray(first)[:, None] == np.unique(first)[None]).astype(float)
    E = np.ones_like(C)
    for _ in range(60):                                                          # until row, column and sign-pair sums all agree
        for want, have in ((C.sum(1, keepdims=True), lambda: E.sum(1, keepdims=True)), (C.sum(0, keepdims=True), lambda: E.sum(0, keepdims=True))):
            h = have()
            E = E * np.divide(want, h, out=np.zeros_like(h), where=h > 0)
        want, h = L.T @ C @ F, L.T @ E @ F
        E = E * (L @ np.divide(want, h, out=np.zeros_like(h), where=h > 0) @ F.T)
    return np.clip((C - E) / np.sqrt(E + 1), -4, 4)


def alike(pages):
    top = [w for w, _ in Counter(w for _, ls in pages for ws in ls for w in ws if w != "?").most_common(r51.SIZE)]
    at = {w: i for i, w in enumerate(top)}
    G = []
    for half in r51.halves(pages):
        C = np.zeros((len(at), len(at)))
        for lines in half:
            for ws in lines:
                for x, y in zip(ws, ws[1:]):
                    if x in at and y in at:
                        C[at[x], at[y]] += 1
        G.append(beyond_signs(C, [w[-1] for w in top], [w[0] for w in top]))
    A, B = G
    return round(float((A * B).sum() / np.sqrt((A ** 2).sum() * (B ** 2).sum())), 4)


def test():
    """Words put together by the touching signs alone must come out near 0; the same with a word habit on top must not."""
    rng = np.random.default_rng(1)
    words = [a + str(i) + z for i, (a, z) in enumerate((a, z) for a in "abcde" for z in "vwxyz" for _ in range(4))]
    fits = {(z, a): rng.gamma(.5) for z in "vwxyz" for a in "abcde"}
    out = {}
    for name, habit in (("signs only", 0), ("signs and words", 1)):
        own = 1 + habit * 3 * (rng.random((100, 100)) < .1)
        P = np.array([[fits[x[-1], y[0]] for y in words] for x in words]) * own
        P /= P.sum(1, keepdims=True)
        pages = []
        for _ in range(100):
            lines = []
            for _ in range(20):
                i, ws = rng.integers(100), []
                for _ in range(10):
                    ws.append(words[i])
                    i = rng.choice(100, p=P[i])
                lines.append(ws)
            pages.append(("A", lines))
        out[name] = (alike(pages), r51.found(pages, 1)[1])
    print("(signs taken out, as it is):", out)
    assert abs(out["signs only"][0]) < .05 < .3 < out["signs only"][1] and out["signs and words"][0] > .2


def run(jobs, path):
    done = {json.loads(x)["book"] for x in path.read_text().splitlines()} if path.exists() else set()
    with path.open("a", encoding="utf-8", newline="") as f:
        for name, make in jobs:
            if name not in done:
                f.write(json.dumps({"book": name, "alike": alike(r51.pages_of(b.typed(make(), name, "first")))}) + chr(10))
                f.flush()


if __name__ == "__main__":
    if sys.argv[1] == "test":
        test()
    elif sys.argv[1] == "more":
        run(r51.more(), r51.OUT / "signs_more.jsonl")
    else:
        names = [g["book"] for g in b.fd.read_lines(b.proof.BOOKS[int(sys.argv[1])])]
        run(((n, lambda n=n: b.changed(b.rows(n), b.COPYING, 0, n)) for n in names), r51.OUT / f"signs_{sys.argv[1]}.jsonl")
