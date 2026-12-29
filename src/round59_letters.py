"""Round 59: could one sign stand for one letter, if the signs are cut another way?

    python -X utf8 -I src/round59_letters.py books BANK     # old books in many forms -> results/round59/books.json
    python -X utf8 -I src/round59_letters.py marks          # -> results/round59/marks.json
    python -X utf8 -I src/round59_letters.py forecast       # books of the no-message writer, cut in the five ways -> results/round59/forecast.json

BANK is a folder of old books as text, one file for each (a private store; every source is named in SOURCES.md).

    first     how hard a sign is to guess with nothing known, in bits
    second    how hard it is when the sign before it is known
    left      second / first: the part of the guessing that is still left. It hangs little on how many signs there are,
              so it can be set beside an old book whatever the cutting is
    at place  the same share, but both guesses also know where in its word the sign stands (second, middle, last, second and last).
              Signs that take another shape at the start or the end of a word can't lower it. It needs the spaces

Spaces "kept": only signs inside a word are paired. Spaces "ignored": the words of a line are run together.
The code reads no page of the manuscript. src/round59_run.py does that, by the published plan.
"""
import json
import math
import random
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results/round59"
SPACES = ("kept", "ignored")
WORDS, LINE, LEAST = 34161, 8, 5000                # a book is cut to the size of the manuscript, and to lines of about its length

# The five ways of cutting the typed signs, coarser from one to the next.
BENCH = ["cth", "ckh", "cph", "cfh", "ch", "sh"]
AFTER = r"(?:(?!c[tkpfh]|sh)[a-z])?"               # the letter that closes a run of i, but never the start of a bench
CUTS = {
    "every typed letter": r".",
    "benches whole": "|".join(BENCH) + "|.",
    "benches and runs whole": "|".join(BENCH) + "|i+" + AFTER + "|e+|.",
    "and common pairs whole": "|".join(BENCH) + "|qo|[ao]i+" + AFTER + "|[ao][lrmn]|e*[dy]y|e+|i+" + AFTER + "|.",
    "tall signs taken out of benches": None,       # cth is a t and a ch; runs whole
}


def cut(word, way):
    if way == "tall signs taken out of benches":
        word, way = re.sub(r"c([tkpf])h", r"\1ch", word), "benches and runs whole"
    return re.findall(CUTS[way], word)


def at_place(words):
    seen = []
    for w in words:
        for i in range(1, len(w)):
            seen.append(((i == 1, i == len(w) - 1), w[i - 1], w[i]))

    def hard(knows):
        both, one = Counter((knows(x), x[2]) for x in seen), Counter(map(knows, seen))
        return -sum(c / len(seen) * math.log2(c / one[k]) for (k, _), c in both.items())
    base = hard(lambda x: x[0])
    return hard(lambda x: x[:2]) / base if base else 1.0


def figures(lines, spaces):
    """lines: [[word as a list of signs, ...], ...]"""
    if spaces == "ignored":
        lines = [[[x for w in ws for x in w]] for ws in lines]
    words = [w for ws in lines for w in ws if w]
    one, two, a = Counter(x for w in words for x in w), Counter(p for w in words for p in zip(w, w[1:])), Counter(x for w in words for x in w[:-1])
    n, m = sum(one.values()), sum(two.values())
    first, second = -sum(c / n * math.log2(c / n) for c in one.values()), -sum(c / m * math.log2(c / a[p[0]]) for p, c in two.items())
    extra = {"at place": round(at_place(words), 3)} if spaces == "kept" else {}
    return {**extra, "first": round(first, 3), "second": round(second, 3), "left": round(second / first, 3), "signs": len(one), "length": round(n / len(words), 2)}


PLACE = "PLACE: "
VOWELS = set("aeiouyàáâäèéêëìíîïòóôöùúûüæœαεηιουωаеиоуыэюя")
SHORT = [("^co[nm]", "9"), ("rum$", "4"), ("bus$", "b3"), ("que$", "q3"), ("tur$", "t2"), ("us$", "8"), ("p[ea]r", "ꝑ"), ("pro", "ꝓ"), ("pr[ae]*e", "ꝕ"), ("([aeiou])[mn](?=[^aeiou]|$)", r"\1~")]


