"""Round 63, five harder tests of the second key search (src/round63_keysearch2.py), whose plan and pass marks were published first
(ROUND63-KEYSEARCH.md, "Harder tests: marks fixed before the run"). Made-up books only; reads NO manuscript text.

    python -X utf8 -I src/round63_harder.py check SEED...          # throwaway books only: well formed, read back with the true table, word shares
    python -X utf8 -I src/round63_harder.py write                  # every test book -> data/library63p/h_*.json.gz (restart safe)
    python -X utf8 -I src/round63_harder.py run K OF               # the searches, once each -> work/par/r63/harder/<test>/*.json (restart safe)
    python -X utf8 -I src/round63_harder.py verdict                # the published marks

The search is NOT changed. Core-cut books go straight to round63_keysearch2.search_book2. For another cut, search_shape() below is the same
function line for line with the cut as an argument (search_book2 has "core" written in); it calls the same climb2, split, held_gain.

Test A's maker (fixed before any test run; see CHOICES_A):
  * the source: a no-message book of our fourth writer (round46_make4) with the book's own start number; a second one (start number + 1000)
    only lengthens the silent stream.
  * the lists: per style 37 whole words, as many for each letter as our scribe has (REAL in round63_scribe: a 3, e 4, i 4, o 3, u 3,
    r s t n l 2, others 1), taken from the source book's words, each the free word whose count is nearest (on a log scale) to how often
    it will be used to speak (the same matching rule as round63_scribe.make_table with 'match'), so a table word is about as common as
    it was before. At a half three times as many, 111 per style, so word shares stay natural (see CHOICES_A for the rule and the cost).
  * a speaking word: a whole word from its letter's list, the first on the list most (weights 1, .8, .64 ...), nothing else changed.
  * a silent word: the next word of the source books' reading stream, after every word the reader would read (a table word, or a word
    that cuts into two table words) is taken out, so the reading is exact.
  * shape: the source book's lines, word for word in place; the first word of a paragraph and labels stay the source's.
"""
import gzip
import json
import math
import os
import random
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import round63_keysearch as ks  # noqa: E402
import round63_keysearch2 as ks2  # noqa: E402

ROOT = ks.ROOT
P = ks.PANEL_DIR
OUT = ROOT / "work/par/r63/harder"
NL = ks.NL
MARK = 0.3
MULT = {.25: 1, .5: 3}      # words for each letter, times REAL; fixed before the run (see CHOICES_A)

CHOICES_A = {"words per style": {"quarter": 37, "half": 111}, "per letter": "REAL of round63_scribe, times 1 at a quarter and 3 at a half",
             "first spelling weight": .8, "speak": (.25, .5),
             "rule": "the fewest words (a whole multiple of REAL) that keep the share of the 37 commonest words within about what 37 words "
                     "give at a quarter (source + 0.03 to 0.04). Measured on throwaway start numbers 99001-99003, before any test book: "
                     "37 at a half gave +0.14 to +0.21, 74 gave +0.07 to +0.11, 111 gave +0.03 to +0.06, 148 gave +0.01 to +0.05. So 111.",
             "cost": "111 words is about 5.5 spellings for each letter at a half, between our scribe's 37 and the nine-spellings panel's 180"}


# ---------------------------------------------------------------- books

