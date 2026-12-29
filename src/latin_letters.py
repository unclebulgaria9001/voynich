"""How does Latin, written in the ways a clerk of the 1420s might write it, stand on the two letter figures? Old books only; reads no page of the manuscript.

    python -X utf8 -I src/latin_letters.py FOLDER_OF_BOOKS      # the texts of the cipher bank -> results/latin_bench/letters.json

    first    how hard a letter is to guess with nothing known, in bits
    second   how hard it is when the letter before it, in the same word, is known. The manuscript's published figure is 2.11 (Lindemann and Bowern 2020)
    helps    first less second: how much the letter before helps

The ways of writing. Shortening follows common habits of the time, much simplified by us: -us, -rum, -bus, -que, con-, per, pro, prae, -tur, et, est, quod,
and a stroke for m or n after a vowel. "stroke as a sign" writes the stroke as a sign of its own, "stroke joined" makes vowel and stroke one sign.
"""
import json
import math
import random
import re
import sys
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "results/latin_bench"
WORDS, SEED = 34161, 1
WHOLE = {"et": "7", "est": "÷", "quod": "ꝙ", "non": "ñ", "enim": "ɴ", "sunt": "§", "vel": "ł", "id": "ı", "uel": "ł"}


def figures(words):
    one, two, a = Counter(x for w in words for x in w), Counter(p for w in words for p in zip(w, w[1:])), Counter(x for w in words for x in w[:-1])
    n, m = sum(one.values()), sum(two.values())
    first, second = -sum(c / n * math.log2(c / n) for c in one.values()), -sum(c / m * math.log2(c / a[p[0]]) for p, c in two.items())
    return {"first": round(first, 2), "second": round(second, 2), "helps": round(first - second, 2), "signs": len(one), "mean word length": round(n / len(words), 2)}


def short(w, joined):
    if w in WHOLE:
        return [WHOLE[w]]
    w = re.sub("^(con|com)", "9", w)
    w = re.sub("rum$", "4", w)
    w = re.sub("bus$", "b3", w)
    w = re.sub("que$", "q3", w)
    w = re.sub("tur$", "t2", w)
    w = re.sub("us$", "8", w)
    w = re.sub("per|par", "ꝑ", w)
    w = re.sub("pro", "ꝓ", w)
    w = re.sub("prae|pre", "ꝕ", w)
    w = re.sub("qu([aeio])", "q", w)
    w = re.sub("([aeiou])[mn](?=[^aeiou]|$)", r"\1~", w)
    return re.findall(".~|.", w) if joined else list(w)


def ways(words, rng):
    letters = sorted({x for w in words for x in w})
    free = lambda w, k: [x + str(rng.randrange(k)) for x in w]  # noqa: E731
    group = {x: divmod(i, 5) for i, x in enumerate(letters)}
    code = {x: "".join(rng.choice("abcdefgh") for _ in range(2)) for x in letters}
    pairs = lambda w: [w[i:i + 2] for i in range(0, len(w), 2)]  # noqa: E731
    return {
        "in full": [list(w) for w in words],
        "shortened, stroke as a sign": [short(w, False) for w in words],
        "shortened, stroke joined": [short(w, True) for w in words],
        "vowels left out": [x for w in words if (x := [c for c in w if c not in "aeiouy"])],
        "three signs for each letter": [free(w, 3) for w in words],
        "shortened, two signs for each letter": [free(short(w, False), 2) for w in words],
        "one empty sign in five": [[y for x in w for y in ([x, "0" + str(rng.randrange(6))] if rng.random() < .25 else [x])] for w in words],
        "two letters to a sign": [pairs(w) for w in words],
        "row and place, two signs a letter": [[y for x in w for y in ("r%d" % group[x][0], "p%d" % group[x][1])] for w in words],
        "two signs a letter, any pair": [list("".join(code[x] for x in w)) for w in words],
        "the same, shortened first": [list("".join(code.setdefault(x, "".join(rng.choice("abcdefgh") for _ in range(2))) for x in short(w, False))) for w in words],
    }


def main(folder):
    out = {}
    for p in sorted(Path(folder).glob("latin_*.txt")):
        words = re.findall(r"[a-z]+", p.read_text(encoding="utf-8").lower())[:WORDS]
        if len(words) < 12000:
            continue
        for way, ws in ways(words, random.Random(SEED)).items():
            out.setdefault(way, {})[p.stem] = figures(ws)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "letters.json").write_text(json.dumps({"what": __doc__.split("\n")[0], "the manuscript, second": 2.11, "ways": out}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="")
    for way, r in out.items():
        print(f"{way:40}", len(r), "books |", " | ".join(f"{k} {min(x[k] for x in r.values())} to {max(x[k] for x in r.values())}" for k in ("first", "second", "helps", "signs", "mean word length")))


main(sys.argv[1])
