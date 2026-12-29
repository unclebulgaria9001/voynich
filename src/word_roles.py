"""Can the way a word behaves tell which job it does (and, or, but, plant, pot)? Asked of real old books, where the answer is known.

    python -I src/word_roles.py       # -> results/word_roles/proof.json, results/word_roles/targets.json

Each book is poured into the page shapes of the manuscript and weighed by word_weights.weigh(). For each job we learn what its word looks
like from the other books, in other languages too, and then rank the words of the book left out by how close they come. The manuscript is not read.
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import small_language as sl  # noqa: E402
import word_weights as ww  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SIDES = ("common", "clumped", "comes back", "partner", "mixes")          # the sides that do not depend on lines, labels or spelling
JOBS = {"latin": {"and": "et", "or": "vel aut", "but": "sed", "plant": "herba herbae herbam", "pot": "vas vase vaso olla ollam ampulla"},
        "italian": {"and": "et e", "or": "o overo ouero", "but": "ma", "plant": "pianta piante herba", "pot": "vaso vasi pignatta pentola"},
        "german": {"and": "und vnd", "or": "oder", "but": "aber sonder", "plant": "kraut kreuter", "pot": "hafen topff geschirr glaß glas"},
        "french": {"and": "et", "or": "ou", "but": "mais", "plant": "herbe herbes plante", "pot": "pot vaisseau vaisseaux"},
        "english": {"and": "and", "or": "or", "but": "but", "plant": "plant plants herbe", "pot": "pot vessell vessels glasse"}}
LEAST = 5


def shapes():
    return [(p["name"], p["language"] or "A", p["section"], [(l["kind"][0] == "L", bool(l["starts"]), l["count"]) for l in p["lines"] if l["count"]])
            for p in json.loads((ROOT / "data/outside/fakebooks/layout.json").read_text(encoding="utf-8"))["pages"]]


def poured(words):
    it = iter(words)
    return [(a, b, c, [(l, o, [next(it) for _ in range(n)]) for l, o, n in ls]) for a, b, c, ls in shapes()]


def main():
    need, books = sum(n for *_, ls in shapes() for *_, n in ls), []
    for name in sl.TEXTS:
        words, lang = sl.words_of(name), name.split("_")[0]
        for k in range(3):
            if (k + 1) * need > len(words):
                break
            part = words[k * need:(k + 1) * need]
            W, n = ww.weigh(poured(part)), Counter(part)
            X = {w: np.array([v[s] for s in SIDES]) for w, v in W.items() if v["uses"] >= LEAST}
            right = {j: [w for w in t.split() if w in X] for j, t in JOBS[lang].items()}
            books.append({"text": name, "part": k, "X": X, "right": {j: max(t, key=lambda w: n[w]) for j, t in right.items() if t}})
            print(name, k, len(X), books[-1]["right"], flush=True)
    out, targets = [], {}
    for job in ("and", "or", "but", "plant", "pot"):
        have = [b for b in books if job in b["right"]]

        def target(bs):
            v = np.array([b["X"][b["right"][job]] for b in bs])
            return v.mean(0), v.std(0) + .25
        for b in have:
            m, s = target([c for c in have if c["text"] != b["text"]])
            d = {w: float((((x - m) / s) ** 2).sum()) for w, x in b["X"].items()}
            place = 1 + sum(v < d[b["right"][job]] for v in d.values())
            out.append({"job": job, "text": b["text"], "part": b["part"], "place": place, "of": len(d)})
        m, s = target(have)
        ps, of = [o["place"] for o in out if o["job"] == job], [o["of"] for o in out if o["job"] == job]
        targets[job] = {"middle": [round(float(x), 2) for x in m], "spread": [round(float(x), 2) for x in s], "tries": len(ps), "first": sum(p == 1 for p in ps),
                        "in the first 10": sum(p <= 10 for p in ps), "in the first 50": sum(p <= 50 for p in ps), "middle place": float(np.median(ps)), "words to choose from": float(np.median(of))}
        print(job, targets[job], sorted(ps))
    d = ROOT / "results/word_roles"
    d.mkdir(parents=True, exist_ok=True)
    (d / "proof.json").write_text(json.dumps(out, indent=1), encoding="utf-8", newline="")
    (d / "targets.json").write_text(json.dumps({"sides": SIDES, "jobs": targets}, indent=1), encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
