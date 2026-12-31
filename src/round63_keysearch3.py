"""Round 63, the third blind key search, version 2. Made-up books only; reads NO manuscript text.

    python -X utf8 -I src/round63_keysearch3.py check                 # the fast count gives the plain count's numbers on random keys
    python -X utf8 -I src/round63_keysearch3.py write SET K OF        # write development books (SETS below) -> data/library63p/k3_dev_*
    python -X utf8 -I src/round63_keysearch3.py run SET K OF TAG [WORD]   # search them -> work/par/r63/keysearch3b/TAG/*.json (restart safe)
    python -X utf8 -I src/round63_keysearch3.py show TAG              # counts by kind, by book and by table out of EVERY table

The score is that of round63_keysearch, imported and unchanged. The judge is held3 below (held_gain mended for wrong signs). New here:
  * the way of reading and the direction are not told. Ways: five cuts of the word that say one letter at most (VIEWS), and "parts", where a
    word is one whole piece or two pieces (a front and a back), each piece a class of its own that is a letter or silent. Which words are
    cut, and where, is learned from the searched pages alone, with no letters in it (learn_split). Each way is tried with Latin forward
    and Latin backward, each writing style apart. The largest gain over 'all silent' on the searched pages wins; if none is above nought
    the answer is 'no key';
  * two first guesses, the commonest parts, and (only for the middle-and-ending cut, where it is needed) the word-front order;
  * no clock: a fixed number of tries, starts and rounds, seeded by the way of reading, so the same book always gives the same key;
  * the set-aside pages are given as a list, the same pages for every way. Nothing the maker of a book wrote down is used;
  * the climb is in round63_keysearch3.rs (Rust, no outside parts), built once by the rustc already on this machine. It counts again only
    what a change touches.
Version 1 (three cuts, the pages drawn from the file name) is kept in work/par/r63/keysearch3b/version1.
"""
import ctypes
import gzip
import hashlib
import json
import math
import os
import random
import re
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import round63_keysearch as ks  # noqa: E402
import round63_keysearch2 as ks2  # noqa: E402

ROOT, NL, P = ks.ROOT, ks.NL, ks.PANEL_DIR
OUT = ROOT / "work/par/r63/keysearch3b"
RUST = Path(__file__).resolve().with_suffix(".rs")
MARK = 0.3
VIEWS = ("core", "ends", "word", "tail", "front", "parts")
FRONTLESS = ("core",)                            # ways that also get the word-front guess: it says nothing where the front is part of the class, and the tail is found without it
#      "ending" (the ending alone) can be read but is left out: our books have only 18 to 20 endings in use, too few for 20 letters
WAYS = ("forward", "backward")
ORDERS = ("ltr", "rtl")                                          # lines read left to right, or each line right to left
SET = {"sizes": (30, 40, 50, 100, 140), "tries": 100, "parts sizes": (100, 140, 200, 300), "parts tries": 60, "starts": 8, "passes": 60, "rescue": 3000.0, "pool": 1.4,
       "least": 10, "whole": 15.0, "misread": 0.08}
#      tries: for each first guess at each size. least: a class seen fewer times on the searched pages (two thirds of the book) is silent; 10 there is about the 15 in the
#      whole book of the first two searches. whole: see learn_split. misread: the judge's fixed rate of each kind of misreading (see held3)


# ---------------------------------------------------------------- ways of reading a word

STRIP = re.compile(r"^(?:cth|ckh|cph|cfh|ch|sh|[ktpfe])+")
LAST = re.compile(r"(?:aiin|ain|am|a[rly]|o[rl]|dy|y|[sdrlomng])$")


def cut_of(text, view):
    """The one part of a word that may carry a letter."""
    if view in ("core", "ends", "word"):
        return ks.carrier(text, view)
    m = ks.HEART.search(text)
    if view == "front":                                           # what stands before the first tall or bench sign
        return "-" + text if not m else text[:m.start()]
    if view == "tail":                                            # middle and ending without the tall and bench signs
        return "-" + text if not m else "|" + STRIP.sub("", text[m.start():])
    m = LAST.search(text)                                         # ending alone
    return m.group() if m else "-" + text


