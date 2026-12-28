"""Round 37, labels and body text: the measuring part. It takes pages, from the door or made up, and gives numbers and places.

Five counted tests:
    GATHER   question A, main     label words that come back in body text: are their uses on fewer pages than those of ordinary words?
    ALIKE    question A, second   are their uses in more alike surroundings (word before, word after, place in line, first line)?
    KIND     question B, main     the same word as a label on two pages: is the kind of drawing the same more often than chance?
    BESIDE   question C, main     recipe pages: is a label, in any of nine forms, in the passage beside its own row more than in the
                                  passages of the other rows of the page?
    PAGE     question C, second   is a label, in any form, on its own page more than on other pages of its part, over and above what
                                  ordinary words of that page do?
A page's labels (for BESIDE: a row's labels) always move together. A scribe who copies words written a moment ago would tie labels to
the text next to them without any meaning, so BESIDE and PAGE leave out every line with a word within 25 typed words of the label. No word is ever returned: only numbers, and places in links().
"""
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np  # noqa: E402
from recipe_core import page_from_lines  # noqa: E402

SEED, SHUFFLES, ALPHA = 20261237, 10000, .05
COMMON = 15                                              # a word used more often than this in a part is no name: left out of question A
CLOSE = 25                                               # words
SEALED = ("f8", "f48", "f49", "f51")
TESTS = {"GATHER": "label words that come back gather on few pages", "ALIKE": "their surroundings are alike",
         "KIND": "the same label word, the same kind of drawing", "BESIDE": "a label hides in the passage beside it",
         "PAGE": "a label hides on its own page"}
QUESTION = {"A": "GATHER", "B": "KIND", "C": "BESIDE"}           # the main test of each question
KINDS = {"Lc": "jar", "Lf": "small plant", "Lp": "big plant", "Ln": "figure", "Lz": "figure", "Lt": "tub", "Ls": "star"}
FORMS = ("as it stands", "one sign away", "first two signs", "first three signs", "first and last sign", "inside a longer word",
         "split over two words", "front two signs off", "last two signs off")
SIGN = {"cth": "", "ckh": "", "cph": "", "cfh": "", "ch": "", "sh": ""}
_SIGN = re.compile("|".join(SIGN))


def whole(w):
    """Two signs or more, none of them unreadable."""
    return len(w) > 1 and "?" not in w


def signs(word):
    """The word with each written sign as one character."""
    return _SIGN.sub(lambda m: SIGN[m.group()], word)


# ------------------------------------------------------------------------------------------------ the pages as plain lists
class Book:
    def __init__(self, pages):
        self.pages = [p for p in pages if p.leaf not in SEALED]
        self.part = [f"{p.section} {p.language}".strip() for p in self.pages]
        self.labels = []                                  # (page number, word, line kind, place, how many words stand before it on the page)
        self.body = []                                    # per page: list of (line number, words, in first line of paragraph)
        self.text = []                                    # per page: lines of body and ring text, as (words before it on the page, words)
        for i, p in enumerate(self.pages):
            body, text, before = [], [], 0
            for l in p.lines:
                ws = [signs(w) for w in l.words]
                if l.kind[0] == "L":
                    self.labels += [(i, w, l.kind, f"{p.name}.{l.number}.w{k}", before + k - 1) for k, w in enumerate(ws, 1)
                                    if whole(w)]
                elif ws:
                    text.append((before, ws))
                    if l.kind[0] == "P":
                        body.append((l.number, ws, l.starts_paragraph))
                before += len(ws)
            self.body.append(body)
            self.text.append(text)


def p_of(seen, null):
    return (1 + int((null >= seen - 1e-9).sum())) / (1 + len(null))


def flips(values, groups, rng, n):
    """Chance value of the sum of values when each group's sum keeps or changes its sign as a whole."""
    keys = {g: k for k, g in enumerate(dict.fromkeys(groups))}
    sums = np.zeros(len(keys))
    for v, g in zip(values, groups):
        sums[keys[g]] += v
    return p_of(sums.sum(), (rng.integers(0, 2, (n, len(sums))) * 2 - 1) @ sums)


# ------------------------------------------------------------------------------------------------ question A
def size_class(n):
    return n if n < 6 else 6 if n < 9 else 9


