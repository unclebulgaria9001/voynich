"""Round 36, the dressing: one layer of habits put on every made-up book in the same way, message or not.

    from round36_dress import dress, undress, canon, layout_pages

dress() is given pages -> lines -> plain ("bare") words and an empty page shape. It is never told whether there is a
message. One kind of book (a message in which of two spellings is used) hands it a list of spelling choices it must
keep; for every other book that list is empty.

What it does, and where the size comes from (no page of the manuscript is measured here):
  page spelling    five two-way choices (k/t, ch/sh, e/ee, ain/aiin, y/dy). A rate for each folded sheet, a smaller
                   shift for each page. Spreads: results/pagetail.json, as published in PAGETAIL and HELDBACK-RESULT.md
  the tie          a word that starts with a tall or bench sign may take o, qo, y or d in front (how often: skribe rules, R2.3);
                   which one goes with the last sign of the word before, inside a line only. q before o in other words as well
  slips            one sign added, dropped or changed; chosen so that it suits the word before and looks like a word
  line starts      d, s or y put in front of a line's first word; the first sign of the line above is avoided
  paragraph starts a tall sign or "pol" put in front; k and t written p and f along the first line
  line ends        an m ending on some last words
  doubled words    double_words(): a word is sometimes written twice running; the reader takes a run of words as one shorter
  word reuse       how often a spelling comes back within 10 and within 60 words is steered to one level for all books
  different words  the number of different words is steered along one curve for all books, by more or fewer slips
Published figures: HELDBACK-RESULT.md, RESULTS.md, ROUND29-RESULT.md, and the table in the write-up of Quim Quadrada's
skribe, https://github.com/quimqu/voynich-scribe (MIT).

undress() needs the word list of the book (part of its key) and gives the bare words back. The writer checks each word
with that same reader before it is put down, and puts it down without the habit if it would be misread.
"""
import json
import math
import random
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LAYOUT = ROOT / "data/outside/fakebooks/layout.json"

TALL = {"k": 0, "p": 0, "ckh": 0, "cph": 0, "t": 1, "f": 1, "cth": 1, "cfh": 1}
PLAIN_TALL = ("k", "t", "p", "f")
SIGNS = ("a", "o", "e", "y", "d", "l", "r", "s", "i", "n", "m", "q", "k", "t", "p", "f", "ch", "sh", "ckh", "cth", "cph", "cfh")
MARKS = ("d", "s", "y")
FREE = ("a", "o", "e", "y", "d", "l", "r", "s", "i", "n")                 # the signs a slip may touch
SWITCH = ("kt", "chsh", "e", "ain", "dy")
# mean rate of the second form in Currier A and B, and the page spread once chance is taken off (B: results/pagetail.json;
# A: CURRIER-A.md, no page setting for ain; the dy rates are our own round choice)
MEAN = {"A": {"kt": .40, "chsh": .27, "e": .36, "ain": .84, "dy": .12}, "B": {"kt": .332, "chsh": .32, "e": .36, "ain": .628, "dy": .62}}
SPREAD = {"kt": .084, "chsh": .107, "e": .092, "ain": .187, "dy": .12}

DEFAULT = {"types": 8200, "once": .70, "mark": .50, "avoid": .25, "para": .97, "pol": .075, "first pf": .62, "m": .95,
           "sheet share": .85, "slip": .05, "tie": 2.4, "spread": 1.9, "again 10": .03, "again 60": .13}


# ------------------------------------------------------------------------------------------------ signs
def signs(word):
    out, i = [], 0
    while i < len(word):
        for n in (3, 2, 1):
            if word[i:i + n] in SIGNS:
                out.append(word[i:i + n])
                i += n
                break
        else:
            return ()
    return tuple(out)


def canon(g):
    """The bare form: both forms of every two-way choice count as one, and a q before o is taken off."""
    if len(g) > 1 and g[0] in ("q", "o", "y", "d"):                    # a loose front before a tall or bench sign
        rest = g[2:] if g[:2] == ("q", "o") else g[1:]
        if rest and (rest[0] in TALL or rest[0] in ("ch", "sh")) and g[0] != ("d" if rest[0] in TALL else ""):
            g = rest
    g = tuple("k" if s in PLAIN_TALL else "ckh" if s in ("ckh", "cth", "cph", "cfh") else "ch" if s == "sh" else s for s in g)
    if g[:2] == ("q", "o"):
        g = g[1:]
    if g[-1:] == ("n",):
        k = len(g) - 1
        while k and g[k - 1] == "i":
            k -= 1
        if k < len(g) - 1:
            return g[:k] + ("i", "n")
    if g[-2:] == ("d", "y") and len(g) > 2 and g[-3] in ("e", "ch"):
        g = g[:-2] + ("y",)
    if g[-1:] == ("y",):
        k = len(g) - 1
        while k and g[k - 1] == "e":
            k -= 1
        if k < len(g) - 1:
            g = g[:k] + ("e", "y")
    return g