def forms(words, rng, latin):
    """The book as written, and changed as a clerk with one sign for each letter might change it."""
    letters = [x for x, _ in Counter("".join(words)).most_common()]
    alike = dict(zip(letters, letters))
    for x, y in zip(rng.sample(letters[:20], 8)[::2], rng.sample(letters[:20], 8)[1::2]):
        alike[x] = y
    out = {
        "as written": [list(w) for w in words],
        "vowels left out": [[c for c in w if c not in VOWELS] or [w[0]] for w in words],
        "some letters share a sign": [[alike[c] for c in w] for w in words],
        "three signs for each vowel": [[c + str(rng.randrange(3)) if c in VOWELS else c for c in w] for w in words],
        "two signs for each letter": [[c + str(rng.randrange(2)) for c in w] for w in words],
        "one empty sign in five": [[y for c in w for y in ([c, "0" + str(rng.randrange(4))] if rng.random() < .25 else [c])] for w in words],
        "one empty sign, one in five": [[y for c in w for y in ([c, "0"] if rng.random() < .25 else [c])] for w in words],
        "letters of a word in alphabetical order": [sorted(w) for w in words],
    }
    if latin:
        out["shortened by rule"] = [list(w) for w in map(shorten, words)]
    ends = lambda w, f: [f(c, i == 0, i == len(w) - 1) for i, c in enumerate(w)]  # noqa: E731
    out[PLACE + "own shapes at the start and the end of a word"] = [ends(w, lambda c, a, z: c + ("s" if a else "e" if z else "")) for w in words]
    out[PLACE + "own shapes at the end"] = [ends(w, lambda c, a, z: c + ("e" if z else "")) for w in words]
    out[PLACE + "own shapes at the start"] = [ends(w, lambda c, a, z: c + ("s" if a else "")) for w in words]
    out[PLACE + "an empty sign at each end of a word"] = [["0s"] + list(w) + ["0e"] for w in words]
    # The next ones are not one sign for one letter: a test that is any use should see them as different.
    row = {x: divmod(i, 5) for i, x in enumerate(letters)}
    out["GROUP: row and place"] = [[y for c in w for y in ("r%d" % row[c][0], "p%d" % row[c][1])] for w in words]
    for k in (2, 3):
        front, back = [f"f{i}" for i in range(6)], [f"b{i}" for i in range(8)]
        book = {}
        for x in letters:
            book[x] = [[rng.choice(front), rng.choice(back)] if k == 2 else [rng.choice(front), rng.choice("mno"), rng.choice(back)] for _ in range(3)]
        out[f"GROUP: {k} signs, three spellings"] = [[y for c in w for y in rng.choice(book[c])] for w in words]
    return out


def shorten(w):
    for a, b in SHORT:
        w = re.sub(a, b, w)
    return w


def books(bank):
    rows = []
    for p in sorted(Path(bank).glob("*.txt")):
        words = re.findall(r"[^\W\d_]+", p.read_text(encoding="utf-8").lower())
        if len(words) < LEAST:
            continue
        at = max(0, (len(words) - WORDS) // 2)
        words = words[at:at + WORDS]
        real = "shorthand" in p.stem
        for form, ws in forms(words, random.Random(f"round 59 {p.stem}"), "latin" in p.stem and not real).items():
            lines = [ws[i:i + LINE] for i in range(0, len(ws), LINE)]
            for s in SPACES:
                rows.append({"book": p.stem, "form": form, "spaces": s, **figures(lines, s)})
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "books.json").write_text("[\n" + ",\n".join(json.dumps(r) for r in rows) + "\n]\n", encoding="utf-8", newline="")
    return rows


def table(rows):
    for s in SPACES:
        print("spaces", s)
        for f in dict.fromkeys(r["form"] for r in rows):
            g = [r for r in rows if r["form"] == f and r["spaces"] == s]
            lo = min(g, key=lambda r: r["left"])
            print(f"  {f:42} {len(g):3} books | left {lo['left']:.3f} to {max(r['left'] for r in g):.3f} lowest {lo['book'][:28]:28} | second {min(r['second'] for r in g)} to {max(r['second'] for r in g)} | helps up to {max(r['first'] - r['second'] for r in g):.2f}")


SORTED, MARGIN = "letters of a word in alphabetical order", .02