def share(values):
    """Share of the pairs of uses that agree; None agrees with nothing."""
    n = len(values)
    return sum(c * (c - 1) for v, c in Counter(values).items() if v is not None) / (n * (n - 1))


def features(uses):
    """uses: (page, before, after, place in line, first line of paragraph)."""
    return [share([u[k] for u in uses]) for k in range(5)]


def returns(book, rng, n):
    """GATHER and ALIKE. One case: a label word with 2 to 15 body uses in some part, its own labelled pages left out."""
    label_pages, first = defaultdict(set), {}
    for i, w, kind, _, _ in book.labels:
        label_pages[w].add(i)
        first.setdefault(w, (i, kind))
    found = defaultdict(list)                             # label word -> [(its two figures, those of dealt ordinary words, places)]
    for part in sorted(set(book.part)):
        use = defaultdict(list)
        for i, body in enumerate(book.body):
            if book.part[i] != part:
                continue
            for number, ws, start in body:
                for k, w in enumerate(ws):
                    use[w].append((i, ws[k - 1] if k else None, ws[k + 1] if k + 1 < len(ws) else None,
                                   "first" if not k else "last" if k + 1 == len(ws) else "in", bool(start), f"{number}.w{k + 1}"))
        if len({u[0] for us in use.values() for u in us}) < 4:
            continue
        cells = defaultdict(list)                         # ordinary words by how often, how long, and whether they open with "o"
        for w, us in use.items():
            if 1 < len(us) <= COMMON and len(w) > 1 and w not in label_pages:
                f, c, m = features(us), size_class(len(us)), min(7, max(3, len(w)))
                for key in ((c, m, w[0] == "o"), (c, m), (c,)):
                    cells[key].append(f)
        ready = {}
        for w in sorted(label_pages):
            us = [u for u in use.get(w, ()) if u[0] not in label_pages[w]]
            if not 1 < len(us) <= COMMON:
                continue
            c, m = size_class(len(us)), min(7, max(3, len(w)))
            key = next((k for k in ((c, m, w[0] == "o"), (c, m), (c,)) if len(cells[k]) >= 12), None)
            if key is None:
                continue
            if key not in ready:
                a = np.array(cells[key])
                mean, sd = a.mean(0), np.maximum(a.std(0), .05)
                z = (a - mean) / sd
                ready[key] = (mean, sd, np.stack([z[:, 0], z[:, 1:].mean(1)]))
            mean, sd, others = ready[key]
            z = (np.array(features(us)) - mean) / sd
            found[w].append((z[0], z[1:].mean(), others[:, rng.integers(others.shape[1], size=n)],
                             [f"{book.pages[u[0]].name}.{u[5]}" for u in us]))
    items = [(np.mean([f[0] for f in fs]), np.mean([f[1] for f in fs]), *first[w]) for w, fs in found.items()]
    dealt = [np.mean([f[2] for f in fs], axis=0) for fs in found.values()]
    places = [(w, [x for f in fs for x in f[3]]) for w, fs in found.items()]
    out = {}
    for k, name in enumerate(("GATHER", "ALIKE")):
        if len(items) < 5:
            out[name] = dict(cases=len(items), size=0., p=1.)
            continue
        v = np.array([it[k] for it in items])
        by_draw = p_of(v.sum(), np.sum([d[k] for d in dealt], axis=0))
        by_page = flips(v, [it[2] for it in items], rng, n)
        out[name] = dict(cases=len(items), size=round(float(v.mean()), 3), p=max(by_draw, by_page),
                         p_against_ordinary_words=by_draw, p_pages_as_groups=by_page,
                         jars=alone(v, [it[3] == "Lc" for it in items]), small_plants=alone(v, [it[3] == "Lf" for it in items]))
    return out, [(items[j][0], *places[j]) for j in range(len(items))]


def alone(values, chosen):
    v = [x for x, c in zip(values, chosen) if c]
    return dict(cases=len(v), size=round(float(np.mean(v)), 3) if v else None)


