"""Round 60, mended after an independent check. Made-up books only; reads no page of the manuscript.

    python -X utf8 -I src/round60_place.py tune|fresh K OF      # -> results/round60/work_place_PART_K.jsonl
    python -X utf8 -I src/round60_place.py table                # the tune books, to choose the marks -> place_marks.json, by hand, before the fresh books
    python -X utf8 -I src/round60_place.py rule                 # the fresh books against the marks -> place_rule.json

The check found writers with no message that passed the first rule: first or last signs that hang on the place in the line or on the page, and set phrases
that come back. Here the words are mixed only inside their place, and there is a figure in which each run of three words counts once.
The trap writers take the plain writer's words and only move them about.
"""
import json
import math
import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import round60_two_apart as two  # noqa: E402
import round60_check as c60  # noqa: E402

T, SEEDS, BOOKS = two.T, {"tune": 920000, "fresh": 930000}, 20
STREAMS = tuple(c60.MARKS)


def moved(rows, seed, score, sweeps=8):
    """Words swapped inside each page until they follow score(word, line, lines, place, places)."""
    rng, pages = random.Random(f"moved {seed}"), defaultdict(list)
    for r in rows:
        pages[r[0]].append(r)
    for pg in pages.values():
        slots = [(i, j) for i, r in enumerate(pg) for j in range(len(r[2]))]
        for _ in range(sweeps * len(slots)):
            a, b = rng.choice(slots), rng.choice(slots)
            x, y = pg[a[0]][2][a[1]], pg[b[0]][2][b[1]]
            at = lambda w, s: score(w, s[0], len(pg), s[1], len(pg[s[0]][2]))  # noqa: E731
            d = at(x, b) + at(y, a) - at(x, a) - at(y, b)
            if d >= 0 or rng.random() < math.exp(d):
                pg[a[0]][2][a[1]], pg[b[0]][2][b[1]] = y, x
    return rows


def liking(seed, end):
    memo = {}

    def f(w, k=0):
        v = (T.spell(w)[end], k)
        if v not in memo:
            memo[v] = random.Random(f"liking {seed} {v}").gauss(0, 1)
        return memo[v]
    return f


def place(how, end, S):
    def make(seed):
        t = liking(seed, end)
        score = {"along the line": lambda w, i, n, j, m: S * t(w) * (2 * j / max(1, m - 1) - 1), "near line ends": lambda w, i, n, j, m: S * t(w) * (1 if min(j, m - 1 - j) <= 2 else -1),
                 "down the page": lambda w, i, n, j, m: S * t(w) * (1 if i < n / 2 else -1), "in columns": lambda w, i, n, j, m: S * t(w, j)}[how]
        return moved(copy(seed), seed, score)
    return make


def turns(end, k, S):
    def make(seed):
        side = lambda w: random.Random(f"side {seed} {T.spell(w)[end]}").randrange(k)  # noqa: E731
        memo = defaultdict(int)
        for _, _, ws in two.plain(seed):
            for w in ws:
                memo[w] = side(w)
        return moved(copy(seed), seed, lambda w, i, n, j, m: S * (memo[w] == j % k))
    return make


def phrases(share, stock):
    def make(seed):
        rows, rng = copy(seed), random.Random(f"phrases {seed}")
        long = [r[2] for r in rows if len(r[2]) > 6]

        def pick():
            line = rng.choice(long)
            n = rng.randint(3, min(6, len(line)))
            i = rng.randrange(len(line) - n + 1)
            return line[i:i + n]
        fixed, p = [pick() for _ in range(stock)], share / 4.5 / (1 - share)
        for _, _, ws in rows:
            j = 0
            while j < len(ws):
                if rng.random() < p:
                    f = rng.choices(fixed, [1 / (i + 1) for i in range(stock)])[0][:len(ws) - j]
                    ws[j:j + len(f)] = f
                    j += len(f)
                else:
                    j += 1
        return rows
    return make


def copy(seed):
    return [(a, l, list(ws)) for a, l, ws in two.plain(seed)]