def learn_split(words, lam, rounds=30, few=3):
    """Two pieces or one? From the searched words alone, no letters. Fronts and backs get a share each; every kind of word is cut where the
    two shares are largest (all cuts weighed, 30 rounds), and is kept whole when it is so common that its two pieces do not explain it:
    n x log(n / expected) > lam. Returns a function: word -> its pieces. A word never searched is cut with the same shares."""
    count = Counter(words)
    pf, pb, whole = Counter(), Counter(), set()
    for w in count:
        for i in range(1, len(w)):
            pf[w[:i]] += 1 / (len(w) - 1)
            pb[w[i:]] += 1 / (len(w) - 1)

    def cuts(w):
        return [max(pf[w[:i]], 1e-9) / F * max(pb[w[i:]], 1e-9) / B for i in range(1, len(w))]
    for r in range(rounds):
        F, B = sum(pf.values()), sum(pb.values())
        cut_words = sum(n for w, n in count.items() if w not in whole)
        nf, nb, new = Counter(), Counter(), set()
        for w, n in count.items():
            x = cuts(w)
            if len(w) < 2 or (r >= 5 and n >= few and n * math.log(n / (cut_words * max(x))) > lam):
                new.add(w)
                continue
            u, t = min(n, few) if r < 5 else n, sum(x)            # at first a kind of word counts about once, however common
            for i, y in enumerate(x, 1):
                nf[w[:i]] += u * y / t
                nb[w[i:]] += u * y / t
        pf, pb, whole = nf, nb, new
    F, B = sum(pf.values()), sum(pb.values())
    memo = {}

    def pieces(w):
        if w not in memo:
            i = 0 if w in whole or len(w) < 2 else 1 + int(np.argmax(cuts(w)))
            memo[w] = ("F:" + w[:i], "B:" + w[i:]) if i else ("W:" + w,)
        return memo[w]
    return pieces


def held3(key, ids_test, n_fit, lp3, r):
    """The judge, mended for wrong signs (the owner's decision, 30 December 2026). As round63_keysearch.held_gain: bits for each letter read
    out on the set-aside pages, Latin letter triples against the same letters with order forgotten (letter shares from the searched pages).
    New: the letters read out are scored as a copy that may hold mistakes. Each letter read is the next true letter (1 - 3r), a wrong letter in
    place of the true one (r), a letter put in (r), or the true letter after one that was lost (r); summed over every way (forward algorithm).
    r is fixed, never fitted to the book."""
    L = key[ids_test]
    Ls = L[L < NL]
    if len(Ls) < 50:
        return None
    tot = np.bincount(key, weights=n_fit, minlength=NL + 1)[:NL] + .5
    p = tot / tot.sum()
    P3 = np.exp(lp3)
    al, ll = np.zeros((NL, NL)), 0.0
    al[Ls[0], Ls[1]] = 1.0
    for c in Ls[2:]:
        M = np.einsum("ab,abx->bx", al, P3)                       # the next true letter after (a, b)
        new = r * p[c] * (M + al)                                 # a wrong letter for it; or a letter put in, nothing moves on
        new[:, c] += (1 - 3 * r) * M[:, c] + r * np.einsum("bx,bx->x", M, P3[:, :, c])    # the true letter; or it after a lost one
        z = new.sum()
        ll += math.log(z)
        al = new / z
    return float((ll - np.log(p[Ls[2:]]).sum()) / math.log(2) / (len(Ls) - 2))