# ------------------------------------------------------------------------------------------------ question B
def kinds(book, rng, n):
    """KIND. Only pages with two or more kinds of drawing can tell; the kinds turn round the page's typed order as a ring."""
    on = defaultdict(list)
    for i, w, kind, _, _ in book.labels:
        if kind in KINDS:
            on[i].append((w, KINDS[kind]))
    mixed = {i for i, ls in on.items() if len({k for _, k in ls}) > 1}
    names = sorted(set(KINDS.values()))
    where, tag, group = [], [], []
    for i in sorted(on):
        where += [(i, j) for j in range(len(on[i]))]
        group += [i] * len(on[i])
        tag += [names.index(k) for _, k in on[i]]
    at, tag, group = {x: k for k, x in enumerate(where)}, np.array(tag, int), np.array(group, int)
    spots = defaultdict(list)
    for i, ls in on.items():
        for j, (w, _) in enumerate(ls):
            spots[w].append((i, j))
    a, b, weight, jar, words = [], [], [], [], 0
    for w in sorted(spots):
        pairs = [(at[x], at[y]) for k, x in enumerate(spots[w]) for y in spots[w][k + 1:] if x[0] != y[0] and (x[0] in mixed or y[0] in mixed)]
        if not pairs:
            continue
        words += 1
        for x, y in pairs:
            a.append(x), b.append(y), weight.append(1 / len(pairs))
            jar.append(names[tag[x]] == "jar" or names[tag[y]] == "jar")
    if words < 2:
        return dict(cases=words, size=0., p=1.)
    a, b, weight = np.array(a), np.array(b), np.array(weight)
    turned = np.tile(tag, (n, 1))
    for i in mixed:
        k = np.flatnonzero(group == i)
        turned[:, k] = tag[k][(np.arange(len(k)) + rng.integers(len(k), size=(n, 1))) % len(k)]
    null, seen = ((turned[:, a] == turned[:, b]) * weight).sum(1), ((tag[a] == tag[b]) * weight).sum()
    return dict(cases=words, size=round(float((seen - null.mean()) / words), 3), p=p_of(seen, null), share_same_kind=round(float(seen / words), 3),
                share_by_luck=round(float(null.mean() / words), 3), pairs_with_a_jar=int(sum(jar)))


# ------------------------------------------------------------------------------------------------ question C
def cut_one(w):
    return {w[:i] + w[i + 1:] for i in range(len(w))}


def hide_one(w):
    return {w[:i] + "?" + w[i + 1:] for i in range(len(w))}


class Text:
    """A stretch of text, ready to be asked for the nine forms of a label."""

    def __init__(self, lines):
        self.words = set(w for ws in lines for w in ws)
        self.split = {ws[k] + ws[k + 1] for ws in lines for k in range(len(ws) - 1)}
        self.cut = set().union(*map(cut_one, self.words)) if self.words else set()
        self.hidden = set().union(*map(hide_one, self.words)) if self.words else set()
        self.inner = {w[a:b] for w in self.words for a in range(len(w)) for b in range(a + 3, len(w) + 1) if b - a < len(w)}

    def forms(self, w):
        v, m = self.words, len(w)
        return (w in v, w in self.cut or bool(cut_one(w) & v) or bool(hide_one(w) & self.hidden), m >= 4 and w[:2] in v, m >= 5 and w[:3] in v,
                m >= 4 and w[0] + w[-1] in v, m >= 3 and w in self.inner, m >= 3 and w in self.split, m >= 5 and w[2:] in v,
                m >= 5 and w[:-2] in v)


def score(hits):
    """hits: words x texts x forms. How surprising the rarest form found is: rare on the other texts counts more. Words x texts."""
    hits = np.asarray(hits, bool)
    texts = hits.shape[1]
    rate = (1 + hits.sum(1, keepdims=True) - hits) / texts            # the text itself is left out of its own rate
    return np.where(hits, -np.log(np.minimum(rate, 1)), 0).max(2)


