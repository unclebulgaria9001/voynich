"""Round 54, the trial: can measured spaces show split words? Made-up books and made-up widths only.

    python -I src/round54_trial.py score KIND FIRST LAST      # -> results/round54/work_*.jsonl
    python -I src/round54_trial.py check                      # -> results/round54/check.json, trial.json

plain     nobody splits a word. Widths follow the page, the line, the place, the signs and the words.
split     some long words are written with a gap in them, and that gap is narrower than a space between words.
wide      the same, but the gap is as wide as any space.
shape     nobody splits. Spaces are narrower where the signs on both sides (two each) often stand together inside words.
friends   nobody splits. Pairs of words the writer likes to put together are written closer.
In every kind up to 1 word in 50 is made of two others by rule, so that some pairs are joined by accident.
"""
import json
import math
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import round36_finder_text as T  # noqa: E402
import round46_make3 as make  # noqa: E402
import round53_trial as r53  # noqa: E402
import round54_gaps as gaps  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "results/round54"
KINDS = ("plain", "split", "wide", "shape", "friends")


def book(kind, seed):
    """-> (lines for gaps.score, how the book was made)"""
    rng = random.Random(f"round 54 {kind} {seed}")
    rows = [(p, l, list(ws)) for p, l, ws in make.rows(make.write(540000 + seed, {**make.SETTINGS, "split": 0.0}))]
    how = {}
    if kind == "friends" or rng.random() < .5:                  # favourite pairs may be there in any kind; only "friends" writes them closer
        rows = r53.favourites(rows, rng.uniform(.3, .8), rng)
    glued = how["glued"] = round(rng.uniform(0, .02), 4)       # words made of two others by rule, not by a missing gap: joined pairs by accident
    every = [w for _, _, ws in rows for w in ws]
    rows = [(p, l, [rng.choice(every) + rng.choice(every) if rng.random() < glued else w for w in ws]) for p, l, ws in rows]
    count = Counter(w for _, _, ws in rows for w in ws)
    spell = {w: tuple(T.spell(w)) for w in count}
    cuts = {w: [i for i in range(1, len(w)) if count[w[:i]] >= 3 and count[w[i:]] >= 3] for w in count}
    split = how["split"] = round(rng.uniform(.03, .15), 3) if kind in ("split", "wide") else 0.0
    closer = how["closer"] = {"split": round(rng.uniform(.3, .7), 2), "shape": round(rng.uniform(.4, 1.6), 2), "friends": round(rng.uniform(.4, 1.6), 2)}.get(kind, 0.0)
    # habits of the hand
    sign = {}
    side = lambda s, end: sign.setdefault((s, end), rng.gauss(0, .10))  # noqa: E731
    word = {}
    own = lambda w, end: word.setdefault((w, end), rng.gauss(0, .06))  # noqa: E731
    inside = Counter()
    for w, n in count.items():
        for i in range(1, len(spell[w])):
            inside[spell[w][max(0, i - 2):i], spell[w][i:i + 2]] += n
    many = sum(inside.values())
    pairs, first, second = Counter(), Counter(), Counter()
    for _, _, ws in rows:
        for x, y in zip(ws, ws[1:]):
            pairs[x, y] += 1
            first[x] += 1
            second[y] += 1
    total = sum(pairs.values())
    page_is, out = {}, []
    for p, _, ws in rows:
        page = page_is.setdefault(p, rng.gauss(1.6, .18))
        line, new, true = rng.gauss(0, .2), [], []
        for w in ws:
            if cuts[w] and rng.random() < split:
                i = rng.choice(cuts[w])
                new += [w[:i], w[i:]]
                true += [True, False]
            else:
                new.append(w)
                true.append(False)
        wide, lost = [], [rng.random() < .18 for _ in new]
        for j, (x, y) in enumerate(zip(new, new[1:])):
            a, b = spell.get(x) or tuple(T.spell(x)), spell.get(y) or tuple(T.spell(y))
            g = page + line + side(a[-1], 0) + side(b[0], 1) + own(x, 0) + own(y, 1) + rng.gauss(0, .38) - .4 * (j == len(new) - 2)
            if true[j]:
                g -= closer
            elif kind == "shape":
                g -= closer * min(1, math.log1p(inside[a[-2:], b[:2]] / many * 2000) / 3)
            elif kind == "friends":
                g -= closer * max(0, min(1, math.log(pairs[x, y] * total / (first[x] * second[y]))) if pairs[x, y] > 2 else 0)
            seen = rng.random() < (g - .5) / .5                 # the typist calls a narrow space unsure; those are not used
            wide.append(None if lost[j] or lost[j + 1] or not seen else round(g, 2))
        out.append((p.split("r")[0].split("v")[0], p, new, wide))
    return out, how


def one(kind, seed):
    lines, how = book(kind, seed)
    return {"kind": kind, "seed": seed, "how": how, "plain": gaps.score(lines), "more": gaps.score(lines, more=True)}


def lead(g):
    """The best pair of marks we found: clearly narrower, and more so than the pairs whose turned form is a word."""
    return g["joined"] <= -.05 and g["joined"] <= -3 * g["joined, error"] and g["joined"] - g["turned"] <= -.04


def check():
    rows = [r for k in KINDS for p in sorted(OUT.glob(f"work_{k}_*.jsonl")) for r in map(json.loads, p.read_text(encoding="utf-8").splitlines())]
    out = {k: {"books": sum(r["kind"] == k for r in rows), **{way: sum(r["kind"] == k and lead(r[way]) for r in rows) for way in ("plain", "more")}} for k in KINDS}
    (OUT / "check.json").write_text(json.dumps({"books called split, by kind": out}, indent=1) + chr(10), encoding="utf-8", newline="")
    (OUT / "trial.json").write_text("[" + chr(10) + ("," + chr(10)).join(map(json.dumps, rows)) + chr(10) + "]" + chr(10), encoding="utf-8", newline="")
    return out


if __name__ == "__main__":
    if sys.argv[1] == "check":
        print(json.dumps(check(), indent=1))
        raise SystemExit
    kind, a, z = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / f"work_{kind}_{a}.jsonl").open("w", encoding="utf-8", newline="") as f:
        for seed in range(a, z + 1):
            f.write(json.dumps(one(kind, seed)) + "\n")
            f.flush()