FRONTS = {"tall": {(): .26, ("o",): .33, ("q", "o"): .34, ("y",): .07},
          "bench": {(): .90, ("o",): .03, ("q", "o"): .02, ("y",): .02, ("d",): .03}}


def loose_front(g, before, r, shapes, tie, rng):
    """Picks what stands before a word's first tall or bench sign, by the word before and the sheet's likes."""
    table = FRONTS["tall" if g[0] in TALL else "bench"] if g[0] in TALL or g[0] in ("ch", "sh") else None
    if table is None:
        return g
    fronts = list(table)
    w = [table[f] * (r["sheet likes"].get(f[0], math.exp(r["q"])) if f else 1)
         * (shapes.fit(before, (f + g)[0]) ** tie if before else 1) for f in fronts]
    return rng.choices(fronts, w)[0] + g


def choice_of(g):
    """Which form of k/t the first tall sign has: 0, 1, or None."""
    return next((TALL[s] for s in g if s in TALL), None)


def render(w, rates, rng, kt=None):
    """A bare word in the page's spelling."""
    g, v = list(w), None
    for i, s in enumerate(g):
        if s in ("k", "ckh"):
            v = kt if kt is not None and v is None else int(rng.random() < rates["kt"])
            g[i] = {"k": "kt", "ckh": ("ckh", "cth")}[s][v]
        elif s == "ch" and rng.random() < rates["chsh"]:
            g[i] = "sh"
    if g[-2:] == ["i", "n"]:
        if rng.random() < rates["ain"]:
            g.insert(-1, "i")
    elif g[-1] == "y" and len(g) > 1 and g[-2] in ("e", "ch"):
        if g[-2] == "e" and rng.random() < rates["e"]:
            g.insert(-1, "e")
        if rng.random() < rates["dy"]:
            g.insert(-1, "d")
    return tuple(g)


# ------------------------------------------------------------------------------------------------ the reader
def shorter(w):
    return {w[:i] + w[i + 1:] for i in range(len(w))}


class WordList:
    """The book's own word list, with a quick way to find words one sign away."""

    def __init__(self, words):
        self.words = set(words)
        self.near = defaultdict(set)
        for w in self.words:
            self.near[w].add(w)
            for x in shorter(w):
                self.near[x].add(w)

    def one_away(self, w):
        got = set(self.near.get(w, ()))
        for x in shorter(w):
            if x in self.words:
                got.add(x)
            for y in self.near.get(x, ()):
                if len(y) == len(w) and sum(a != b for a, b in zip(w, y)) == 1:
                    got.add(y)
        got.discard(w)
        return got


def read_word(g, V, first=False, para=False, last=False):
    """(bare word or None, signs with any mark taken off)."""
    c = canon(g)
    if para and len(g) > 1:                                          # a tall sign that starts a paragraph is a mark, if it can be
        for x in ([g[3:]] if g[:3] == ("p", "o", "l") else []) + ([g[1:]] if g[0] in PLAIN_TALL else []):
            if x and canon(x) in V.words:
                return canon(x), x
    if c in V.words:
        return c, g
    if last and g[-1:] == ("m",):
        a = c[:-1]
        got = [x for x in ((a + e) for e in (("i", "n"), ("r",), ("l",))) if x in V.words]
        if len(got) == 1:
            return got[0], g
    if first and len(g) > 1 and g[0] in MARKS and canon(g[1:]) in V.words:
        return canon(g[1:]), g[1:]
    got = V.one_away(c)
    return (next(iter(got)) if len(got) == 1 else None), g


def double_words(words, n, rng, share=.009):
    """Doubled words, before the page is filled: some words are written twice running, so that `share` of all n places repeat the
    place before. A run of equal words that is meant is written one longer. Gives back n words at most."""
    meant = sum(a == b for a, b in zip(words, words[1:])) / max(len(words), 1)
    p, out, run = max(0.0, share - 2 * meant), [], 1
    for i, w in enumerate(words):
        out.append(w)
        run = run + 1 if i and words[i - 1] == w else 1
        if i + 1 < len(words) and words[i + 1] == w:
            continue
        if run > 1 or rng.random() < p:
            out.append(w)
    return out[:n]