def rows(book):
    """The recipe pages as rows: [(page number, [(label, kind, place)], [lines])], paired by the rule of RECIPE-PLAN.md."""
    out = []
    for i, p in enumerate(book.pages):
        if p.section != "pharmaceutical":
            continue
        lines = []
        for l in p.lines:                                 # a paragraph is kept as its lines, a label as its place
            ws = [signs(w) for w in l.words]
            if l.kind[0] == "L":
                ws = [(w, l.kind, f"{p.name}.{l.number}.w{k}") for k, w in enumerate(ws, 1) if whole(w)]
            else:
                ws = [ws]
            lines.append((l.kind, ws, l.starts_paragraph, l.ends_paragraph))
        for g in page_from_lines(p.name, lines).groups:
            text, far, before = [ws for para in g.paras for ws in para], [], 0
            for ws in text:                               # leave out the lines that start within 25 words of the labels
                if before >= CLOSE:
                    far.append(ws)
                before += len(ws)
            if g.labels and any(far):
                out.append((i, [x for x, _ in g.labels], far))
    return out


def beside(book, rng, n):
    all_rows = rows(book)
    if len(all_rows) < 4:
        return dict(cases=0, size=0., p=1.), []
    texts = [Text(r[2]) for r in all_rows]
    labels = [(k, x) for k, r in enumerate(all_rows) for x in r[1]]
    hits = np.array([[t.forms(x[0]) for t in texts] for _, x in labels])
    s = score(hits)
    page, own = np.array([r[0] for r in all_rows]), np.array([k for k, _ in labels])
    # what each passage catches of the labels of other pages is taken off, so that long passages gain nothing
    s = s - np.array([s[page[own] != page[t], t].mean() for t in range(len(all_rows))])
    block = np.zeros((len(all_rows),) * 2)
    np.add.at(block, own, s)
    groups = [np.flatnonzero(page == i) for i in dict.fromkeys(page.tolist()) if (page == i).sum() > 1]
    use = np.concatenate(groups)
    cases = int(sum(len(all_rows[k][1]) for k in use))
    total = np.zeros(n)
    for g in groups:
        order = rng.random((n, len(g))).argsort(1)
        total += block[g[None, :], g[order]].sum(1)
    seen, other = block[use, use].sum(), {}
    for j, (k, x) in enumerate(labels):
        mates = [t for t in np.flatnonzero(page == page[k]) if t != k]
        if mates:
            other[j] = s[j, k] - s[j, mates].mean()
    found = {f: [int(sum(hits[j, own[j], m] for j in other)), round(float(sum(hits[j, [t for t in np.flatnonzero(page == page[own[j]])
             if t != own[j]], m].mean() for j in other)), 1)] for m, f in enumerate(FORMS)}
    v, kind = list(other.values()), [labels[j][1][1] for j in other]
    links = [(other[j], labels[j][1][2], book.pages[page[own[j]]].name, [FORMS[m] for m in np.flatnonzero(hits[j, own[j]])])
             for j in other if other[j] > 0]
    return dict(cases=cases, rows=len(use), size=round(float((seen - total.mean()) / cases), 3), p=p_of(seen, total),
                forms_own_row_and_other_rows=found, jars=alone(v, [x == "Lc" for x in kind]),
                small_plants=alone(v, [x == "Lf" for x in kind])), links


