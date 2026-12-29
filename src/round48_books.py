"""Round 48, the trial: what does the frozen finder give the RUNNING TEXT of made-up books? Made-up books only.

    python -I src/round48_books.py tune         # how much copying gives the manuscript's published figure (0.089)
    python -I src/round48_books.py 0            # set 0 of Round 38's trial: the marks are chosen here -> results/round48/books_0.jsonl
    python -I src/round48_books.py 1            # set 1: checked here

The made-up books of Round 36 copy nearby words far less than the manuscript does. So each book is scored four ways:
    as made
    copying     some words are replaced by a word one sign away from one of the last ten, as often as gives the published figure
    twice the copying    the same with twice as many words replaced
    mistakes    copying, and after that 1 word in 10 has two of its signs changed at random, so that no rule can mend it
Each is typed twice by the two typists of Round 38.
"""
import json
import random
import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round34_books as rb  # noqa: E402
import round36_dress as D  # noqa: E402
import round36_finder as fd  # noqa: E402
import round36_finder_order as O  # noqa: E402
import round36_finder_text as T  # noqa: E402
import round38_core as r38  # noqa: E402
import round38_proof as proof  # noqa: E402

OUT = fd.ROOT / "results/round48"
WORKERS, SPOILT = 3, .10
PUBLISHED = .089                    # near copies of the last ten words, over a shuffle: RESULTS.md, measure M10
COPYING = .10                       # share of words replaced: from "tune"
WAYS = {"as made": (0, 0), "copying": (COPYING, 0), "twice the copying": (2 * COPYING, 0), "mistakes": (COPYING, SPOILT)}


def rows(name):
    return [(a, b, c.split(" ")) for a, b, c in (r.split("\t") for r in (fd.SEALED / f"{name}.tsv").read_text(encoding="utf-8").splitlines())]


def changed(book, copying, spoilt, seed):
    """The same lines and places, with some words written over."""
    rng = random.Random(f"round 48 {seed}")
    count = Counter(w for r in book for w in r[2])
    spell = {w: tuple(T.spell(w)) for w in count}
    back = {}
    for w, g in spell.items():
        back.setdefault(g, w)
    V, near = D.WordList(back), {}
    signs = sorted({s for g in back for s in g})
    last, out = [], []
    for page, line, words in book:
        new = []
        for w in words:
            if last and rng.random() < copying:
                g = T.spell(rng.choice(last))
                g = tuple(g)
                if g not in near:
                    near[g] = sorted(back[x] for x in V.one_away(g))
                if near[g]:
                    w = rng.choices(near[g], [count[x] for x in near[g]])[0]
            last = (last + [w])[-10:]
            if rng.random() < spoilt:
                g = list(T.spell(w))
                for k in rng.sample(range(len(g)), min(2, len(g))):
                    g[k] = rng.choice(signs)
                w = "".join(g)
            new.append(w)
        out.append((page, line, new))
    return out


def typed(book, name, typist):
    pages = rb.typed({(a, b): list(c) for a, b, c in book}, proof.RATES, f"{name} {typist}")
    rng = random.Random(f"unreadable {name}")
    for p in pages:
        for l in p.lines:
            l.words = ["?" if rng.random() < proof.UNREAD else w for w in l.words]
    return pages


def near_copies(words, rng):
    """Words with a word one sign away among the ten before, less the same in shuffled text (measure M10)."""
    kinds = {w: tuple(T.spell(w)) for w in set(words)}
    V = D.WordList(set(kinds.values()))
    near = {g: V.one_away(g) for g in V.words}

    def share(ws):
        g = [kinds[w] for w in ws]
        return np.mean([any(b in near[a] for b in g[max(0, i - 10):i]) for i, a in enumerate(g)])
    return float(share(words) - np.mean([share(list(rng.permutation(words))) for _ in range(3)]))


def running(pages):
    """The finder's own running-text score, on the scale of its answers ("message" above 2.54, "no message" under 0.53)."""
    shape, book = r38.ready(pages)
    m, d = r38.LIMITS["usual"]["running text"]
    return round(float((fd.running(O.Book(shape, book).scores()) - m) / d), 3)


def one(name):
    base, out = rows(name), {"book": name}
    for way, (c, s) in WAYS.items():
        b = changed(base, c, s, name) if c or s else base
        out[way] = [running(typed(b, name, t)) for t in ("first", "second")]
        if way == "copying":
            out["near copies"] = round(near_copies([w for r in b for w in r[2]], np.random.default_rng(48)), 4)
    return out


def tune():
    names = [g["book"] for g in fd.read_lines(proof.BOOKS[0])][::14]
    for c in (0, .1, .15, .2, .25):
        got = [near_copies([w for r in changed(rows(n), c, 0, n) for w in r[2]], np.random.default_rng(1)) for n in names]
        print(c, "middle", round(float(np.median(got)), 4), "from", round(min(got), 4), "to", round(max(got), 4), flush=True)


def make(part):
    if fd.prints() != r38.FROZEN:
        raise SystemExit("the finder is not the frozen one")
    names, path = [g["book"] for g in fd.read_lines(proof.BOOKS[part])], OUT / f"books_{part}.jsonl"
    done = [g["book"] for g in fd.read_lines(path)] if path.exists() else []
    assert done == names[:len(done)], "the saved books are not the start of this list"
    with Pool(WORKERS) as pool, path.open("a", encoding="utf-8", newline="\n") as f:
        for k, got in enumerate(pool.imap(one, names[len(done):]), len(done)):
            f.write(json.dumps(got) + "\n")
            f.flush()
            if k % 20 == 0:
                print(k, "of", len(names), flush=True)


if __name__ == "__main__":
    tune() if sys.argv[1] == "tune" else make(int(sys.argv[1]))