def single_words(words):
    """The reader's way back: a run of two or more equal words is read as one shorter."""
    return [w for i, w in enumerate(words) if w is None or not (i and words[i - 1] == w and (i + 1 == len(words) or words[i + 1] != w))]


# ------------------------------------------------------------------------------------------------ the page shape
def layout_pages():
    """Paragraph lines of every page: name, sheet, section, language, [(line number, words, starts, ends)]."""
    out, seen = [], {}
    for p in json.loads(LAYOUT.read_text(encoding="utf-8"))["pages"]:
        lines = [(l["number"], l["count"], l["starts"], l["ends"]) for l in p["lines"] if l["kind"][0] == "P" and l["count"]]
        if lines:
            q = seen.setdefault(p["quire"], len(seen))
            out.append({"name": p["name"], "sheet": f"{q}.{p['bifolio']}", "section": p["section"],
                        "language": p["language"] or "A", "lines": lines})
    return out


# ------------------------------------------------------------------------------------------------ the writer
def logit(p):
    p = min(max(p, .02), .98)
    return math.log(p / (1 - p))


def page_rates(pages, setting, rng):
    out, sheets = [], {}
    for p in pages:
        s = sheets.setdefault(p["sheet"], {k: rng.gauss(0, 1) for k in SWITCH + ("q", "mark") + FREE})
        r, a = {}, setting["sheet share"]
        for k in SWITCH:
            m = MEAN[p["language"]][k]
            sd = SPREAD[k] * setting["spread"] / (m * (1 - m))
            if k == "ain" and p["language"] == "A":
                sd *= .2
            x = logit(m) + sd * (math.sqrt(a) * s[k] + math.sqrt(1 - a) * rng.gauss(0, 1))
            r[k] = 1 / (1 + math.exp(-x))
        r["q"] = .5 * s["q"]
        r["sheet likes"] = {x: math.exp(1.0 * s[x]) for x in FREE}
        r["mark"] = [math.exp(.5 * s["mark"] * d) * w for d, w in zip((1, 0, -1), (.42, .22, .36))]
        out.append(r)
    return out