def on_page(book, rng, n, each=4, most=60):
    """PAGE. Ordinary words of the same page are looked for in the same way: the lines close to the word itself are left out.
    What the text that is left catches of words from other pages is taken off, so that it does not matter how much was left."""
    diff, weight, split, links = [], [], defaultdict(list), []
    for part in sorted(set(book.part)):
        ids = [i for i, q in enumerate(book.part) if q == part and book.text[i]]
        mine = {i: [(w, k, at, spot) for j, w, k, at, spot in book.labels if j == i] for i in ids}
        if sum(bool(m) for m in mine.values()) < 3:
            continue
        texts = {i: Text([ws for _, ws in book.text[i]]) for i in ids}
        strange = [(i, w) for i in ids for _, ws in book.text[i] for w in ws if len(w) > 1]
        strange = [strange[k] for k in rng.integers(len(strange), size=60)]
        known = np.array([[texts[t].forms(w) for t in ids] for _, w in strange])
        for col, i in enumerate(ids):
            if not mine[i]:
                continue
            lines = book.text[i]
            pool = [(at + k, w) for at, ws in lines for k, w in enumerate(ws) if len(w) > 1]
            if len(pool) < 20:
                continue
            asked, m = [(spot, w) for w, _, _, spot in mine[i]], len(mine[i])
            for w, _, _, _ in mine[i]:                     # ordinary words as long as the labels, opening alike where that can be
                like = [x for x in pool if abs(len(x[1]) - len(w)) <= 1]
                like = [x for x in like if (x[1][0] == "o") == (w[0] == "o")] or like or pool
                asked += [like[rng.integers(len(like))] for _ in range(max(1, min(each, most // m)))]
            far, catch, hits, own = {}, {}, [], []
            guests = [k for k, (home, _) in enumerate(strange) if home != i][:40]
            for spot, w in asked:
                keep = tuple(k for k, (at, ws) in enumerate(lines) if at - spot > CLOSE or spot - (at + len(ws) - 1) > CLOSE)
                if keep not in far:
                    far[keep] = Text([lines[k][1] for k in keep])
                    there = known[guests].copy()
                    there[:, col] = [far[keep].forms(strange[k][1]) for k in guests]
                    catch[keep] = score(there)[:, col].mean()
                own.append(catch[keep])
                hits.append([(far[keep] if t == i else texts[t]).forms(w) for t in ids])
            s = score(hits)
            lift = s[:, col] - np.array(own) - np.delete(s, col, 1).mean(1)
            usual = lift[m:].mean()
            diff.append(lift[:m].mean() - usual)
            weight.append(m ** .5)
            for j, (_, kind, at, _) in enumerate(mine[i]):
                split[kind].append(lift[j] - usual)
                if lift[j] > 0:
                    links.append((lift[j], at, book.pages[i].name, [FORMS[f] for f in np.flatnonzero(hits[j][col])]))
    if len(diff) < 6:
        return dict(cases=len(diff), size=0., p=1.), []
    v = np.array(diff) * weight
    return dict(cases=len(diff), size=round(float(v.sum() / sum(weight)), 3), p=flips(v, range(len(v)), rng, n),
                **{name: alone(split[k], [True] * len(split[k])) for name, k in (("jars", "Lc"), ("small_plants", "Lf"))}), links


# ------------------------------------------------------------------------------------------------ all together
def measure(pages, shuffles=SHUFFLES, seed=SEED):
    """({test: numbers}, {test: links by place})."""
    book = Book(pages)
    rng = [np.random.default_rng([seed, k]) for k in range(4)]
    got, gathered = returns(book, rng[0], shuffles)
    got["KIND"] = kinds(book, rng[1], shuffles)
    got["BESIDE"], near = beside(book, rng[2], shuffles)
    got["PAGE"], far = on_page(book, rng[3], shuffles)
    at = defaultdict(list)
    for _, w, _, place, _ in book.labels:
        at[w].append(place)
    a = [dict(weight=round(float(z), 3), labels=at[w], body=places) for z, w, places in sorted(gathered, key=lambda x: -x[0]) if z > 0]
    c = [[dict(weight=round(float(z), 3), label=place, page=page, forms=forms) for z, place, page, forms in sorted(ls, key=lambda x: -x[0])]
         for ls in (near, far)]
    kind_of = {place: KINDS.get(kind) for _, _, kind, place, _ in book.labels}
    b = [{x: kind_of[x] for x in places} for places in at.values() if len({x.split(".")[0] for x in places if kind_of[x]}) > 1]
    return got, {"GATHER": a, "KIND": b, "BESIDE": c[0], "PAGE": c[1]}


def holm(ps):
    out, high = {}, 0.
    for k, name in enumerate(sorted(ps, key=ps.get)):
        high = max(high, (len(ps) - k) * ps[name])
        out[name] = min(1., high)
    return out


def judge(got, marks):
    """marks: {test: {"cases": fewest cases, "size": least size for a lead, "nothing": may it say nothing}}."""
    after, out = holm({t: got[t]["p"] for t in TESTS}), {}
    for t in TESTS:
        g, m = got[t], marks[t]
        if g["cases"] < m["cases"]:
            word = "cannot tell"
        elif after[t] <= ALPHA and g["size"] >= m["size"]:
            word = "lead"
        elif g["p"] > ALPHA and m["nothing"]:
            word = "nothing"
        else:
            word = "cannot tell"
        out[t] = dict(verdict=word, p_after_correction=round(after[t], 5), p=round(g["p"], 5), size=g["size"], cases=g["cases"])
    return out
