"""Round 51, the proof: can one half of a book find its own words in the other half by the company they keep? Made-up books only.

    python -I src/round51_proof.py 0       # set 0 of Round 38's trial: the mark is chosen here -> results/round51/books_0.jsonl
    python -I src/round51_proof.py 1       # set 1: checked here
    python -I src/round51_proof.py more    # word codes that list every word, and small languages with wandering spelling

The pages are dealt in turn to two halves, inside each writing style. In both halves the 100 commonest words of the WHOLE book become dots.
A line between two dots says how much more often than chance they stand side by side, and which comes first. The spelling is not used.
word_match.faq then lays one graph over the other from an even start that favours no word. The count is how many of the 100 words land on
themselves. By luck it is 1. The same with the words of each page shuffled shows what page and topic habits give without any word order.
"""
import json
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round48_books as b  # noqa: E402
import word_match as wm  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "results/round51"
SIZE, STARTS = 100, 6


def halves(pages):
    """pages: [(style, [words of a line, ...])]. The two halves."""
    turn, out = Counter(), ([], [])
    for style, lines in pages:
        out[turn[style] % 2].append(lines)
        turn[style] += 1
    return out


def graph(half, at):
    C = np.zeros((len(at), len(at)))
    for lines in half:
        for ws in lines:
            for x, y in zip(ws, ws[1:]):
                if x in at and y in at:
                    C[at[x], at[y]] += 1
    chance = C.sum(1, keepdims=True) @ C.sum(0, keepdims=True) / max(1, C.sum())
    return np.clip((C - chance) / np.sqrt(chance + 1), -4, 4)


def found(pages, seed):
    """(words that land on themselves, how alike the two graphs are when each word is laid on itself)."""
    rng = np.random.default_rng(seed)
    top = [w for w, _ in Counter(w for _, ls in pages for ws in ls for w in ws if w != "?").most_common(SIZE)]
    top = [top[i] for i in rng.permutation(len(top))]                                    # so that the order of the list gives nothing away
    at = {w: i for i, w in enumerate(top)}
    A, B = (graph(h, at) for h in halves(pages))
    n, best = len(top), None
    for k in range(STARTS):
        P = np.full((n, n), 1 / n) if not k else .5 / n + .5 * np.eye(n)[rng.permutation(n)]
        got, fit = wm.faq(A, B, P)
        if best is None or fit > best[1]:
            best = got, fit
    alike = float((A * B).sum() / np.sqrt((A ** 2).sum() * (B ** 2).sum()))
    return int((best[0] == np.arange(n)).sum()), round(alike, 4)


def shuffled(pages, seed):
    rng, out = random.Random(seed), []
    for style, lines in pages:
        flat = [w for ws in lines for w in ws]
        rng.shuffle(flat)
        it = iter(flat)
        out.append((style, [[next(it) for _ in ws] for ws in lines]))
    return out


def measure(pages, seed=51):
    n, alike = found(pages, seed)
    z = [found(shuffled(pages, seed + k), seed) for k in range(1, 4)]
    return {"found": n, "alike": alike, "found when shuffled": [x for x, _ in z], "alike when shuffled": [x for _, x in z]}


def pages_of(typed):
    return [(p.language, [l.words for l in p.lines if l.kind[0] == "P" and l.words]) for p in typed]


def run(jobs, path):
    OUT.mkdir(parents=True, exist_ok=True)
    done = {json.loads(x)["book"] for x in path.read_text().splitlines()} if path.exists() else set()
    with path.open("a", encoding="utf-8", newline="") as f:
        for name, make in jobs:
            if name not in done:
                got = {"book": name, **measure(pages_of(b.typed(make(), name, "first")))}
                f.write(json.dumps(got) + chr(10))
                f.flush()


def more():
    import round36_books as r36
    import small_language as sl
    shape = b.rows("book_001")
    need = sum(len(r[2]) for r in shape)
    for name in [t for part in ("training", "sealed") for t in r36.TEXTS[part]]:
        words = r36.book_words(name)
        if len(words) < need:
            continue
        words, forms = words[-need:], sl.bank(name)
        for stock, names, slips in (("all", 1, 0), (1000, 1, .25), (1000, 4, 0), (1000, 4, .25), (300, 4, .5)):
            yield f"{name} | {stock} | {names} | {slips}", lambda s=stock, n=names, z=slips, w=words, fo=forms, t=name: b.changed(sl.written(sl.cut_down(w, s), shape, fo, n, z, t), b.COPYING, 0, f"r51 {t}")


if __name__ == "__main__":
    if sys.argv[1] == "more":
        run(more(), OUT / "more.jsonl")
    else:
        names = [g["book"] for g in b.fd.read_lines(b.proof.BOOKS[int(sys.argv[1])])]
        run(((n, lambda n=n: b.changed(b.rows(n), b.COPYING, 0, n)) for n in names), OUT / f"books_{sys.argv[1]}.jsonl")
