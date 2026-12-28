"""Round 43, the proof: made-up books in the manuscript's page shape, with and without a rule that builds jar words from plant words.

    python -I src/round43_proof.py            # writes results/round43/books.jsonl
    python -I src/round43_proof.py summary    # sets the marks on half of the books with no rule, checks them on the rest; proof.json

The books are those of Round 37 (round37_proof.Maker: skribe text, https://github.com/quimqu/voynich-scribe, in the page shape of
data/outside/fakebooks/layout.json). No word of the manuscript is read.
"""
import json
import random
import sys
from collections import Counter, defaultdict
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402
import round37_proof as r37  # noqa: E402
import round43_core as core  # noqa: E402
from loader import ROOT, glyphs  # noqa: E402
from recipe_core import page_from_lines  # noqa: E402

OUT, BOOKS = ROOT / "results/round43/proof.json", ROOT / "results/round43/books.jsonl"
HABITS, FREE, TIED, SHUFFLES = r37.HABITS, 300, 50, 2000
RULES = ("first signs", "last signs", "first two signs", "front and back", "mixed pieces", "first signs, 1 in 4 wrong", "first signs, order lost",
         "front and back, 1 in 4 wrong", "length is the number of plants", "first signs, 3 spellings", "front and back, 3 spellings")
SHARES = (1., .75, .5, .25)
TOLD = ("plain", "one sign changed", "first three signs", "inside", "split", "cipher, 3 spellings")
FULL = (.5, .25, .1)
STRICT = core.ALPHA / len(core.TESTS)


def built(rule, plants, m):
    rng, g = m.rng, [glyphs(p) for p in plants]
    if rule.startswith("first signs"):
        out = [p[0] for p in g[:9]] if len(g) > 2 else [s for p in g for s in p[:2]]
        if "order lost" in rule:
            rng.shuffle(out)
    elif rule == "last signs":
        out = [p[-1] for p in g[:9]] if len(g) > 2 else [s for p in g for s in p[-2:]]
    elif rule == "first two signs":
        out = [s for p in g[:4] for s in p[:2]]
    elif rule.startswith("front and back"):
        out = g[0][:3] + g[-1][-3:]
    elif rule == "mixed pieces":
        out = []
        for p in rng.sample(g, min(3, len(g))):
            k = rng.randrange(max(1, len(p) - 1))
            out += p[k:k + 2]
    else:                                                  # the length alone
        out = [s for _ in range(4) for s in glyphs(m.new())][:max(2, len(g))]
    if "wrong" in rule:
        out = [rng.choice(m.stock) if rng.random() < .25 else s for s in out]
    if "spellings" in rule:                                # each sign is written afresh in one of three ways
        out = [random.Random(f"{s} {rng.randrange(3)}").choice(m.stock) for s in out]
    return "".join(out)


def plant(m, rule, share):
    """Give this share of the rows a jar word built from the row's plant words."""
    for p in m.lay:
        if p["section"] != "pharmaceutical":
            continue
        run = {"Lc": [], "Lf": []}
        for l in p["lines"] + [dict(kind="P", count=1, number=None)]:
            if not l["count"]:
                continue
            if l["kind"][0] == "L":
                run.setdefault(l["kind"], []).append(l["number"])
            elif any(run.values()):
                plants = [w for n in run["Lf"] for w in m.words[p["name"], n]]
                if plants and run["Lc"] and m.rng.random() < share:
                    m.words[p["name"], run["Lc"][0]][0] = built(rule, plants, m)
                run = {"Lc": [], "Lf": []}


def tell(m, form, share):
    """In this share of the rows the passage names every plant and the jar once, in this form."""
    for p in m.lay:
        if p["section"] != "pharmaceutical":
            continue
        lines = [(l["kind"], [(l["number"], k) for k in range(len(m.words.get((p["name"], l["number"]), ())))], l["starts"], l["ends"]) for l in p["lines"] if l["count"]]
        for g in page_from_lines(p["name"], lines).groups:
            passage = list(dict.fromkeys(n for para in g.paras for n, _ in para))
            if g.labels and passage and m.rng.random() < share:
                for (n, k), _ in g.labels:
                    name = m.new()
                    m.words[p["name"], n][k] = m.written(name, form)[0] if form.startswith("cipher") else name
                    m.put(p["name"], m.written(name, form), passage)