def dress(pages, lines, shapes, setting=None, seed=0, forced=None):
    """lines: pages -> lines -> bare words. shapes: word shapes (see round36_books.Shapes): .look(word), .fit(last, first).
    forced: {(page, line, place): 0 or 1}: keep the page's favourite form of k/t (0) or the other one (1).
    Returns (pages -> lines -> written words, facts)."""
    S = dict(DEFAULT, **(setting or {}))
    rng, forced = random.Random(seed), forced or {}
    V = WordList({w for p in lines for l in p for w in l})
    total = sum(len(l) for p in lines for l in p)
    rates = page_rates(pages, S, rng)
    used, once, forms = Counter(), 0, defaultdict(list)
    done, facts, out = 0, Counter(), []
    last_use, recent, again10, again60 = {}, defaultdict(list), 0, 0
    known = defaultdict(list)                                       # spellings of a word already used

    def ok(g, w, **place):
        return read_word(g, V, **place)[0] == w

    for pi, (page, body) in enumerate(zip(pages, lines, strict=True)):
        r, above, made = rates[pi], None, []
        favourite = int(r["kt"] > .5)
        first_para = False
        for li, ((_n, count, starts, _e), ws) in enumerate(zip(page["lines"], body, strict=True)):
            assert count == len(ws)
            first_para, before, row = bool(starts), None, []
            for j, w in enumerate(ws):
                place = dict(first=j == 0, para=j == 0 and first_para, last=j == count - 1)
                must = forced.get((pi, li, j))
                kt = None if must is None else favourite ^ must
                want = S["types"] * ((done + 1) / total) ** .78
                short = want - len(used)                              # how far below the curve
                too_many_once = once > S["once"] * max(len(used), 1)
                g = None
                # 1. the page's spelling
                few_once = once < S["once"] * len(used)
                tries = 5 if few_once or short < -20 else 1           # rather a spelling already used, and room for slips
                for _ in range(tries):
                    g = render(w, r, rng, kt)
                    if used[g] > 1 and tries > 1:
                        break
                # 2. q before o, by the word before
                if g[0] == "o":
                    p = .88 if before == "y" else .30 if before is None else .05
                    if place["para"]:
                        p = .1
                    p = 1 / (1 + math.exp(-(logit(p) + r["q"])))
                    if rng.random() < p and ok(("q",) + g, w, **place):
                        g = ("q",) + g
                bare_front, g = g, loose_front(g, before, r, shapes, S["tie"] * 1.5, rng) if g[0] != "q" else g
                if not ok(g, w, **place):
                    g = bare_front
                can = [x for x in known[w] if must is None or choice_of(x) == kt]
                if can and ((short < -20 and used[g] == 0 and rng.random() < .93) or (few_once and used[g] == 1)):
                    can = [x for x in can if used[x] > 1] or can
                    g = rng.choices(can, [suits(x, g, before, shapes, S["tie"] * 1.5, r["sheet likes"]) for x in can])[0]
                # 3. how soon a spelling comes back
                near = lambda x: done - last_use.get(x, -999)
                twice = bool(row) and ws[j - 1] == w
                want10, want60 = again10 < S["again 10"] * done, again60 < S["again 60"] * done
                fresh = False
                if twice:
                    if must is None and rng.random() < .95 and ok(base, w, **place):
                        g = base
                elif must is None:
                    can = [x for x in reversed(recent[w]) if near(x) <= 60 and (want10 if near(x) <= 10 else want60)]
                    if near(g) > 60 and can:
                        g = rng.choices(can, [suits(x, g, before, shapes, S["tie"] * 1.5, r["sheet likes"]) for x in can])[0]
                    elif near(g) <= 60 and not (want10 if near(g) <= 10 else want60):
                        for _ in range(6):
                            x = loose_front(render(w, r, rng, kt), before, r, shapes, S["tie"] * 1.5, rng)
                            x = x if ok(x, w, **place) else g
                            if near(x) > 60 and (short > -20 or used[x]):
                                g = x
                                break
                        fresh = near(g) <= 60
                # 4. a slip of one sign
                q = min(.75, max(S["slip"], .02 + short / 60)) if short > -20 else .01
                if must is None and not twice and near(g) > 60 - 60 * fresh and rng.random() < (.8 if fresh else q):
                    if too_many_once and forms[w] and rng.random() < .8:
                        g2 = rng.choice(forms[w])
                    else:
                        g2 = slip(g, w, before, shapes, V, rng, S["tie"], place, used if short > 0 else (), r["sheet likes"])
                    if g2:
                        g = g2
                        facts["slips"] += 1
                        if len(forms[w]) < 12:
                            forms[w].append(g)
                base = g
                if near(g) > 1:
                    again10 += near(g) <= 10
                    again60 += near(g) <= 60
                if g not in last_use and len(known[w]) < 30:
                    known[w].append(g)
                last_use[g] = done
                recent[w] = recent[w][-5:] + [g]
                # 5. the first line of a paragraph: k, t become p, f where no e follows
                if first_para:
                    x = tuple({"k": "p", "t": "f", "ckh": "cph", "cth": "cfh"}[s] if s in ("k", "t", "ckh", "cth")
                              and (i + 1 >= len(g) or g[i + 1] != "e") and rng.random() < S["first pf"] else s
                              for i, s in enumerate(g))
                    if ok(x, w, **place):
                        g = x
                # 6. the start of a paragraph or line
                if place["para"] and g[0] not in TALL and rng.random() < S["para"]:
                    for k in range(12):
                        m = (PLAIN_TALL[k % 4],) if k >= 8 else ("p", "o", "l") if rng.random() < S["pol"] else (rng.choices(PLAIN_TALL, (.22, .22, .5, .06))[0],)
                        x = m + (g[1:] if g[0] == "q" else g)
                        if x[0] != above and ok(x, w, **place):
                            g = x
                            break
                elif place["para"] and not ok(g, w, **place):          # a natural tall sign that would be taken for a mark
                    g = next((x for x in ((m,) + g for m in ("p", "t", "f", "k")) if ok(x, w, **place)), g)
                elif place["first"] and not place["para"]:
                    clash = g[0] == above and rng.random() < S["avoid"]
                    if clash or (g[0] not in MARKS and rng.random() < S["mark"]):
                        g = mark(g, w, above, r, V, rng, place, ok, clash)
                        facts["clash"] += clash
                        facts["clash mended"] += clash and g[0] != above
                # 7. the end of a line
                if place["last"] and j and rng.random() < S["m"]:
                    for e, n in ((("i", "i", "n"), 3), (("i", "n"), 2), (("r",), 1), (("l",), 1)):
                        if g[-n:] == e and len(g) > n:
                            x = g[:-n] + ("m",)
                            if ok(x, w, **place) and (must is None or choice_of(read_word(x, V, **place)[1]) == kt):
                                g = x
                            break
                if must is not None:
                    got = read_word(g, V, **place)
                    if got[0] != w or choice_of(got[1]) != kt:
                        g = render(w, r, rng, kt)
                        facts["forced: habit given up"] += 1
                if not ok(g, w, **place):
                    g = render(w, r, rng, kt)
                    if not ok(g, w, **place):
                        g = next((x for x in ((m,) + g for m in ("p", "t", "f", "k")) if ok(x, w, **place)), g)
                once += (used[g] == 0) - (used[g] == 1)
                used[g] += 1
                done += 1
                row.append(g)
                before = base[-1]
            made.append(row)
            above = row[0][0]
        out.append(made)
    facts.update({"words": total, "different": len(used)})
    favourites = [int(r["kt"] > .5) for r in rates]
    return [[["".join(g) for g in l] for l in p] for p in out], {"facts": dict(facts), "favourites": favourites}


