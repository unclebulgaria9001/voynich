"""Can a small private language hide from the frozen finder? Natural sentences this time. Made-up books only, a method trial, no verdict.

    python -I src/small_language.py scores      # -> results/small_language/scores.jsonl (carries on from the saved lines)
    python -I src/small_language.py table       # -> results/small_language/table.json

Real old books on plants and medicine are cut down to a small stock of words: a word outside the stock becomes the stock word that
keeps the most similar company. So the sentences keep their natural order and say less. Then every stock word gets its own made-up
words, learned by heart, and its spelling wanders:
    stock    how many different words the language has: 300, 1000 or 2000
    names    how many made-up words each of them has: 1, 4 or 12, used unevenly (the first about twice as often as the second, and so on)
    slips    how often a word comes out with one or two signs changed: never, 1 in 4, 1 in 2
Every book gets the manuscript's amount of copying and is typed twice, and the higher score counts, as in Round 48.
"""
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round36_finder_text as T  # noqa: E402
import round48_books as b  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results/small_language"
TEXTS = ("latin_0030_medicine_celsus", "italian_1568_plants_mattioli", "german_1611_plants_mattioli", "latin_0077_plants_pliny", "french_1557_plants_dodoens", "english_1633_plants_gerard")
GRID = [(v, k, s) for v in (300, 1000, 2000) for k in (1, 4, 12) for s in (0, .25, .5)] + [("all", 1, 0)]


def words_of(name):
    if name.startswith("english"):
        got = []

        def walk(x):
            if isinstance(x, str):
                got.append(x)
            elif isinstance(x, (list, dict)):
                for y in (x.values() if isinstance(x, dict) else x):
                    walk(y)
        walk(json.loads((ROOT / "data/herbal/gerard1633_parsed.json").read_text(encoding="utf-8")))
        raw = " ".join(x for x in got if len(x) > 200)
    else:
        raw = (ROOT / f"data/compare/{name}.txt").read_text(encoding="utf-8")
    return re.findall(r"[^\W\d_]+", raw.lower())


def cut_down(words, stock):
    """Every word outside the `stock` commonest becomes the stock word with the most similar neighbours."""
    if stock == "all":
        return words
    order = [w for w, _ in Counter(words).most_common()]
    at = {w: i for i, w in enumerate(order)}
    ids, near = np.array([at[w] for w in words]), 150
    M = np.zeros((len(order), 2 * near), np.float32)
    left, right = ids[:-1], ids[1:]
    ok = left < near
    np.add.at(M, (right[ok], left[ok]), 1)
    ok = right < near
    np.add.at(M, (left[ok], near + right[ok]), 1)
    M = np.log1p(M / (M.sum(0) + 1) * 1e4)
    M /= np.linalg.norm(M, axis=1, keepdims=True) + 1e-9
    to = np.arange(len(order))
    if len(order) > stock:
        to[stock:] = near // 3 + (M[stock:] @ M[near // 3:stock].T).argmax(1)       # never turned into one of the 50 commonest, which are small words
    return [order[i] for i in to[ids]]


def bank(seed):
    """Made-up words of the right shape, from made-up books: the common ones first."""
    n = Counter()
    for k in random.Random(f"bank {seed}").sample(range(1, 200), 14):
        try:
            n.update(w for r in b.rows(f"book_{k:03d}") for w in r[2])
        except FileNotFoundError:
            continue
    return [w for w, _ in n.most_common() if len(w) > 1]


def written(words, shape, forms, names, slips, seed):
    rng, signs = random.Random(f"small {seed} {names} {slips}"), sorted({s for w in forms[:3000] for s in T.spell(w)})
    order, code, src, out = iter(forms), {}, iter(words), []
    for w, _ in Counter(words).most_common():
        code[w] = [next(order) for _ in range(names)]
    use = [1 / (i + 1) for i in range(names)]
    for page, line, old in shape:
        new = []
        for _ in old:
            w = rng.choices(code[next(src)], use)[0]
            if rng.random() < slips:
                g = list(T.spell(w))
                for _ in range(rng.choice((1, 1, 2))):
                    k = rng.randrange(len(g))
                    g[k:k + 1] = rng.choice(([rng.choice(signs)], [g[k], rng.choice(signs)], [] if len(g) > 2 else [g[k]]))
                w = "".join(g)
            new.append(w)
        out.append((page, line, new))
    return out


def scores():
    if b.fd.prints() != b.r38.FROZEN:
        raise SystemExit("the finder is not the frozen one")
    OUT.mkdir(parents=True, exist_ok=True)
    path, shape = OUT / "scores.jsonl", b.rows("book_001")
    need = sum(len(r[2]) for r in shape)
    done = {(r["text"], str(r["stock"]), r["names"], r["slips"]) for r in map(json.loads, path.read_text().splitlines())} if path.exists() else set()
    with path.open("a", encoding="utf-8", newline="") as f:
        for name in TEXTS:
            text, forms = words_of(name)[2000:2000 + need], bank(name)
            assert len(text) == need, name
            for stock, names, slips in GRID:
                if (name, str(stock), names, slips) in done:
                    continue
                plain = cut_down(text, stock)
                if len(set(plain)) * names > len(forms):
                    print("too few made-up words", name, stock, names, len(forms))
                    continue
                book = b.changed(written(plain, shape, forms, names, slips, name), b.COPYING, 0, f"small {name}")
                n = Counter(w for r in book for w in r[2])
                got = {"text": name, "stock": stock, "names": names, "slips": slips, "score": max(b.running(b.typed(book, f"small {name}", t)) for t in ("first", "second")),
                       "different words": len(n), "used once": round(sum(v == 1 for v in n.values()) / len(n), 3), "commonest": round(n.most_common(1)[0][1] / need, 4)}
                f.write(json.dumps(got) + chr(10))
                f.flush()
                print(got, flush=True)


def table():
    rows, out = [json.loads(x) for x in (OUT / "scores.jsonl").read_text().splitlines()], []
    for stock, names, slips in GRID:
        g = [r for r in rows if (r["stock"], r["names"], r["slips"]) == (stock, names, slips)]
        if g:
            s, d = sorted(r["score"] for r in g), sorted(r["different words"] for r in g)
            out.append({"stock": stock, "names": names, "slips": slips, "books": len(g), "lowest": s[0], "middle": round(float(np.median(s)), 2), "highest": s[-1],
                        "at or under the manuscript's 1.0": sum(x <= .991 for x in s), "different words": [d[0], d[-1]], "used once": round(float(np.median([r["used once"] for r in g])), 2)})
            print(out[-1])
    (OUT / "table.json").write_text(json.dumps(out, indent=1) + chr(10), encoding="utf-8", newline="")


if __name__ == "__main__":
    {"scores": scores, "table": table}[sys.argv[1]]()