def listed(m, how, share):
    """In this share of the rows the passage is a list: a new name for each plant, with the same joining word (or word beginning) between."""
    text = [w for (n, l), ws in m.words.items() if n[:3] in ("f88", "f89", "f99", "f10") and (n, l) not in m.tags for w in ws]
    common = [w for w, _ in Counter(text).most_common(12)][2:]
    small, start, numbers = m.rng.choice(common), glyphs(m.rng.choice(common))[0], m.rng.sample(common, 6)
    for p in m.lay:
        if p["section"] != "pharmaceutical":
            continue
        lines = [(l["kind"], [(l["number"], k) for k in range(len(m.words.get((p["name"], l["number"]), ())))], l["starts"], l["ends"]) for l in p["lines"] if l["count"]]
        for g in page_from_lines(p["name"], lines).groups:
            plants, spots = sum(k == "Lf" for _, k in g.labels), [x for para in g.paras for x in para]
            if plants < 2 or not spots or m.rng.random() >= share:
                continue
            step = 1 if how == "word beginning" else 2
            at = m.rng.randrange(max(1, len(spots) - step * plants))
            for i in range(plants):
                for j, w in enumerate([m.rng.choice(numbers), m.new()] if how == "number words" else [m.new()] if i == 0 else [start + m.new()] if step == 1 else [small, m.new()]):
                    k = at + 2 * i + j if how == "number words" else at + step * i - (step - 1) + j if i else at
                    if 0 <= k < len(spots):
                        m.words[p["name"], spots[k][0]][spots[k][1]] = w


def one(job):
    what, seed = job
    m = r37.Maker(seed, what[1] if what[0] == "no rule" else "neighbours" if seed % 2 else "skribe")
    if what[0] == "rule":
        plant(m, *what[1:])
    if what[0] == "told":
        tell(m, *what[1:])
    if what[0] == "list":
        listed(m, *what[1:])
    got = core.measure(m.pages(), SHUFFLES, seed)
    return what, {t: {k: v[k] for k in ("cases", "size", "p")} for t, v in got.items()}


def make():
    jobs = [(("no rule", h), 5000 + s) for h in HABITS for s in range(FREE)] + [(("rule", r, s), 7000 + k) for r in RULES for s in SHARES for k in range(TIED)]
    jobs += [(("told", f, s), 9000 + k) for f in TOLD for s in FULL for k in range(TIED)]
    jobs += [(("list", f, s), 11000 + k) for f in ("joining word", "word beginning", "number words") for s in SHARES for k in range(TIED)]
    BOOKS.parent.mkdir(parents=True, exist_ok=True)
    with Pool(5) as pool, BOOKS.open("x", encoding="utf-8", newline="\n") as f:
        for k, (what, got) in enumerate(pool.imap(one, jobs, chunksize=4)):
            f.write(json.dumps([what, got]) + "\n")
            if k % 300 == 0:
                print(k, flush=True)


def summary():
    books = defaultdict(list)
    for line in BOOKS.read_text(encoding="utf-8").splitlines():
        what, got = json.loads(line)
        books[" | ".join(map(str, what))].append(got)
    free = {h: books[f"no rule | {h}"] for h in HABITS}
    half = FREE // 2
    size = {t: round(max(float(np.quantile([g[t]["size"] for g in rs[:half]], .99)) for rs in free.values()) + .005, 2) for t in core.TESTS}
    marks = {t: dict(cases=20, size=size[t], nothing=True) for t in core.TESTS}
    lead = lambda g: [t for t, v in core.judge(g, marks).items() if v["verdict"] == "lead"]  # noqa: E731
    alarms = {h: dict(books=len(rs) - half, any_lead=sum(bool(lead(g)) for g in rs[half:]), by_test={t: sum(t in lead(g) for g in rs[half:]) for t in core.TESTS})
              for h, rs in free.items()}
    low = {h: {t: round(sum(g[t]["p"] <= .05 for g in rs) / len(rs), 3) for t in core.TESTS} for h, rs in free.items()}
    seen = {k: {t: round(sum(g[t]["p"] <= STRICT and g[t]["size"] >= size[t] for g in rs) / len(rs), 2) for t in core.TESTS}
            for k, rs in books.items() if not k.startswith("no rule")}
    out = dict(least_size=size, false_leads=alarms, share_with_p_under_5_in_100=low, seen=seen, cases={t: sorted({g[t]["cases"] for rs in books.values() for g in rs}) for t in core.TESTS})
    OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({k: v for k, v in out.items() if k != "seen"}, indent=1))
    for k, v in seen.items():
        print(f"{k:50}", v)


if __name__ == "__main__":
    summary() if sys.argv[1:] == ["summary"] else make()
