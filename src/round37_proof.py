"""Round 37, the proof: made-up books in the manuscript's own page shape, with and without a tie between labels and text.

    python -I src/round37_proof.py            # about 40 minutes with 4 processes; writes results/round37/books.jsonl
    python -I src/round37_proof.py summary    # sets the marks on half of the books without a tie, checks them on the rest; proof.json

No word of the manuscript is read. The page shape is data/outside/fakebooks/layout.json (places and counts). The body text is
that of 20 skribe books (Quim Quadrada, https://github.com/quimqu/voynich-scribe, MIT), as they are or with their words shuffled.
Published figures set the labels: of 143 label words 96 never come back in body text, 16 come back once and 31 twice or more
(RECIPE-RESULT.md).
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
import fakebooks_read as fr  # noqa: E402
import round34_books as rb  # noqa: E402
import round37_core as core  # noqa: E402
from loader import ROOT, glyphs  # noqa: E402

OUT, BOOKS = ROOT / "results/round37/proof.json", ROOT / "results/round37/books.jsonl"
NEVER, ONCE = 96 / 143, 112 / 143
SHUFFLES, TIED, FREE = 1000, 40, 200
SHARES = (.8, .4, .2)
STRICT = core.ALPHA / len(core.TESTS)                     # a test is counted as seen only at the hardest step of the correction
HABITS = ("none", "skribe", "page", "neighbours", "page and neighbours")
FORMS = ("plain", "one sign changed", "first three signs", "first and last sign", "inside", "split", "front off", "back off", "word code",
         "cipher, 3 spellings", "cipher, 5 spellings")


def near(word, rng, stock):
    g = glyphs(word)
    g[rng.randrange(len(g))] = rng.choice(stock)
    return "".join(g)


class Maker:
    def __init__(self, seed, habit, thin=1.):
        self.rng = rng = random.Random(f"round 37 {seed} {habit}")
        self.back = thin * 31 / 143                        # share of labels that come back in the text; thin < 1: fewer than published
        self.words = {k: list(v) for k, v in (rb.bare if habit == "none" else rb.whole)(seed).items()}
        self.lay = [p for p in fr.layout() if p["lines"]]
        self.style = {p["name"]: p["language"] for p in self.lay}
        self.body = {p["name"]: [l["number"] for l in fr.paragraph_lines(p)] for p in self.lay}
        self.tags = {(p["name"], l["number"]): l["kind"] for p in self.lay for l in p["lines"] if l["kind"][0] == "L" and l["count"]}
        everything = [w for n, ls in self.body.items() for l in ls for w in self.words[n, l]]
        self.stock = [s for w in everything for s in glyphs(w)]
        self.everything = [w for w in everything if len(glyphs(w)) > 2]
        self.habits(habit)
        count = Counter(w for n, ls in self.body.items() for l in ls for w in self.words[n, l])
        self.known = set(count)
        often, once = defaultdict(list), [w for w, c in count.items() if c == 1 and len(glyphs(w)) > 1]
        for n, ls in self.body.items():
            often[self.style[n]] += [w for l in ls for w in self.words[n, l] if count[w] > 1 and len(glyphs(w)) > 1]
        for (n, l) in self.tags:
            pool = often[self.style[n]] or often["B"]
            line = []
            for _ in self.words[n, l]:
                u = rng.random()
                if "page" in habit and u < .3:               # labels share the page's pet words as often as the text does
                    line.append(rng.choice(self.pets[n]))
                else:
                    u = rng.random()
                    line.append(self.new() if u < NEVER else rng.choice(once) if u < ONCE else rng.choice(pool) if u > 1 - self.back else self.new())
            self.words[n, l] = line
        if "neighbours" in habit:
            self.copy_near(labels=True)

    def new(self):
        """A word that is nowhere in the text."""
        while True:
            w = near(near(self.rng.choice(self.everything), self.rng, self.stock), self.rng, self.stock)
            if w not in self.known:
                self.known.add(w)
                return w

    def habits(self, habit):
        """page: 3 words in 10 of a page come from its own 40 pet words."""
        if "page" in habit:
            self.pets = {}
            for p in self.lay:
                n = p["name"]
                own = [w for l in self.body[n] for w in self.words[n, l] if len(glyphs(w)) > 1] or self.everything
                self.pets[n] = [near(self.rng.choice(own), self.rng, self.stock) for _ in range(40)]
                for l in p["lines"]:
                    if l["count"] and l["kind"][0] != "L":
                        self.words[n, l["number"]] = [self.rng.choice(self.pets[n]) if self.rng.random() < .3 else w
                                                      for w in self.words[n, l["number"]]]

    def copy_near(self, labels):
        """neighbours: 1 word in 5, label or text, is copied from one of the 20 words before it on the page, half the time with a change."""
        for p in self.lay:
            last = []
            for l in p["lines"]:
                ws = self.words.get((p["name"], l["number"]), []) if l["count"] else []
                for k, w in enumerate(ws):
                    if last and self.rng.random() < .2:
                        w = self.rng.choice(last[-20:])
                        ws[k] = near(w, self.rng, self.stock) if self.rng.random() < .5 else w
                    last.append(ws[k])

    def labelled(self, share):
        pages = sorted({n for n, _ in self.tags})
        return set(self.rng.sample(pages, round(share * len(pages))))

    def put(self, page, words, lines=None):
        """Write words, side by side, over text words of the page."""
        lines = [l for l in lines or self.body[page] if len(self.words[page, l]) >= len(words)]
        if lines:
            ws = self.words[page, self.rng.choice(lines)]
            k = self.rng.randrange(len(ws) - len(words) + 1)
            ws[k:k + len(words)] = words

    # -------------------------------------------------------------------------------------------- the ties
    def written(self, name, form):
        rng, g = self.rng, glyphs(name)
        extra = [rng.choice(self.stock) for _ in range(rng.choice((1, 2)))]
        if form in ("plain", "word code"):                 # a code word stands for the name, always the same
            return [name]
        if form == "one sign changed":
            return [near(name, rng, self.stock)]
        if form == "first three signs":
            return ["".join(g[:3])]
        if form == "first and last sign":
            return [g[0] + g[-1]]
        if form == "inside":
            return ["".join(g + extra if rng.random() < .5 else extra + g)]
        if form == "split":
            k = rng.randint(1, len(g) - 1) if len(g) > 1 else 1
            return [w for w in ("".join(g[:k]), "".join(g[k:])) if w]
        if form == "front off":
            return ["".join(g[2:]) or name]
        if form == "back off":
            return ["".join(g[:-2]) or name]
        ways = int(form.split()[1])                        # each sign is dealt one of so many spellings, afresh each time
        return ["".join(random.Random(f"{s} {rng.randrange(ways)}").choice(self.stock) for s in g)]

    def hide(self, form, share, used=.8):
        """On this share of the labelled pages each label is a name, and 8 in 10 of them stand once in the text beside the row."""
        for page in self.labelled(share):
            spans, run = [], []                            # on a recipe page the passage typed after the row, else the whole page
            for l in next(p for p in self.lay if p["name"] == page)["lines"]:
                if not l["count"]:
                    continue
                if l["kind"][0] == "L":
                    if not run or run[1]:
                        run = [[], []]
                        spans.append(run)
                    run[0].append(l["number"])
                elif run and l["kind"][0] == "P":
                    run[1].append(l["number"])
            for a, b in zip(spans, spans[1:]):             # RECIPE-PLAN.md: a last row without a passage takes the second one above
                starts = [l["number"] for p in self.lay if p["name"] == page for l in p["lines"] if l["starts"]]
                if not b[1] and sum(x in starts for x in a[1]) > 1:
                    cut = max(k for k, x in enumerate(a[1]) if x in starts)
                    b[1], a[1] = a[1][cut:], a[1][:cut]
            recipe = page.startswith(("f88", "f89", "f99", "f10"))
            for labels, passage in spans:
                for l in labels:
                    for k in range(len(self.words[page, l])):
                        name = self.words[page, l][k] = self.written(self.new(), form)[0] if form.startswith("cipher") else self.new()
                        if self.rng.random() < used:
                            text = self.written(name, form)
                            if (passage if recipe else self.body[page]):
                                self.put(page, text, passage if recipe else None)

    def come_back(self, share, gathered, phrase, ways=1):
        """On this share of the labelled pages the labels that come back in the text are names, 2 to 6 uses each."""
        rng = self.rng
        homes = {s: [n for n in self.body if self.style[n] == s and len(self.body[n]) > 5 and n not in {q for q, _ in self.tags}] for s in "AB"}
        frame = {s: [rng.choice(self.everything) for _ in range(4)] for s in "AB"}
        for page in self.labelled(share):
            for (n, l) in self.tags:
                if n != page:
                    continue
                for k, w in enumerate(self.words[n, l]):
                    if rng.random() > self.back:
                        continue
                    s = self.style[n] or "B"
                    name = self.words[n, l][k] = self.new()
                    part = rng.sample(homes[s], 2) if gathered else homes[s]
                    for _ in range(rng.randint(2, 6)):
                        text = self.written(name, f"cipher, {ways} spellings") if ways > 1 else [name]
                        self.put(rng.choice(part), ([rng.choice(frame[s])] if phrase and rng.random() < .7 else []) + text)

    def pages(self):
        return fr.as_pages(self.words)


def drawn_again(seed, words, right, habit="none"):
    """Labels in which exactly so many words stand on two pages, one of them with several kinds of drawing. right: the share of these
    words that go with one kind of thing. All other labels are new words."""
    m = Maker(seed, habit)
    spots = defaultdict(list)
    for (n, l), kind in m.tags.items():
        for k in range(len(m.words[n, l])):
            m.words[n, l][k] = m.new()
            if kind in core.KINDS:
                spots[n].append((l, k, core.KINDS[kind]))
    mixed, free = [n for n in spots if len({x[2] for x in spots[n]}) > 1], [(n, *x) for n in spots for x in spots[n]]
    todo = [(n, *x) for n in mixed for x in spots[n]]
    m.rng.shuffle(todo)
    taken = set()
    for a in todo:
        if words == 0:
            break
        same = m.rng.random() < right
        near_ = [b for b in free if b[0] != a[0] and b not in taken and (not same or b[3] == a[3])]
        if a in taken or not near_:
            continue
        b = m.rng.choice(near_)
        m.words[b[0], b[1]][b[2]] = m.words[a[0], a[1]][a[2]]
        taken |= {a, b}
        words -= 1
    return m


def one(job):
    what, seed = job
    if what[0] == "drawn again":
        book = core.Book(drawn_again(seed, *what[1:]).pages())
        return what, {"KIND": {k: v for k, v in core.kinds(book, np.random.default_rng(seed), SHUFFLES).items() if k in ("cases", "size", "p")}}
    m = Maker(seed, what[1]) if what[0] == "no tie" else Maker(seed, "skribe", what[3] if what[0] == "come back" else 1.)
    if what[0] == "hidden":
        m.hide(what[1], what[2])
    elif what[0] == "come back":
        m.come_back(what[1], *what[2])
    got, _ = core.measure(m.pages(), SHUFFLES, seed)
    return what, {t: {k: v[k] for k in ("cases", "size", "p")} for t, v in got.items()}


def jobs(first=1000):
    todo = [("no tie", h) for h in HABITS]
    ties = [("hidden", f, s) for f in FORMS for s in SHARES]
    ties += [("come back", s, way, 1.) for way in ((True, False), (False, True), (True, True), (True, True, 3), (True, True, 5)) for s in SHARES]
    ties += [("come back", .8, way, thin) for way in ((True, False), (False, True)) for thin in (.5, .25, .12, .05)]
    again = [("drawn again", w, r) for r in (0., .4, .8) for w in (5, 10, 15, 20, 30, 40)]
    return ([(j, first + s) for j in todo for s in range(FREE)] + [(j, first + 500 + s) for j in ties for s in range(TIED)]
            + [(j, first + s) for j in again for s in range(FREE // 2)])


def make():
    BOOKS.parent.mkdir(parents=True, exist_ok=True)
    with Pool(4) as pool, BOOKS.open("x", encoding="utf-8", newline="\n") as f:
        for k, (what, got) in enumerate(pool.imap(one, jobs(), chunksize=4)):
            f.write(json.dumps([what, got]) + "\n")
            if k % 300 == 0:
                f.flush()
                print(k, flush=True)


def summary():
    rows = defaultdict(list)
    for line in BOOKS.read_text(encoding="utf-8").splitlines():
        what, got = json.loads(line)
        rows[" | ".join(map(str, what))].append(got)
    free = [rows[f"no tie | {h}"] for h in HABITS]

    # the least size of a lead: what 99 in 100 of the first half of the no-tie books stay under, for the worst habit
    size = {t: max(float(np.quantile([g[t]["size"] for g in rs[:FREE // 2]], .99)) for rs in free) for t in core.TESTS}
    size["KIND"] = max(size["KIND"], .1)
    size = {t: round(v + .005, 2) for t, v in size.items()}

    def seen(rs, t):
        return round(sum(g[t]["p"] <= STRICT and g[t]["size"] >= size[t] for g in rs) / len(rs), 3)
    marks = {t: {"cases": 0, "size": size[t], "nothing": True} for t in core.TESTS}
    alarms = {}
    for h, rs in zip(HABITS, free):
        leads = [[t for t, v in core.judge(g, marks).items() if v["verdict"] == "lead"] for g in rs[FREE // 2:]]
        alarms[h] = dict(books=len(leads), any_lead=sum(map(bool, leads)), by_test={t: sum(t in l for l in leads) for t in core.TESTS})
    power = {k: {t: seen(rs, t) for t in rs[0]} for k, rs in rows.items() if not k.startswith("no tie")}
    cases = {k: {t: float(np.median([g[t]["cases"] for g in rs])) for t in rs[0]} for k, rs in rows.items()}
    out = dict(least_size=size, strict_mark=STRICT, false_leads=alarms, seen=power, middle_cases=cases)
    OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({k: out[k] for k in ("least_size", "false_leads")}, indent=1))
    for k, v in power.items():
        print(f"{k:55}", v, cases[k])


if __name__ == "__main__":
    summary() if sys.argv[1:] == ["summary"] else make()
