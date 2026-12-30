"""The published Naibbe cipher (Greshko 2025, MIT, https://github.com/greshko/naibbe-cipher), looked over with our own code. Made-up books only; the manuscript is not read.

    python -X utf8 -I src/naibbe_check.py tables             # can its own published text be read back?
    python -X utf8 -I src/naibbe_check.py habits K OF        # 84 habits of books in this cipher -> work/par/r63/naibbe_K.jsonl
    python -X utf8 -I src/naibbe_check.py show

Only the table of 414 code pieces is used. No code of the author is run.
"plain"  tables by cards, as published.   "chained"  the last sign written picks the table, afresh on each line (Lexxx-Pro, issue 2 of that project)
"""
import csv
import json
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parent.parent
IN, OUT = ROOT / "data/outside/naibbe", ROOT / "work/par/r63"
CARDS = {"alpha": 28, "beta1": 14, "beta2": 11, "beta3": 11, "gamma1": 7, "gamma2": 7}
NEXT = {"y": ("alpha", "gamma1"), "n": ("beta1", "beta2", "beta3"), "r": ("beta1", "beta2", "beta3"), "l": ("gamma2", "beta2")}
TABLE = {tuple(r["code"].split("_")): r["glyphs"] for r in csv.DictReader((IN / "naibbe_tables.csv").open(encoding="utf-8-sig"))}
ONE, FRONT, BACK = ({k[1:]: v for k, v in TABLE.items() if k[0] == p} for p in ("unigram", "prefix", "suffix"))


def readings(word):
    """Every letter or pair of letters this word could stand for."""
    out = {x for (_, x), g in ONE.items() if g == word}
    for i in range(len(word) + 1):
        a, b = ({x for (_, x), g in t.items() if g == part} for t, part in ((FRONT, word[:i]), (BACK, word[i:])))
        out |= {x + y for x in a for y in b}
    return out


def his_reading(word):
    """The author's own rule: a word that is a whole-word piece is read as that one letter."""
    one = {x for (_, x), g in ONE.items() if g == word}
    return one or {r for r in readings(word) if len(r) == 2}


def tables():
    say = lambda name, d: print(f"{name}: {len(d)} pieces, {len(set(d.values()))} different; pieces that stand for more than one letter: {sum(len({x for (_, x), g in d.items() if g == v}) > 1 for v in set(d.values()))}")  # noqa: E731
    say("whole words", ONE), say("fronts", FRONT), say("backs", BACK)
    plain = (IN / "nathist_pre_encryption_respaced_plaintext.txt.txt").read_text(encoding="utf-8").split("\n")
    cipher = (IN / "nathist_output_ciphertext.txt.txt").read_text(encoding="utf-8").split("\n")
    memo, n, sure, wrong, many, his = {}, 0, 0, 0, Counter(), 0
    uneven = 0
    for p, c in zip([x.split() for x in plain], [x.split() for x in cipher]):
        if len(p) != len(c):
            uneven += 1
            continue
        for a, w in zip(p, c):
            r = memo.setdefault(w, readings(w))
            n, sure, wrong = n + 1, sure + (r == {a}), wrong + (a not in r)
            many[len(r)] += 1
            his += his_reading(w) == {a}
    print(f"published Pliny text: {n} words; one reading and right by his rule {his / n:.4f} (without his rule {sure / n:.3f}); the right letters not among the readings {wrong}; lines that do not line up {uneven}")
    print("readings a word:", sorted(many.items()))
    pub = Counter(w for x in cipher for w in x.split())
    print("different words", len(pub), "seen once", round(sum(v == 1 for v in pub.values()) / len(pub), 3), "top ten share", round(sum(v for _, v in pub.most_common(10)) / pub.total(), 3))
    letters = "".join(plain).replace(" ", "")
    print("latin letters", len(letters), "words of the cipher", n, "letters a word", round(len(letters) / n, 2))


def latin(name):
    t = "".join(c for c in "".join(__import__("round36_books").book_words(name)).lower() if c.isascii() and c.isalpha())
    t = t.replace("w", "uu").replace("j", "i").replace("k", "c")
    return "".join(c for c in t if ("alpha", c) in ONE)


def book(seed, how, name):
    import round46_make3 as mk
    shape = mk.write(1)
    rng, text = random.Random(f"naibbe {how} {seed}"), latin(name)
    at, deck, out = rng.randrange(len(text)), [], {}

    def card(allowed=None):
        nonlocal deck
        if allowed:
            return rng.choices(allowed, [CARDS[a] for a in allowed])[0]
        if not deck:
            deck = [t for t, n in CARDS.items() for _ in range(n)]
            rng.shuffle(deck)
        return deck.pop()
    for key, ws in shape.items():
        line, last = [], None
        for _ in ws:
            pair = [text[(at + i) % len(text)] for i in range(1 if rng.random() < 17 / 36 else 2)]
            at += len(pair)
            allowed = NEXT.get(last) if how == "chained" else None
            for _ in range(200):
                first = card(allowed)
                w = ONE[first, pair[0]] if len(pair) == 1 else FRONT[first, pair[0]] + BACK[card(), pair[1]]
                if len(pair) == 1 or READ(w) == {"".join(pair)}:
                    break
            last = w[-1]
            if line and rng.random() < .03:
                line[-1] += w
            else:
                line.append(w)
        out[key] = line
    return out


MEMO = {}


def READ(w):
    if w not in MEMO:
        MEMO[w] = readings(w)
    return MEMO[w]


NAMES = ("latin_0077_plants_pliny", "latin_0030_medicine_celsus", "latin_1310_trial")
if __name__ == "__main__":
    if sys.argv[1] == "tables":
        tables()
        raise SystemExit
    import round46_habits3 as h3
    if sys.argv[1] == "show":
        R = defaultdict(list)
        for p in OUT.glob("naibbe_*.jsonl"):
            for x in p.read_text(encoding="utf-8").splitlines():
                r = json.loads(x)
                R[r["how"]].append(r["habits"])
        R["no-message writer"] = [json.loads(x) for x in (ROOT / "work/par/r46/third/habits_fresh.jsonl").read_text(encoding="utf-8").splitlines()]
        M = {k: h3.miss(v) for k, v in R.items()}
        for k, m in M.items():
            print(k, len(R[k]), "books; habits inside the allowed gap:", sum(v <= 1 for v in m.values()), "of", len(m))
        import statistics as st
        for name in M["no-message writer"]:
            mid = lambda k: (lambda x: round(st.median(x), 3) if x else None)([g[name] for g in R[k] if g.get(name) is not None])  # noqa: E731
            print(f"{name[:62]:62} book {h3.TARGETS[name][0]!s:8}", *[f"{k[:8]} {mid(k)}{'' if m.get(name, 9) <= 1 else ' MISS'}" for k, m in M.items()], sep=" | ")
        raise SystemExit
    k, of = int(sys.argv[2]), int(sys.argv[3])
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / f"naibbe_{k}.jsonl").open("w", encoding="utf-8", newline="") as f:
        for s in range(9):
            for j, how in enumerate(("plain", "chained")):
                if (2 * s + j) % of == k:
                    f.write(json.dumps({"how": how, "seed": s, "text": NAMES[s % 3], "habits": h3.habits(book(s, how, NAMES[s % 3]))}) + "\n")
                    f.flush()