def marks():
    """The rule goes by the figure with spaces ignored, so it holds whether or not the spaces mean anything."""
    every = json.loads((OUT / "books.json").read_text(encoding="utf-8"))
    rows, kept = ([r for r in every if r["spaces"] == x] for x in ("ignored", "kept"))
    plain = lambda r: not r["form"].startswith(("GROUP", PLACE)) and r["form"] != SORTED  # noqa: E731
    low = lambda g, k: round(min(r[k] for r in g) - MARGIN, 3)  # noqa: E731
    single, shapes = [r for r in rows if plain(r)], [r for r in kept if plain(r) or r["form"].startswith(PLACE)]
    m = {"margin": MARGIN, "mark": low(single, "left"), "mark, alphabetical": low([r for r in rows if r["form"] == SORTED], "left"), "mark, at place": low(shapes, "at place"),
         "old books": len({r["book"] for r in rows}), "copies with one sign for a letter": len(single)}
    m["of them under a mark made without that book"] = sum(r["left"] < low([x for x in single if x["book"] != r["book"]], "left") for r in single)
    m["at place, copies"], m["at place, of them under a mark made without that book"] = len(shapes), sum(r["at place"] < low([x for x in shapes if x["book"] != r["book"]], "at place") for r in shapes)
    m["forms"] = {f: {"copies": len(a := [r["left"] for r in rows if r["form"] == f]), "left": [min(a), max(a)], "under the mark": sum(x < m["mark"] for x in a),
                      "at place": [min(b := [r["at place"] for r in kept if r["form"] == f]), max(b)], "at place, under its mark": sum(x < m["mark, at place"] for x in b)}
                  for f in dict.fromkeys(r["form"] for r in rows)}
    latin = [r for r in shapes if "latin" in r["book"]]
    m["mark, at place, Latin"] = low(latin, "at place")
    m["at place, books wrong under a mark made without them"] = sorted({r["book"] for r in shapes if r["at place"] < low([x for x in shapes if x["book"] != r["book"]], "at place")})
    m["at place, Latin copies under a mark made without that book"] = sum(r["at place"] < low([x for x in latin if x["book"] != r["book"]], "at place") for r in latin)
    m["Latin alone"] = {"lowest left": min(r["left"] for r in single if "latin" in r["book"]), "lowest at place": min(r["at place"] for r in shapes if "latin" in r["book"]),
                        "clerks' own shorthand, left": [r["left"] for r in rows if "shorthand" in r["book"] and r["form"] == "as written"]}
    (OUT / "marks.json").write_text(json.dumps(m, indent=1) + "\n", encoding="utf-8", newline="")
    return m


SAID = ("cannot tell", "nothing, if signs keep their shape everywhere in a word", "nothing")


def says(got, m, place="mark, at place"):
    """got: {"kept": figures, "ignored": figures} of one way of cutting, on one typed copy."""
    if got["ignored"]["left"] >= m["mark"]:
        return SAID[0]
    return SAID[2] if got["kept"]["at place"] < m[place] else SAID[1]


def cut_book(lines, way):
    return [[cut(w, way) for w in ws] for ws in lines]


def forecast(n=20):
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import round46_make3 as make
    out = {}
    for seed in range(n):
        lines = [list(ws) for _, _, ws in make.rows(make.write(590000 + seed, {**make.SETTINGS, "split": 0.0}))]
        for way in CUTS:
            for s in SPACES:
                got = figures(cut_book(lines, way), s)
                for k in ("left", "at place") if s == "kept" else ("left",):
                    out.setdefault(way, {}).setdefault(f"{k}, spaces {s}", []).append(got[k])
    out = {w: {s: [min(v), sorted(v)[n // 2], max(v)] for s, v in d.items()} for w, d in out.items()}
    (OUT / "forecast.json").write_text(json.dumps({"what": f"{n} books of the no-message writer: lowest, middle and highest 'left'", "ways": out}, indent=1) + "\n", encoding="utf-8", newline="")
    return out


if __name__ == "__main__":
    if sys.argv[1] == "books":
        table(books(sys.argv[2]))
    elif sys.argv[1] == "marks":
        print(json.dumps(marks(), indent=1))
    elif sys.argv[1] == "forecast":
        print(json.dumps(forecast(), indent=1))