ENDS = {"first sign": 0, "last sign": -1}
TRAPS = {f"{e} changes {how}, {n}": place(how, at, S) for e, at in ENDS.items() for how in ("along the line", "near line ends", "down the page", "in columns") for n, S in (("middling", .6), ("strong", 1.2))}
PHRASES = {f"set phrases, {n} words in 100, stock of {k}": phrases(n / 100, k) for n in (8, 15) for k in (20, 100)}
PATTERNS = {f"{e}, {k} lists by turns, {n}": turns(at, k, S) for e, at in ENDS.items() for k in (2, 3) for n, S in (("middling", 1), ("strong", 3))}


def one(part, kind, group, share, s):
    seed = SEEDS[part] + s
    if share:
        _, rows = two.with_message(copy(seed), kind, group, share, part, s)
        return two.finished(rows, f"round 60 place {part} {kind} {group} {share} {s}")
    for d in (TRAPS, PHRASES, PATTERNS):
        if kind in d:
            return two.finished(d[kind](seed), f"round 60 place {part} {kind} {s}")
    return c60.book(kind, seed)


KINDS = [k for k in two.KINDS if "as many" not in k]
JOBS = [(k, "no message", 0) for k in (*c60.WRITERS, *TRAPS, *PHRASES, *PATTERNS)] + [(k, g, s) for k in KINDS for g in two.GROUPS for s in (1, .5, .25)]


MARKS_FILE = two.OUT / "place_marks.json"


def over(figures, marks):
    return [s for s, m in marks.items() if figures[s].get("once") is not None and figures[s]["once"] > m]


def rule():
    marks, R, out = json.loads(MARKS_FILE.read_text(encoding="utf-8"))["marks"], read("fresh"), []
    for k, g, s in JOBS:
        v = [r["figures"] for r in R if (r["kind"], r["group"], r["share"]) == (k, g, s)]
        out.append({"kind": k, "text": g, "share of the pages": s, "books": len(v), "over": sum(bool(over(f, marks)) for f in v), "highest": {x: max(f[x]["once"] for f in v if f[x].get("once") is not None) for x in marks}})
    (two.OUT / "place_rule.json").write_text(json.dumps({"marks": marks, "fresh books": out}, indent=1) + chr(10), encoding="utf-8", newline="")
    return out


def read(part):
    return [json.loads(x) for p in sorted(two.OUT.glob(f"work_place_{part}_*.jsonl")) for x in p.read_text(encoding="utf-8").splitlines()]


if __name__ == "__main__":
    if sys.argv[1] == "rule":
        for r in rule():
            print(*list(r.values())[:5], sep=" | ")
        raise SystemExit
    if sys.argv[1] == "table":
        for part in SEEDS:
            R = read(part)
            for name, kinds in (("writers", c60.WRITERS), ("place", TRAPS), ("phrases", PHRASES), ("patterns", PATTERNS)):
                g = [r for r in R if r["kind"] in kinds and not r["share"]]
                if g:
                    print(part, name, len(g), {f"{s}, {m}": sorted((r["figures"][s][m] for r in g if r["figures"][s][m] is not None), reverse=True)[:4] for s in STREAMS for m in ("order", "once")})
            for k, g, s in JOBS[-len(KINDS) * 9:]:
                v = [r["figures"] for r in R if (r["kind"], r["group"], r["share"]) == (k, g, s)]
                x = "whole word" if k.startswith("a word") else k[:k.index("sign") + 4]
                if s and v:
                    print(part, k, g, s, len(v), {m: [round(q, 2) for q in (lambda a: (a[0], a[len(a) // 10], a[len(a) // 2]))(sorted(f[x][m] for f in v))] for m in ("order", "once")})
        raise SystemExit
    part, k, of = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    if part == "fresh" and not (two.OUT / "place_marks.json").exists():
        raise SystemExit("the marks are not fixed yet")
    with (two.OUT / f"work_place_{part}_{k}.jsonl").open("x", encoding="utf-8", newline="") as f:
        for s in range(BOOKS):
            if s % of == k:
                for job in JOBS:
                    f.write(json.dumps({"kind": job[0], "group": job[1], "share": job[2], "seed": s, "figures": two.figures(one(part, *job, s), place=True)}) + "\n")
                    f.flush()