def suits(x, g, before, shapes, tie, likes):
    """How well a known spelling x suits here: near the page's own spelling g, and after the word before."""
    a, b = x, g
    for f in (("q", "o"), ("q",), ("o",), ("y",), ("d",)):
        a, b = (y[len(f):] if y[:len(f)] == f and len(y) > len(f) + 1 else y for y in (a, b))
    return likes.get(x[0], 1) * math.exp(-3 * (abs(len(a) - len(b)) + sum(p != q for p, q in zip(a, b)))) * (shapes.fit(before, x[0]) ** tie if before else 1)


def mark(g, w, above, r, V, rng, place, ok, clash):
    """d, s or y in front of a line's first word; if the start clashes with the line above, any of the marks or a q."""
    order = []
    for _ in range(4):
        order.append((rng.choices(MARKS, r["mark"])[0],) + (g[1:] if g[0] == "q" else g))
    if clash:
        if g[0] == "o":
            order.insert(rng.randrange(2), ("q",) + g)
        if g[0] == "q":
            order.insert(0, g[1:])
        order += [(m,) + g for m in MARKS]
        if g[0] in MARKS and len(g) > 1:                      # it may also drop, or swap, its first sign
            order += [g[1:]] + [(m,) + g[1:] for m in MARKS + ("o", "l")]
        if g[0] == "ch":
            order.append(("sh",) + g[1:])
        if g[0] == "sh":
            order.append(("ch",) + g[1:])
        order += [("o",) + g, ("l",) + g]
    for x in order:
        if x[0] != above and ok(x, w, **place):
            return x
    return g


def slip(g, w, before, shapes, V, rng, tie, place, avoid, likes):
    """One sign added, dropped or changed. k, t, ch and sh are never touched, so a choice between them stays as it is."""
    free, cands = FREE, {}
    for _ in range(20):
        i = rng.randrange(len(g) + 1) if rng.random() < .7 else 0          # often at the front, where the tie works
        kind, new = rng.random(), rng.choice(free)
        if kind < .5:
            x = g[:i] + (new,) + g[i:]
        elif i < len(g) and g[i] in free + ("q",) and len(g) > 1:
            x = g[:i] + ((new,) if kind < .8 else ()) + g[i + 1:]
        else:
            continue
        if x != g and x not in avoid:
            cands[x] = likes[new] if kind < .8 else 1
    if not cands:
        return None
    liked, cands = cands, sorted(cands)
    weight = [liked[x] * math.exp(1.3 * shapes.look(x)) * (shapes.fit(before, x[0]) ** tie if before else 1) for x in cands]
    for _ in range(min(6, len(cands))):
        if sum(weight) <= 0:
            return None
        k = rng.choices(range(len(cands)), weight)[0]
        if weight[k] < 1e-4:                                   # it would not look like a word
            return None
        if canon(cands[k]) != w and read_word(cands[k], V, **place)[0] == w:
            return cands[k]
        weight[k] = 0
    return None


def undress(pages, written, words):
    """Written pages back to bare words, from the page shape and the book's word list. A word that can't be read is None.
    Also gives the form of k/t each word shows, for the kind of message that sits there."""
    V, out, shown = WordList(words), [], []
    for page, body in zip(pages, written, strict=True):
        got, forms = [], []
        for (_n, _c, starts, _e), ws in zip(page["lines"], body, strict=True):
            row = [read_word(signs(s), V, first=j == 0, para=j == 0 and bool(starts), last=j == len(ws) - 1)
                   for j, s in enumerate(ws)]
            got.append([a for a, _g in row])
            forms.append([choice_of(g) for _a, g in row])
        out.append(got)
        shown.append(forms)
    return out, shown
