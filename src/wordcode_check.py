"""WORDCODE second look: is the high rate of a word repeating the word just before real? FIRST half only.

    python -I src/wordcode_check.py

Counts immediate repeats (same word twice in a row, same page) in Currier A and B paragraph text, three ways:
the main transliteration with uncertain spaces split (as everywhere else), the same with uncertain spaces joined,
and the second transliteration (IT). Each count is set against 1,000 within-page shuffles.
"""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import ideas_common as ic
from loader import IT, ROOT, load

SEED = 20261226
SHUF = 1000


def explore_pages(path=None, commas="split"):
    if path is None:
        return ic.load_half("explore", commas=commas)
    keep = set(json.loads(ic.SPLIT.read_text(encoding="utf-8"))["explore"])
    return [p for p in load(path=path, commas=commas) if p.leaf in keep]


def repeats(pages):
    return sum(1 for p in pages for a, b in zip(p, p[1:]) if a == b)


def run():
    rng = random.Random(SEED)
    out = {}
    for label, path, commas in (("main, uncertain spaces split", None, "split"),
                                ("main, uncertain spaces joined", None, "join"),
                                ("second transliteration (IT)", IT, "split")):
        try:
            pages = explore_pages(path, commas)
        except Exception as e:                     # an option the loader does not know: say so, go on
            out[label] = {"error": str(e)}
            continue
        for lang in "AB":
            flat_pages = [[w for l in pg for w in l] for pg in ic.book_lines(pages, lang)]
            n = sum(len(p) - 1 for p in flat_pages)
            obs = repeats(flat_pages)
            null = []
            for _ in range(SHUF):
                sh = [rng.sample(p, len(p)) for p in flat_pages]
                null.append(repeats(sh))
            mean = sum(null) / SHUF
            below = sum(1 for x in null if x <= obs)
            out[f"{label}, Currier {lang}"] = {"neighbour pairs": n, "repeats": obs, "rate": obs / n,
                                               "shuffle mean": mean, "observed / shuffle": obs / mean,
                                               "share of shuffles at or below observed": below / SHUF}
            print(label, lang, n, obs, round(mean, 1), round(obs / mean, 2), below / SHUF, flush=True)
    ic.save_json(ROOT / "results/wordcode_check_explore.json", out)


if __name__ == "__main__":
    run()