def latin_units(seed, order, tag):
    """The hidden letters, as round63_scribe.one_book takes them (Pliny, a chance start, rare signs dropped), then shuffled or reversed."""
    import round63_scribe as sc
    rng = random.Random(f"round 63 harder {tag} {seed}")
    text = sc.plain("plants")
    i = rng.randrange(len(text))
    text = ((text[i:] + text[:i]) * (1 + 60000 // len(text)))[:60000]
    units = list(text)
    rare = {u for u, n in Counter(units).items() if n < 20}
    units = [u for u in units if u not in rare]
    if order == "shuffled":
        rng.shuffle(units)
    elif order == "backward":
        units = units[::-1]
    return units, rng


def reading_rows(book):
    """[(page name, line number, positions the reader reads)] in page order, style per page, as words_by_page and round63_scribe.read do."""
    out = []
    for p in ks.LAYOUT:
        fresh = True
        for l in p["lines"]:
            if l["count"] and l["kind"][0] == "P":
                first = 1 if l["starts"] or fresh else 0
                out.append((p["name"], l["number"], p["language"] or "A", first))
                fresh = False
    return out


def maker_a(seed, order, speak, mult=None):
    import round46_make4 as m4
    import round63_scribe as sc
    units, rng = latin_units(seed, order, "A")
    src = m4.write(seed)
    more = m4.write(seed + 1000)
    rows = reading_rows(src)
    want = Counter(units)
    table, spell = {}, {}
    for s in "AB":
        counts = Counter(w for name, num, st, first in rows if st == s for w in src[name, num][first:])
        total = sum(counts.values())
        many = {u: sc.REAL.get(u, 1) * (mult or MULT[speak]) for u in want}
        slots = sorted(((want[u] / many[u] * .8 ** i, u) for u in want for i in range(many[u])), reverse=True)
        whole = sum(x for x, _u in slots)
        free = sorted((n, w) for w, n in counts.items())
        t, sp = {}, {u: [] for u in want}
        for share, u in slots:
            goal = math.log(speak * total * share / whole)
            i = min(range(len(free)), key=lambda i: abs(math.log(free[i][0]) - goal))
            w = free.pop(i)[1]
            t[w] = u
            sp[u].append((w, share))
        table[s], spell[s] = t, sp
    stream = {}
    for s in "AB":
        ws = [w for b in (src, more) for name, num, st, first in reading_rows(b) if st == s for w in b[name, num][first:]]
        stream[s] = iter([w for w in ws if not sc.reads(w, table[s], "word")])
    book = {k: list(v) for k, v in src.items()}
    at = 0
    for name, num, s, first in rows:
        line = book[name, num]
        for j in range(first, len(line)):
            if at < len(units) and rng.random() < speak:
                ways = spell[s][units[at]]
                line[j] = rng.choices([w for w, _x in ways], [x for _w, x in ways])[0]
                at += 1
            else:
                line[j] = next(stream[s])                            # StopIteration = stream too short: the book is not written
    sent = units[:at]
    assert sc.read(book, {s: (table[s],) for s in "AB"}, "word", set()) == sent
    how = {"maker": "word lists (harder test A)", "source": f"round46_make4 {seed} and {seed + 1000}", "speak": speak, "order": order,
           "carrier": "word", "words per style": 37 * (mult or MULT[speak]), "text": "plants"}
    return {"group": "harder A", "seed": seed, "how": how, "units": len(sent), "table": table, "pages with nothing": [],
            "lines": [[p, l, ws] for (p, l), ws in book.items()]}


def scribe_book(seed, how, order):
    """round63_scribe.one_book, with 'backward' added: the Latin letters reversed before the scribe writes."""
    import round63_scribe as sc
    if order != "backward":
        book, table, sent, quiet, tell = sc.one_book(seed, {**how, "order": order})
    else:
        real = sc.units_of
        sc.units_of = lambda text, unit: real(text, unit)[::-1]      # the one change; one_book drops rare signs after, as for any book
        try:
            book, table, sent, quiet, tell = sc.one_book(seed, {**how, "order": "latin"})
        finally:
            sc.units_of = real
    assert sc.read(book, table, how["carrier"], set(quiet)) == sent
    return {"group": "harder", "seed": seed, "how": {**how, "order": order}, "units": len(sent), "table": {s: table[s][0] for s in "AB"},
            "pages with nothing": quiet, "lines": [[p, l, ws] for (p, l), ws in book.items()]}


def empty_book(writer, seed):
    import importlib
    b = importlib.import_module(writer).write(seed)
    return {"n": f"{writer} {seed}", "group": "no message", "seed": seed, "how": {"writer": writer}, "units": 0, "read back right": True,
            "lines": [[a, l, ws] for (a, l), ws in b.items()]}


def quarter_how(cut="core"):
    import round63_scribe as sc
    return {**sc.BASE, **ks.VARIANTS["quarter"], "carrier": cut, "match": True, "again": .2}


def plan_books():
    """(file name, maker). Start numbers never used before (earlier panels: 66000-71015)."""
    jobs = []
    for i in range(12):
        for order in ("latin", "shuffled"):
            jobs.append((f"h_A_quarter_{order}_{72100 + i}", lambda s=72100 + i, o=order: maker_a(s, o, .25)))
            jobs.append((f"h_A_half_{order}_{72120 + i}", lambda s=72120 + i, o=order: maker_a(s, o, .5)))
    for i in range(12):
        jobs.append((f"h_B_backward_{72200 + i}", lambda s=72200 + i: scribe_book(s, quarter_how(), "backward")))
    for w in ("round46_make3", "round46_make4"):
        for i in range(10):
            jobs.append((f"h_B_empty_{w}_{72300 + i}", lambda w=w, s=72300 + i: empty_book(w, s)))
    for c, cut in enumerate(("core", "ends", "word")):
        for i in range(4):
            jobs.append((f"h_C_{cut}_latin_{72400 + 10 * c + i}", lambda s=72400 + 10 * c + i, cut=cut: scribe_book(s, quarter_how(cut), "latin")))
    return jobs


def write_all():
    for name, make in plan_books():
        path = P / f"{name}.json.gz"
        if path.exists():
            continue
        try:
            d = make()
        except (ValueError, StopIteration) as e:
            print(name, "NOT WRITTEN:", repr(e), flush=True)
            continue
        path.write_bytes(gzip.compress(json.dumps(d, ensure_ascii=False).encode()))
        print("wrote", name, d["units"], flush=True)


def check(seed):
    """Throwaway start numbers only (never a test book)."""
    import round63_scribe as sc
    for speak in (.25, .5):
        for order in ("latin", "shuffled"):
            d = maker_a(seed, order, speak)
            rows = ks.words_by_page(d)
            for s in "AB":
                ws = [w for _p, x in rows[s] for w in x]
                c = Counter(ws)
                tw = set(d["table"][s])
                top = [n for _w, n in c.most_common()]
                print(f"A {speak} {order} {s}: words {len(ws)}, speaking {sum(c[w] for w in tw) / len(ws):.3f}, table words with 15+ {sum(c[w] >= 15 for w in tw)}/{len(tw)},"
                      f" commonest 37 share {sum(top[:37]) / len(ws):.3f}, kinds {len(c)}, letters {d['units']}")
    d = scribe_book(seed, quarter_how(), "backward")
    got = sc.read({(p, l): ws for p, l, ws in d["lines"]}, {s: (d["table"][s],) for s in "AB"}, "core", set(d["pages with nothing"]))
    print("B backward letters", d["units"], "read back, turned round again:", "".join(got[:80])[::-1])
    for cut in ("ends", "word"):
        d = scribe_book(seed, quarter_how(cut), "latin")
        print("C", cut, "letters", d["units"])


# ---------------------------------------------------------------- the search, called as published

def search_shape(path, shape, least=15, budget=240.0, hold=1 / 3):
    """round63_keysearch2.search_book2 line for line, with the cut as an argument in place of the written-in "core"."""
    if shape == "core":
        return ks2.search_book2(path, least, budget, hold)
    d = ks2.load(path)
    rows = ks.words_by_page(d)
    kind = "shuffled" if d.get("how", {}).get("order") == "shuffled" else ("latin" if d.get("table") else "no message")
    gains, right, secs, silent_gain = {}, {}, {}, {}
    for s in "AB":
        ids, fit, names = ks2.split(rows, s, shape, least, path.name, hold)
        K = len(names)
        if K < 10 or len(ids) < 400:
            continue
        words = np.array([w for _p, ws in rows[s] for w in ws], dtype=object)
        t = time.time()
        rng = random.Random(f"{path.name} {s} search")
        key, score, _log = ks2.climb2(ids[fit], list(words[fit]), K, rng, budget)
        secs[s] = round(time.time() - t)
        silent_gain[s] = round(score(key) - score(np.full(K + 1, NL)), 1)
        n_fit = np.bincount(ids[fit], minlength=K + 1).astype(float)
        g = ks.held_gain(key, ids[~fit], n_fit, ks.MODEL)
        if g is not None:
            gains[s] = g
        if d.get("table"):
            true = ks2.true_key(d, s, names)
            sp = true[:K] < NL
            right[s] = [int(((key[:K] == true[:K]) & sp).sum()), int(sp.sum()), int(((key[:K] < NL) & ~sp).sum())]
    top = max(gains.values()) if gains else None
    return {"file": path.name, "kind": kind, "held gain": None if top is None else round(top, 3), "by style": {s: round(v, 3) for s, v in gains.items()},
            "right": right, "fit score over all silent": silent_gain, "seconds": secs}


def tasks():
    """(test, book, cut), in the order to run: D and E first, then B, C, A."""
    g = lambda pat: sorted(P.glob(pat))  # noqa: E731
    out = [("D", b, "core") for b in g("p_tenth_latin_*.json.gz") + g("p_tenth_shuffled_*.json.gz")]
    out += [("E", b, "core") for b in g("p_nine_latin_*.json.gz") + g("p_nine_shuffled_*.json.gz")]
    out += [("B", b, "core") for b in g("h_B_*.json.gz")]
    out += [("C", b, cut) for b in g("h_C_*.json.gz") for cut in ("core", "ends", "word")]
    out += [("A", b, "word") for b in g("h_A_*.json.gz")]
    return out


def result_path(test, book, cut):
    return OUT / test / (book.name.replace(".json.gz", "") + (f"__{cut}" if test == "C" else "") + ".json")


def run(k, of):
    for i, (test, book, cut) in enumerate(tasks()):
        p = result_path(test, book, cut)
        if i % of != k or p.exists():
            continue
        p.parent.mkdir(parents=True, exist_ok=True)
        r = {**search_shape(book, cut), "cut searched": cut, "test": test}
        p.write_text(json.dumps(r, ensure_ascii=False), encoding="utf-8")
        print(json.dumps(r, ensure_ascii=False), flush=True)


# ---------------------------------------------------------------- the published marks

def found(r):
    return [s for s, v in r.get("by style", {}).items() if v >= MARK]


def verdict():
    rs = {}
    for t in "ABCDE":
        rs[t] = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((OUT / t).glob("*.json"))] if (OUT / t).exists() else []
    out = {}

    def panel(rows, label):
        lat = [r for r in rows if r["kind"] == "latin"]
        twin = [r for r in rows if r["kind"] != "latin"]
        right = [x for r in lat for x in (r.get("right") or {}).values()]
        return {"label": label, "books with a table found": sum(bool(found(r)) for r in lat), "books": len(lat),
                "tables found": sum(len(found(r)) for r in lat), "tables": sum(len(r.get("right") or {}) for r in lat),
                "twins over the mark": sum(bool(found(r)) for r in twin), "twins": len(twin),
                "twin tables over the mark": sum(len(found(r)) for r in twin),
                "spellings right": [sum(x[0] for x in right), sum(x[1] for x in right)], "silent called a letter": sum(x[2] for x in right),
                "latin held gains": sorted(r["held gain"] if r["held gain"] is not None else -9 for r in lat),
                "twin highest": max((v for r in twin for v in r.get("by style", {}).values()), default=None),
                "twins all silent": sum(r["held gain"] is None for r in twin)}

    for t, lab in (("D", "a tenth"), ("E", "nine spellings, half")):
        x = panel(rs[t], lab)
        x["pass"] = x["books"] == 12 and x["twins"] == 12 and x["books with a table found"] >= 9 and x["twins over the mark"] == 0
        out[t] = x
    for size in ("quarter", "half"):
        x = panel([r for r in rs["A"] if f"_{size}_" in r["file"]], f"maker A, {size}")
        x["pass"] = x["books"] == 12 and x["twins"] == 12 and x["books with a table found"] >= 9 and x["twins over the mark"] == 0
        out["A " + size] = x
    b = rs["B"]
    out["B"] = {"books": len(b), "backward": sum("backward" in r["file"] for r in b), "over the mark": [r["file"] for r in b if found(r)],
                "tables over the mark": sum(len(found(r)) for r in b), "highest": max((v for r in b for v in r.get("by style", {}).values()), default=None),
                "all silent": sum(r["held gain"] is None for r in b)}
    out["B"]["pass"] = len(b) == 32 and not out["B"]["over the mark"]
    by_book = {}
    for r in rs["C"]:
        by_book.setdefault(r["file"], {})[r["cut searched"]] = r
    rows = []
    for f, cuts in sorted(by_book.items()):
        truth = f.split("_")[2]
        fit = {c: sum(r["fit score over all silent"].values()) for c, r in cuts.items()}
        top = max(fit.values()) if len(fit) == 3 else None
        chosen = None if top is None or top <= 0 else max(fit, key=fit.get)
        ok = chosen == truth and bool(found(cuts[chosen]))
        rows.append({"file": f, "true cut": truth, "fit by cut": fit, "chosen": chosen, "found under chosen": found(cuts[chosen]) if chosen else [],
                     "found under true cut": found(cuts[truth]) if truth in cuts else None,
                     "right under true cut": cuts[truth].get("right") if truth in cuts else None, "pass": ok})
    out["C"] = {"books": rows, "passed": sum(r["pass"] for r in rows), "of": len(rows), "pass": len(rows) == 12 and sum(r["pass"] for r in rows) >= 10}
    (OUT / "verdict.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for k, v in out.items():
        print(k, json.dumps(v if k != "C" else {**v, "books": [{x: r[x] for x in ("file", "chosen", "fit by cut", "found under chosen", "pass")} for r in v["books"]]}, ensure_ascii=False))


if __name__ == "__main__":
    ks.MODEL = ks.latin_model()
    if sys.argv[1] == "check":
        for a in sys.argv[2:]:
            check(int(a))
    elif sys.argv[1] == "write":
        write_all()
    elif sys.argv[1] == "run":
        run(int(sys.argv[2]), int(sys.argv[3]))
    elif sys.argv[1] == "verdict":
        verdict()