def aside_pages(pages=None, seed="round 63 development, set-aside pages"):
    """The set-aside third: drawn once, inside each style, from the pages given (numbers in the page list; none given = every page with running
    text). The same for every way of reading, and it hangs on nothing but the list and the seed."""
    out = set()
    for s in "AB":
        pages_s = [i for i, p in enumerate(ks.LAYOUT) if (pages is None or i in pages) and (p["language"] or "A") == s
                   and any(l["count"] and l["kind"][0] == "P" for l in p["lines"])]
        random.Random(f"{seed} {s}").shuffle(pages_s)
        out |= set(pages_s[:len(pages_s) // 3])
    return out


def stream(rows, view, aside, how, order="ltr"):
    """One style as a run of classes. -> ids, which of them are searched, the word each came from, class names, the reading, share thrown out."""
    if order == "rtl":
        rows = [(p, ws[::-1]) for p, ws in rows]
    if view == "parts":
        read = learn_split([w for p, ws in rows if p not in aside for w in ws], how["whole"])
    else:
        read = lambda w: (cut_of(w, view),)  # noqa: E731
    units = [(c, p not in aside, w) for p, ws in rows for w in ws for c in read(w)]
    names = [c for c, n in Counter(c for c, f, _w in units if f).most_common() if n >= how["least"]]     # counted on the searched pages only
    at = {c: i for i, c in enumerate(names)}
    ids = np.array([at.get(c, len(names)) for c, _f, _w in units], dtype=np.int64)
    return ids, np.array([f for _c, f, _w in units]), [w for _c, _f, w in units], names, read, float((ids == len(names)).mean())


def style_rows(d, labels=False):
    """Running text by style. The maker's list of empty pages is part of the answer, so it is not looked at.
    labels: also every other line (labels, rings, any line not of running text) as one more stream, "L", all styles together."""
    rows = ks.words_by_page({"lines": d["lines"]})
    if labels:
        book = {(p, l): ws for p, l, ws in d["lines"]}
        rows["L"] = [(pi, book[p["name"], l["number"]]) for pi, p in enumerate(ks.LAYOUT) for l in p["lines"]
                     if l["count"] and l["kind"][0] != "P" and (p["name"], l["number"]) in book]
    return rows


# ---------------------------------------------------------------- the fast part

def fast():
    """The compiled climb, built once for this source text."""
    src = RUST.read_bytes()
    dll = OUT / "build" / f"climb_{hashlib.sha256(src).hexdigest()[:16]}.dll"
    if not dll.exists():
        dll.parent.mkdir(parents=True, exist_ok=True)
        tmp = dll.with_name(f"tmp{os.getpid()}.dll")
        subprocess.run(["rustc", "+stable-x86_64-pc-windows-gnu", "--edition", "2021", "-O", "-C", "target-cpu=x86-64-v3", "-C", "panic=abort",
                        "-C", "strip=symbols", "--crate-type", "cdylib", "-o", str(tmp), str(RUST)], check=True, capture_output=True)
        if not dll.exists():
            tmp.rename(dll)
    lib = ctypes.CDLL(str(dll))
    i, f, v, n, u = ctypes.POINTER(ctypes.c_int64), ctypes.POINTER(ctypes.c_double), ctypes.c_void_p, ctypes.c_size_t, ctypes.c_uint64
    lib.lang_new.argtypes, lib.lang_new.restype = [f], v
    lib.full_score.argtypes, lib.full_score.restype = [i, n, n, v, i], ctypes.c_double
    lib.part_choices.argtypes, lib.part_choices.restype = [i, n, n, v, i, n, f], None
    lib.one_try.argtypes, lib.one_try.restype = [i, n, n, v, i, n, u, n, n, ctypes.c_double, i, i], ctypes.c_double
    lib.climb_from.argtypes, lib.climb_from.restype = [i, n, n, v, i, n, u], ctypes.c_double
    return lib


def ip(a):
    return a.ctypes.data_as(ctypes.POINTER(ctypes.c_int64))


def fp(a):
    return a.ctypes.data_as(ctypes.POINTER(ctypes.c_double))


def model(way):
    """Latin letter triples; backward = the same four books read from the end, smoothed the same way (as in round63_models)."""
    if way == "forward":
        return ks.latin_model()
    real = ks.plain
    ks.plain = lambda path: real(path)[::-1]
    try:
        return ks.latin_model()
    finally:
        ks.plain = real


class Tools:
    def __init__(self):
        self.lib = fast()
        self.lp = {w: np.ascontiguousarray(model(w)) for w in WAYS}
        self.lang = {w: self.lib.lang_new(fp(self.lp[w])) for w in WAYS}


# ---------------------------------------------------------------- the search

def number(text):
    return int.from_bytes(hashlib.sha256(text.encode()).digest()[:8], "little")


def climb3(f, words, K, way, tools, seed, how, fronts=True, sizes=None, tries=None):
    """Blind search of one writing style under one cut and one direction. Returns the key, its score over 'all silent', and notes."""
    f = np.ascontiguousarray(f, dtype=np.int64)
    sizes, tries = sizes or how["sizes"], tries or how["tries"]
    orders = {"commonest": np.arange(K)}                          # classes are numbered commonest first
    if fronts:
        orders["fronts"] = np.argsort(ks2.front_tie(words, f, K), kind="stable")
    best, bkey, notes = 0.0, np.full(K + 1, NL, dtype=np.int64), []
    top, tkey = -math.inf, bkey                                   # the best key tried, also when 'all silent' beats it: for setting the mark only
    out, note = np.empty(K + 1, dtype=np.int64), np.empty(1, dtype=np.int64)
    for guess, order in orders.items():
        for m in sizes:
                                                                  # every size is tried, also when the list is shorter (then it takes all of it),
                                                                  # so a book and its shuffled twin get exactly the same number of tries
            got, capped = [], 0
            for t in range(tries):
                rng = random.Random(f"{seed} {guess} {m} {t}")
                if t % 2 == 0:                                    # the first m of the list; every second try a handful from the first pool x m
                    members = order[:min(m, K)]
                else:
                    pool = order[:int(m * how["pool"])].tolist()
                    members = np.array(rng.sample(pool, min(m, len(pool))))
                members = np.ascontiguousarray(np.sort(members), dtype=np.int64)
                x = tools.lib.one_try(ip(f), len(f), K, tools.lang[way], ip(members), len(members), rng.getrandbits(64), how["starts"], how["passes"],
                                      how["rescue"], ip(out), ip(note))
                got.append(x)
                capped += int(note[0])
                if x > best + 1e-6:
                    best, bkey = x, out.copy()
                if x > top + 1e-6:
                    top, tkey = x, out.copy()
            notes.append([guess, m, round(max(got), 1), sum(x > 0 and x > max(got) - 1 for x in got), len(got), capped])
    return bkey, best, notes, tkey


def search_style(rows, s, aside, tools, how, views=VIEWS, ways=WAYS, orders=ORDERS):
    """Every way of reading and direction for one style. Choice by the gain on the searched pages only; judged once, on the set-aside pages."""
    tried, thrown, best = {}, {}, None
    for view in views:
      for order in orders:
        ids, fit, words, names, read, out = stream(rows, view, aside, how, order)
        thrown[view], K = round(out, 3), len(names)
        if K < 10 or len(ids) < 400:
            continue
        for way in ways:
            t = time.time()
            two = view == "parts"
            key, gain, notes, tkey = climb3(ids[fit], [w for w, x in zip(words, fit) if x], K, way, tools,
                                      f"round 63 third search {s} {view} {way}" + ("" if order == "ltr" else f" {order}"), how,
                                      view in FRONTLESS, how["parts sizes"] if two else None, how["parts tries"] if two else None)
            n_fit = np.bincount(ids[fit], minlength=K + 1).astype(float)
            h = held3(tkey, ids[~fit], n_fit, tools.lp[way], how["misread"])     # never used to choose; kept so a mark can be set from empty books
            tried[f"{view} {order} {way}"] = {"fit": round(gain, 1), "held of its best key": None if h is None else round(h, 3), "notes": notes, "seconds": round(time.time() - t, 1)}
            if gain > 1e-6 and (best is None or gain > best[0]):
                best = (gain, f"{view} {order}", way, key, ids, fit, names, read)
    if best is None:
        return {"answer": "no key", "held": None, "thrown out": thrown, "tried": tried}, None
    gain, view, way, key, ids, fit, names, read = best
    n_fit = np.bincount(ids[fit], minlength=len(names) + 1).astype(float)
    held = held3(key, ids[~fit], n_fit, tools.lp[way], how["misread"])
    plain = ks.held_gain(key, ids[~fit], n_fit, tools.lp[way])
    letters = int((key[ids[~fit]] < NL).sum())
    table = {c: ks.ALPHA[l] for c, l in zip(names, key.tolist()) if l < NL}
    return {"answer": f"{view} {way}", "fit": round(gain, 1), "held": None if held is None else round(held, 3), "held, old judge": None if plain is None else round(plain, 3), "held letters": letters,
            "speaking parts": len(table), "key": hashlib.sha256(json.dumps(sorted(table.items())).encode()).hexdigest()[:12],
            "thrown out": thrown, "tried": tried}, (lambda w: "".join(table.get(c, "") for c in read(w)))


def true_reading(d, s):
    """The letters each word really says (for counting afterwards)."""
    how = d.get("how", {})
    if how.get("maker") == "naibbe":
        import naibbe_check as nc
        memo = {}

        def one(w):
            if w not in memo:
                r = nc.his_reading(w)
                memo[w] = "".join(c for c in next(iter(r)) if c in ks.IDX) if len(r) == 1 else ""
            return memo[w]
        return one
    table = d["table"][s]
    return lambda w: table.get(cut_of(w, how["carrier"]), "")


def truth(d, rows, s, aside, tools, how, found):
    """AFTER the search and the judging, for our own count only: what the true key scores, and how much of the found reading is right."""
    if s not in "AB" or (not d.get("table") and d.get("how", {}).get("maker") != "naibbe"):
        return {}
    cut, way, order = d["how"]["carrier"], "backward" if d["how"].get("order") == "backward" else "forward", d["how"].get("lines", "ltr")
    say = true_reading(d, s)
    ids, fit, words, names, read, _out = stream(rows, cut, aside, how, order)
    K, f = len(names), ids[fit]
    if cut == "parts":
        import naibbe_check as nc
        FK, BK = ({g: x for (_, x), g in t.items()} for t in (nc.FRONT, nc.BACK))
        real = lambda c: {"F": FK, "B": BK}[c[0]].get(c[2:], "-") if c[0] != "W" else say(c[2:]) or "-"  # noqa: E731
    else:
        real = lambda c: d["table"][s].get(c, "-")  # noqa: E731
    true = np.array([ks.IDX.get(real(c), NL) for c in names] + [NL], dtype=np.int64)
    score = ks.make_score(f, K, tools.lp[way])
    out = {"true answer": f"{cut} {order} {way}", "true fit": round(float(score(true) - score(np.full(K + 1, NL))), 1), "true letters searched": int((true[f] < NL).sum()),
           "true speaking parts": int((true < NL).sum())}
    n_fit = np.bincount(f, minlength=K + 1).astype(float)
    h, h0 = held3(true, ids[~fit], n_fit, tools.lp[way], how["misread"]), ks.held_gain(true, ids[~fit], n_fit, tools.lp[way])
    out["true held"], out["true held, old judge"] = (None if x is None else round(x, 3) for x in (h, h0))
    if found:                                                     # word by word on the set-aside pages: [read right, really speaking, read as something they do not say]
        pairs = [(say(w), found(w)) for p, ws in rows if p in aside for w in ws]
        out["right"] = [sum(a == b != "" for a, b in pairs), sum(a != "" for a, _b in pairs), sum(b != "" and a != b for a, b in pairs)]
    else:
        out["right"] = [0, sum(say(w) != "" for p, ws in rows if p in aside for w in ws), 0]
    return out


def search_book3(d, tools, how=SET, views=VIEWS, ways=WAYS, aside=None, orders=ORDERS, labels=False, pages=None):
    """pages: the pages the search may read (numbers in the page list; none given = all); the set-aside third is drawn from them. labels: also search the labels and rings as a stream of their own (off unless asked)."""
    aside = aside_pages(pages) if aside is None else set(aside)
    rows, t = {s: [(p, ws) for p, ws in r if pages is None or p in pages] for s, r in style_rows(d, labels).items()}, time.time()
    out = {"settings": {k: (list(v) if isinstance(v, tuple) else v) for k, v in how.items()}, "labels": labels, "views": list(views), "orders": list(orders),
           "ways": list(ways), "code": {f.suffix: hashlib.sha256(f.read_bytes()).hexdigest()[:16] for f in (Path(__file__), RUST)}, "styles": {}}
    for s in rows:
        r, found = search_style(rows[s], s, aside, tools, how, views, ways, orders)
        out["styles"][s] = {**r, **truth(d, rows[s], s, aside, tools, how, found)}
    out["seconds"] = round(time.time() - t, 1)
    return out


# ---------------------------------------------------------------- the proof of the fast count

def check(books=("k3_dev_1_core_half_latin", "k3_dev_1_other_half_latin")):
    tools, worst, n = Tools(), [0.0, 0.0], 0
    rng = random.Random("check")
    for b in books:
        path = sorted(P.glob(f"{b}_*.json.gz"))[0]
        rows, aside = style_rows(ks2.load(path)), aside_pages()
        for s in "AB":
            for cut in ("core", "word", "parts"):
                ids, fit, _w, names, _r, _o = stream(rows[s], cut, aside, SET)
                f, K = np.ascontiguousarray(ids[fit], dtype=np.int64), len(names)
                for way in WAYS:
                    plain = ks.make_score(f, K, tools.lp[way])
                    for quiet in (0, .3, .8, .97, 1):             # share of parts silent, from none to all
                        for few in (NL, 2):                       # and keys with two letters only (many repeats)
                            key = np.array([NL if rng.random() < quiet else rng.randrange(few) for _ in range(K)] + [NL], dtype=np.int64)
                            a = plain(key)
                            worst[0] = max(worst[0], abs(a - tools.lib.full_score(ip(f), len(f), K, tools.lang[way], ip(key))))
                            for c in rng.sample(range(K), 6) + [0]:
                                g = np.empty(NL + 1)
                                tools.lib.part_choices(ip(f), len(f), K, tools.lang[way], ip(key), c, fp(g))
                                for L in range(NL + 1):
                                    k2 = key.copy()
                                    k2[c] = L
                                    worst[1] = max(worst[1], abs(plain(k2) - a - g[L]))
                                    n += 1
    line = (f"{time.strftime('%Y-%m-%d %H:%M')} sha256 py {hashlib.sha256(Path(__file__).read_bytes()).hexdigest()[:16]} rs {hashlib.sha256(RUST.read_bytes()).hexdigest()[:16]} | "
            f"whole score: largest difference {worst[0]:.2e} | one part changed: largest difference {worst[1]:.2e} over {n} changes")
    ok = worst[0] < 1e-6 and worst[1] < 1e-6 and n > 1000
    with (OUT / "check.out").open("a", encoding="utf-8") as fh:
        fh.write(line + (" | PASS" if ok else " | FAIL") + chr(10))
    print(line)
    if not ok:
        raise SystemExit("FAIL: the fast count does not give the plain count's numbers")


# ---------------------------------------------------------------- development books

def reading_cuts():
    """The books' maker and our own reader taught the new cuts (in this process only)."""
    import round63_scribe as sc
    if "tail" not in sc.SLOTS:
        real = sc.carrier
        sc.carrier = lambda text, kind: cut_of(text, kind) if kind in ("tail", "ending", "front") else real(text, kind)
        sc.SLOTS["tail"] = (3, 4)
    return sc


def scribe(seed, order, **more):
    import round63_harder as h
    sc = reading_cuts()
    return h.scribe_book(seed, {**sc.BASE, "match": True, "again": .2, **more}, order)


def by_class(seed, order, view, speak):
    """A second plain maker, for any cut: a no-message book of the fourth writer; one class of the cut for each letter (two for a, e, i, o, u),
    each as common as the letter needs where that can be had; a speaking word is any word of the source with that class, a silent word is the next
    word of the source whose class is not in the table."""
    import round46_make4 as m4
    import round63_harder as h
    sc = reading_cuts()
    units, rng = h.latin_units(seed, order, f"class {view}")
    src, more = m4.write(seed), m4.write(seed + 1000)
    lines, table, by, stream_ = h.reading_rows(src), {}, {}, {}
    want = Counter(units)
    for s in "AB":
        ws = [w for b in (src, more) for name, num, st, first in h.reading_rows(b) if st == s for w in b[name, num][first:]]
        by[s] = {}
        for w in ws:
            by[s].setdefault(cut_of(w, view), []).append(w)
        slots = sorted(((want[u] / (2 if u in "aeiou" else 1), u) for u in want for _ in range(2 if u in "aeiou" else 1)), reverse=True)
        free = sorted(((len(v), c) for c, v in by[s].items() if len(v) >= 20), reverse=True)
        if len(free) < len(slots) + 5:
            raise ValueError(f"only {len(free)} classes for {len(slots)} spellings")
        t = {}
        for share, u in slots:
            goal = math.log(speak * len(ws) * share / sum(x for x, _u in slots))
            t[free.pop(min(range(len(free)), key=lambda i: abs(math.log(free[i][0]) - goal)))[1]] = u
        table[s] = t
        stream_[s] = iter([w for w in ws if cut_of(w, view) not in t])
    book, at = {k: list(v) for k, v in src.items()}, 0
    for name, num, s, first in lines:
        line = book[name, num]
        for j in range(first, len(line)):
            if rng.random() < speak:
                line[j] = rng.choice(by[s][rng.choice([c for c, u in table[s].items() if u == units[at]])])
                at += 1
            else:
                line[j] = next(stream_[s])
    return {"seed": seed, "how": {"maker": "by class", "speak": speak, "order": order, "carrier": view}, "units": at, "table": table,
            "lines": [[p, l, ws] for (p, l), ws in book.items()]}


def naibbe(seed, order, kind="plain"):
    """The published Naibbe cipher, by src/naibbe_check.py; the Latin from the shelf, as for our own books."""
    import naibbe_check as nc
    import round63_scribe as sc
    letters = [c for c in sc.plain("plants") if ("alpha", c) in nc.ONE]
    if order == "shuffled":
        random.Random(f"naibbe shuffled {seed}").shuffle(letters)
    nc.latin = lambda name: "".join(letters)
    b = nc.book(seed, kind, "plants")
    return {"seed": seed, "how": {"maker": "naibbe", "kind": kind, "order": order, "carrier": "parts"}, "units": None, "lines": [[p, l, ws] for (p, l), ws in b.items()]}


def typist(d, slip):
    """Wrong signs: 'slip' of all signs become another sign of the book; spaces put in or lost and words unreadable at the usual smaller rates."""
    from round46_make import signs
    rng = random.Random(f"typist {d['seed']} {slip}")
    stock, out = [x for _p, _l, ws in d["lines"] for w in ws for x in signs(w)], []
    for p, l, ws in d["lines"]:
        new = []
        for w in ws:
            g = [rng.choice(stock) if rng.random() < slip else x for x in signs(w)]
            c = rng.randrange(1, len(g)) if len(g) > 3 and rng.random() < slip / 2 else 0
            parts = ["".join(g[:c]), "".join(g[c:])] if c else ["".join(g)]
            if new and rng.random() < slip:
                new[-1] += parts.pop(0)
            new += parts
        out.append([p, l, [w for w in new if rng.random() >= slip / 3] or new[:1]])
    return {**d, "lines": out}


def chain(d, seed, label):
    """An empty book that keeps the order of neighbours: every word part is drawn from the part before it (front from the ending before, middle
    from the front, ending from the middle), apart by style, with the first word of a line drawn from line starts. Page shape kept."""
    rng = random.Random(f"chain {seed}")
    style = {p["name"]: p["language"] or "A" for p in ks.LAYOUT}

    def three(w):
        m = ks.HEART.search(w)
        if not m:
            return ("", "-", w)
        rest = STRIP.sub("", w[m.start():])
        return (w[:m.start()], w[m.start():len(w) - len(rest)], rest)
    after = {}
    for p, _l, ws in d["lines"]:
        last = "line start"
        for w in ws:
            a, b, c = three(w)
            for old, new in (((0, last), a), ((1, a), b), ((2, b), c)):
                after.setdefault((style[p], *old), []).append(new)
            last = c
    out = []
    for p, l, ws in d["lines"]:
        last, new = "line start", []
        for _ in ws:
            while True:
                a = rng.choice(after.get((style[p], 0, last)) or after[style[p], 0, "line start"])
                b = rng.choice(after[style[p], 1, a])
                c = rng.choice(after[style[p], 2, b])
                if a + c or b != "-":
                    break
            new.append(a + b.replace("-", "") + c)
            last = c
        out.append([p, l, new])
    return {"seed": seed, "how": {"maker": f"chain from {label}"}, "units": 0, "lines": out}


def round60(seed, kind):
    """A no-message writer of round60_place or round60_check, as that round finished its books (a typist and split words included)."""
    import round60_check as c60
    import round60_place as pl
    kinds = {**pl.TRAPS, **pl.PHRASES, **pl.PATTERNS}
    if kind in kinds:
        rows = kinds[kind](seed)
    elif kind == c60.WRITERS[-1]:
        rows = c60.five.rows(c60.five.write(seed, c60.CAREFUL))
    else:
        how, S = {**c60.two.EMPTY, **c60.two.STRESS}[kind]
        rows = c60.two.favourites(seed, S) if how == "pairs" else how.rows(how.write(seed, {**how.SETTINGS, **S}))
    two = c60.two
    label = f"k3 {kind} {seed}"
    rng = random.Random(label)
    rows = two.gapped(two.changed([(a, l, list(ws)) for a, l, ws in rows], two.COPYING, 0, label), round(rng.uniform(.10, .20), 2), rng)
    return {"seed": seed, "how": {"maker": "round 60", "kind": kind}, "units": 0, "lines": [[p, l, list(ws)] for p, l, ws in rows]}


def rtl(d):
    """Each line of running text written right to left: the words of a line in reverse order, lines in their usual order."""
    run = {(p["name"], l["number"]) for p in ks.LAYOUT for l in p["lines"] if l["kind"][0] == "P"}
    return {**d, "how": {**d["how"], "lines": "rtl"}, "lines": [[p, l, ws[::-1] if (p, l) in run else ws] for p, l, ws in d["lines"]]}


def plan(which):
    """(name, maker). Start numbers 90000 and up, used by no other set. Sets 1 and 2 (written by version 1) are already on disk.
    build: to look at while building version 2.  last: fresh, for the counts, after the settings were chosen.  empty: harder empty books."""
    jobs = []

    def add(kind, make, *names):
        jobs.extend((f"k3_dev_{which}_{kind}_{o}_{s}", lambda s=s, o=o: make(s, o)) for s, o in names)
    lat = lambda n, k, tw=0: [(n + i, "latin") for i in range(k)] + [(n + i, "shuffled") for i in range(tw)]  # noqa: E731
    if which in ("build", "last"):
        n0, k, tw = {"build": (90700, 3, 0), "last": (91500, 2, 1)}[which]
        add("naibbe_plain", naibbe, *lat(n0, k, tw))
        add("naibbe_chained", lambda s, o: naibbe(s, o, "chained"), *lat(n0 + 10, 1 if which == "build" else 2, tw))
        for j, (size, sp) in enumerate((("half", .5), ("quarter", .25))):
            add(f"tail_{size}", lambda s, o, sp=sp: scribe(s, o, carrier="tail", speak=sp), *lat(n0 + 20 + 10 * j, k - 1 if which == "build" else k, tw))
            for i, view in enumerate(("front", "ending")):
                add(f"{view}_{size}", lambda s, o, sp=sp, view=view: by_class(s, o, view, sp), *lat(n0 + 40 + 20 * i + 10 * j, k - 1 if which == "build" else k, tw))
        if which == "last":
            for j, (cut, size, sp) in enumerate((c, z, x) for z, x in (("half", .5), ("quarter", .25)) for c in ("core", "ends", "word")):
                add(f"{cut}_{size}", lambda s, o, cut=cut, sp=sp: scribe(s, o, carrier=cut, speak=sp), *lat(n0 + 80 + 10 * j, k, tw))
            add("nine_half", lambda s, o: scribe(s, o, spellings=9), *lat(n0 + 140, k, tw))
            import round63_harder as h
            for j, (size, sp) in enumerate((("half", .5), ("quarter", .25))):
                add(f"other_{size}", lambda s, o, sp=sp: h.maker_a(s, o, sp), *lat(n0 + 150 + 10 * j, k, tw))
                add(f"back_{size}", lambda s, o, sp=sp: scribe(s, o, speak=sp), (n0 + 170 + 10 * j, "backward"))
    if which == "noise":                                          # each base book typed with 0, 1, 2, 3 and 5 wrong signs in 100
        for kind, n0, more in (("core_half", 93000, {}), ("word_quarter", 93010, {"carrier": "word", "speak": .25}), ("tail_half", 93020, {"carrier": "tail"})):
            for slip in (0, 1, 2, 3, 5):
                add(f"noise{slip}_{kind}", lambda s, o, more=more, slip=slip: (lambda d: typist(d, slip / 100) if slip else d)(scribe(s, o, **more)), *lat(n0, 1, 1))
    if which == "rtl":
        add("rtl_half", lambda s, o: rtl(scribe(s, o)), *lat(92000, 2, 1))
        add("rtl_quarter", lambda s, o: rtl(scribe(s, o, speak=.25)), *lat(92010, 2, 1))
        add("rtlback_half", lambda s, o: rtl(scribe(s, o)), (92020, "backward"), (92021, "backward"))
        add("rtl_word_quarter", lambda s, o: rtl(scribe(s, o, carrier="word", speak=.25)), *lat(92030, 1, 1))
    if which == "empty":
        import round46_make4 as m4
        import round60_check as c60
        import round60_place as pl
        lines = lambda b: {"lines": [[p, l, ws] for (p, l), ws in b.items()]}  # noqa: E731
        add("chain_nomessage", lambda s, o: chain(lines(m4.write(s)), s, "a no-message book"), *((94000 + i, "none") for i in range(6)))
        for j, cut in enumerate(("core", "word")):
            add(f"chain_{cut}", lambda s, o, cut=cut: chain(scribe(s, "latin", carrier=cut), s, f"a message book, {cut}"), *((94010 + 10 * j + i, "none") for i in range(3)))
        add("chain_naibbe", lambda s, o: chain(naibbe(s, "latin"), s, "a Naibbe book"), *((94030 + i, "none") for i in range(3)))
        for i, kind in enumerate((*c60.WRITERS, *pl.TRAPS, *pl.PHRASES, *pl.PATTERNS)):
            add("round60", lambda s, o, kind=kind: round60(s, kind), (94100 + i, "none"))
    return jobs


def write(which, k, of):
    for i, (name, make) in enumerate(plan(which)):
        path = P / f"{name}.json.gz"
        if i % of != k or path.exists():
            continue
        try:
            d = make()
        except (ValueError, StopIteration, IndexError) as e:
            print(name, "NOT WRITTEN:", repr(e), flush=True)
            continue
        path.write_bytes(gzip.compress(json.dumps(d, ensure_ascii=False).encode()))
        print("wrote", name, d["units"], flush=True)


def run(which, k, of, tag, only="", labels=""):
    tools = Tools()
    how = SET                                                     # frozen: no setting can be changed from outside
    (OUT / tag).mkdir(parents=True, exist_ok=True)
    for i, path in enumerate(p for p in sorted(P.glob(f"k3_dev_{which}_*.json.gz")) if only in p.name):
        p = OUT / tag / (path.name.replace(".json.gz", "") + ".json")
        if i % of != k or p.exists():
            continue
        r = {**search_book3(ks2.load(path), tools, how, labels=labels == "labels"), "file": path.name}
        p.write_text(json.dumps(r, ensure_ascii=False), encoding="utf-8")
        print(path.name, r["seconds"], *(f"| {s}: {x['answer']} fit {x.get('fit')} held {x['held']} true {x.get('true fit')} {x.get('true held')} right {x.get('right')}"
                                        for s, x in r["styles"].items()), flush=True)


def show(*tags):
    """Every table counts: a style with no key, or with the wrong way of reading or direction, is a table not found. For books with no message
    (twins, empty books) every style over the mark is counted, the labels stream too."""
    kinds = {}
    for tag in tags:
        for p in sorted((OUT / tag).glob("*.json")):
            r = json.loads(p.read_text(encoding="utf-8"))
            kinds.setdefault(p.stem.split("_", 3)[3].rsplit("_", 1)[0], []).append(r)
    over = lambda x: x["held"] is not None and x["held"] >= MARK  # noqa: E731
    print(f"{'kind':34} books | a table | both | tables found | true key over mark | right way chosen | words right, of speaking, wrong | over the mark (no-message) | highest | min per book")
    for kind, rs in sorted(kinds.items()):
        message = any("true answer" in x for r in rs for x in r["styles"].values())
        st = [x for r in rs for s, x in r["styles"].items() if s in "AB"]
        if message:
            good = [[over(r["styles"][s]) and r["styles"][s]["answer"] == r["styles"][s]["true answer"] for s in "AB"] for r in rs]
            right = [sum(x["right"][j] for x in st) for j in range(3)]
            print(f"{kind:34} {len(rs):5} | {sum(map(any, good)):7} | {sum(map(all, good)):4} | {sum(map(sum, good)):5} of {2 * len(rs):<5} | "
                  f"{sum((x.get('true held') or -9) >= MARK for x in st):3} of {len(st):<3} | {sum(x['answer'] == x['true answer'] for x in st):3} | "
                  f"{right[0]}/{right[1]} +{right[2]} | - | {max((x['held'] for x in st if x['held'] is not None), default=None)} | {round(min(r['seconds'] for r in rs) / 60)}")
        else:
            al = [x for r in rs for x in r["styles"].values()]
            print(f"{kind:34} {len(rs):5} | - | - | - | - | - | - | {sum(any(over(x) for x in r['styles'].values()) for r in rs)} books, {sum(map(over, al))} of {len(al)} streams | "
                  f"{max((x['held'] for x in al if x['held'] is not None), default=None)} | {round(min(r['seconds'] for r in rs) / 60)}  answers: "
                  f"{dict(Counter(x['answer'] for x in al))}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "check":
        check()
    elif a[0] == "write":
        write(a[1], int(a[2]), int(a[3]))
    elif a[0] == "run":
        run(a[1], int(a[2]), int(a[3]), a[4], *a[5:])
    elif a[0] == "show":
        show(*a[1:])
