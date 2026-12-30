"""Round 63, the blind key search, proved on made-up books only. Reads NO manuscript text.

    python -X utf8 -I src/round63_keysearch.py one 0            # one library book, blind search, held-back third
    python -X utf8 -I src/round63_keysearch.py write VARIANT K OF   # write the made-up books of a panel (half, quarter, tenth, ends, word, nine, silent40)
    python -X utf8 -I src/round63_keysearch.py panel VARIANT K OF   # search them -> work/par/r63/keysearch2/SHAPE/*.json (restart safe)
    python -X utf8 -I src/round63_keysearch.py verdict              # the pass marks, panel by panel

The lock shape (which part of a word carries a letter) is TRIED, not taken from the true key. The true key is used only to label a book
Latin or shuffled, so we can score our own success. A word's carrier is its middle and ending (core), or front and ending (ends), or the
whole word. A carrier in the table says its letter; a word that cuts into two table carriers says two; anything else is silent.

The verdict is scored ONLY on the held-back third, ONLY on the decoded letters, with a Latin letter model the search never saw (Grok, Neon).
A key passes only if a Latin book beats every shuffled twin by a clear margin on that held-back third (all four reviews agree).
"""
import gzip
import os
import json
import math
import random
import re
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
BANK = ROOT.parent / "cipher-bank/books/texts"
LIB = ROOT / "data/library63"
OUT = ROOT / "work/par/r63" / os.environ.get("KS_OUT", "keysearch2")     # KS_OUT and KS_BUDGET: a second run with more search time
LAYOUT = json.loads((ROOT / "data/outside/fakebooks/layout.json").read_text(encoding="utf-8"))["pages"]
HEART = re.compile(r"cth|ckh|cph|cfh|ch|sh|[ktpfe]")
ALPHA = "abcdefghilmnopqrstux"
IDX = {c: i for i, c in enumerate(ALPHA)}
NL = len(ALPHA)
LATIN_FOR_MODEL = ("latin_0050bc_war", "latin_0400_confessions", "latin_1484_travel", "latin_1521_medicine")   # never the hidden Pliny


def carrier(text, shape):
    if shape == "word":
        return text
    m = HEART.search(text)
    if shape == "ends":
        return "-" + text if not m else text[:m.start()] + "|" + re.sub(r"^(?:cth|ckh|cph|cfh|ch|sh|[ktpfe])+", "", text[m.start():])
    return text[m.start():].replace("p", "k").replace("f", "t") if m else "-" + text


def plain(path):
    t = "".join(c for c in path.read_text(encoding="utf-8").lower() if c.isalpha())
    t = "".join({"w": "uu", "j": "i", "k": "c", "y": "i", "z": "s", "v": "u"}.get(c, c) for c in t)
    return [IDX[c] for c in t if c in IDX]


def latin_model():
    c3 = np.zeros((NL, NL, NL)); c2 = np.zeros((NL, NL)); c1 = np.zeros(NL)
    for name in LATIN_FOR_MODEL:
        t = np.array(plain(BANK / f"{name}.txt"))
        np.add.at(c3, (t[:-2], t[1:-1], t[2:]), 1); np.add.at(c2, (t[:-1], t[1:]), 1); np.add.at(c1, t, 1)
    p1 = (c1 + 1) / (c1.sum() + NL)
    p2 = (c2 + 20 * p1[None, :]) / (c2.sum(1, keepdims=True) + 20)
    p3 = (c3 + 8 * p2[None, :, :]) / (c3.sum(2, keepdims=True) + 8)
    return np.log(p3)


def words_by_page(d):
    """[(page index, [carriers-of-words the reader sees])], paragraph-first words dropped, silent pages dropped."""
    book = {(p, l): ws for p, l, ws in d["lines"]}
    quiet = set(d.get("pages with nothing", []))
    out = {"A": [], "B": []}
    for pi, p in enumerate(LAYOUT):
        s, fresh = p["language"] or "A", True
        for l in p["lines"]:
            if l["count"] and l["kind"][0] == "P":
                if p["name"] not in quiet:
                    out[s].append((pi, book[p["name"], l["number"]][1 if l["starts"] or fresh else 0:]))
                fresh = False
    return out


def to_ids(rows, shape, least):
    """Each word -> its carrier class id (common carriers only). Returns ids and a page number for each, and the class names."""
    cs = [carrier(w, shape) for _pi, ws in rows for w in ws]
    pageof = [pi for pi, ws in rows for _w in ws]
    cnt = Counter(cs)
    names = [k for k, v in cnt.most_common() if v >= least]
    cls = {k: i for i, k in enumerate(names)}
    ids = np.array([cls.get(c, len(names)) for c in cs])          # len(names) = "rare/none"
    return ids, np.array(pageof), names


def make_score(ids, K, lp3):
    n = np.bincount(ids, minlength=K + 1).astype(float)
    N = len(ids)

    def score(key):
        L = key[ids]
        m = L < NL
        Ls = L[m]
        ns = int(m.sum()); nq = N - ns
        tot = np.bincount(key, weights=n, minlength=NL + 1)
        emit = (n * (np.log(np.maximum(n, 1)) - np.log(np.maximum(tot[key], 1)))).sum()
        lat = lp3[Ls[:-2], Ls[1:-1], Ls[2:]].sum() if ns > 2 else 0.0
        return lat + emit + (ns * math.log(ns / N) if ns else 0) + (nq * math.log(nq / N) if nq else 0)
    return score


def polish(key, K, score, rng, choices, budget, only=None):
    """Class by class, try every choice and keep the best, until nothing helps."""
    cur, t0, improved = score(key), time.time(), True
    while improved and time.time() - t0 < budget:
        improved = False
        for i in rng.sample(range(only or K), only or K):
            old = key[i]; bl, bs = old, cur
            for L in choices:
                if L != old:
                    key[i] = L; x = score(key)
                    if x > bs + 1e-9: bl, bs = L, x
            key[i] = bl
            if bl != old: cur, improved = bs, True
    return cur


def climb(ids, K, lp3, rng, budget):
    """Four first guesses (a search from chance fails): the 40 and 80 commonest classes, and the 40 and 80 classes that tell most about
    their neighbours. Each is solved alone as if only those spoke; then every class may become a letter or silent under the full score;
    then the classes now speaking are solved again, at most twice. The best of the four is kept, or 'all silent' if that scores better."""
    score = make_score(ids, K, lp3)
    n = np.bincount(ids, minlength=K + 1).astype(float)
    pair = np.zeros((K + 1, K + 1)); np.add.at(pair, (ids[:-1], ids[1:]), 1)
    E = pair.sum(1, keepdims=True) * pair.sum(0, keepdims=True) / pair.sum()
    g = np.where(pair > 0, pair * np.log(np.maximum(pair, 1e-9) / np.maximum(E, 1e-9)), 0)
    tell = ((g.sum(1) + g.sum(0)) / np.maximum(n, 1))[:K]
    seeds = [np.arange(min(40, K)), np.arange(min(80, K)), np.argsort(-tell)[:40], np.argsort(-tell)[:80]]
    each = budget / len(seeds)

    def solve(members):
        members = np.array(sorted(members)); M = len(members)
        back = np.full(K + 1, -1); back[members] = np.arange(M)
        sub = back[ids]; sub = sub[sub >= 0]
        sub_score = make_score(sub, M, lp3)
        top, tkey = -1e18, None
        for _ in range(4):
            k0 = np.array([rng.randrange(NL) for _ in range(M)] + [NL])
            c = polish(k0, M, sub_score, rng, range(NL), each / 20)
            if c > top: top, tkey = c, k0.copy()
        key = np.full(K + 1, NL); key[members] = tkey[:M]
        return key

    silent = np.full(K + 1, NL)
    best, bkey = score(silent), silent
    for members in seeds:
        key = solve(members)
        cur = polish(key, K, score, rng, range(NL + 1), each / 4)
        for _ in range(2):
            sp = np.flatnonzero(key[:K] < NL)
            if len(sp) < 5:
                break
            k2 = solve(sp)
            c2 = polish(k2, K, score, rng, range(NL + 1), each / 6)
            if c2 > cur + 1e-6: key, cur = k2, c2
            else: break
        if cur > best: best, bkey = cur, key.copy()
    return bkey, score


def held_gain(key, ids_test, n_fit, lp3):
    """Bits a DECODED LETTER that the found key wins over 'no order', on words the search never saw. Only the letters it calls speaking."""
    L = key[ids_test]
    m = L < NL
    Ls = L[m]
    if len(Ls) < 50:
        return None
    tot = np.bincount(key, weights=n_fit, minlength=NL + 1)[:NL] + .5
    p = tot / tot.sum()
    ll = lp3[Ls[:-2], Ls[1:-1], Ls[2:]].sum()
    base = np.log(p[Ls[2:]]).sum()                                # same letters, order forgotten
    return float((ll - base) / math.log(2) / (len(Ls) - 2))


def search_book(num, shapes=("core",), least=15, budget=float(os.environ.get("KS_BUDGET", 240)), hold=1 / 3):
    d = json.load(gzip.open(num if isinstance(num, Path) else LIB / f"{num:04}.json.gz"))
    if "failed" in d:
        return None
    rng = random.Random(num.name if isinstance(num, Path) else num)
    lp3 = MODEL
    rows = words_by_page(d)
    kind = "shuffled" if d.get("how", {}).get("order") == "shuffled" else ("latin" if d.get("table") else "no message")
    best = None
    for shape in shapes:
        gains, right = {}, {}
        for s in "AB":
            ids, pageof, names = to_ids(rows[s], shape, least)
            K = len(names)
            if K < 10 or len(ids) < 400:
                continue
            pages = sorted(set(pageof.tolist()))
            rng.shuffle(pages)
            test_pages = set(pages[:max(1, int(len(pages) * hold))])
            fit = ~np.isin(pageof, list(test_pages))
            key, _score = climb(ids[fit], K, lp3, rng, budget)
            n_fit = np.bincount(ids[fit], minlength=K + 1).astype(float)
            g = held_gain(key, ids[~fit], n_fit, lp3)
            if g is not None:
                gains[s] = g
            if shape == d.get("how", {}).get("carrier") and d.get("table"):          # for our own score only: how much of the true table came back
                true = np.array([IDX.get(d["table"][s].get(c, "-"), NL) for c in names] + [NL])
                sp = true[:K] < NL
                right[s] = [int(((key[:K] == true[:K]) & sp).sum()), int(sp.sum()), int(((key[:K] < NL) & ~sp).sum())]
        if gains:
            top = max(gains.values())
            if best is None or top > best["held gain"]:
                best = {"shape": shape, "held gain": round(top, 3), "by style": {s: round(v, 3) for s, v in gains.items()}, "right": right}
    return {"file": num.name if isinstance(num, Path) else num, "kind": kind, "units": d.get("units"), "how": {k: v for k, v in d.get("how", {}).items() if k in ("order", "speak", "spellings", "carrier", "silent", "where", "text")}, **(best or {"held gain": None})}


PANEL = None
MODEL = None


PANEL_DIR = ROOT / "data/library63p"
VARIANTS = {"half": {}, "quarter": {"speak": .25}, "tenth": {"speak": .1}, "ends": {"carrier": "ends"}, "word": {"carrier": "word"},
            "nine": {"spellings": 9}, "silent40": {"silent": 40}}


def write_panel(variant, k, of, count=12):
    """Books with Latin and twins with the letters shuffled, by the mended scribe, with new start numbers. 'half' keeps its first 20."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import round63_scribe as sc
    PANEL_DIR.mkdir(parents=True, exist_ok=True)
    tag = "" if variant == "half" else variant + "_"
    first = 69000 if variant == "half" else 70000 + 100 * list(VARIANTS).index(variant)
    jobs = [(order, first + i) for i in range(20 if variant == "half" else count) for order in ("latin", "shuffled")]
    for n, (order, seed) in enumerate(jobs):
        path = PANEL_DIR / f"p_{tag}{order}_{seed}.json.gz"
        if n % of != k or path.exists():
            continue
        how = {**sc.BASE, **VARIANTS[variant], "order": order, "match": True, "again": .2}
        try:
            book, table, sent, quiet, tell = sc.one_book(seed, how)
        except ValueError as e:
            print(variant, seed, "not written:", e, flush=True)
            continue
        assert sc.read(book, table, how["carrier"], set(quiet)) == sent
        path.write_bytes(gzip.compress(json.dumps({"group": "panel", "seed": seed, "how": how, "units": len(sent), "table": {s: table[s][0] for s in "AB"},
                         "pages with nothing": quiet, "lines": [[p, l, ws] for (p, l), ws in book.items()]}, ensure_ascii=False).encode()))


def build_panel(variant):
    """(book, shape to search with). The shape is that of the variant: on the real book every listed shape is tried, each against its own twins."""
    tag = "" if variant == "half" else variant + "_"
    shape = VARIANTS[variant].get("carrier", "core")
    books = sorted(PANEL_DIR.glob(f"p_{tag}latin_*.json.gz")) + sorted(PANEL_DIR.glob(f"p_{tag}shuffled_*.json.gz"))
    return [(b, shape) for b in books + sorted(LIB.glob("e_round46_make3_*.json.gz"))[:10] + sorted(LIB.glob("e_round46_make4_*.json.gz"))[:10]]


def verdict(variant):
    shape = VARIANTS[variant].get("carrier", "core")
    rows = [json.loads(p.read_text(encoding="utf-8")) for p in (OUT / shape).glob("*.json")]
    tag = "p_latin_" if variant == "half" else f"p_{variant}_"
    rows = [r for r in rows if r["kind"] == "no message" or str(r["file"]).startswith(tag) or (variant == "half" and str(r["file"]).startswith("p_shuffled_"))]
    val = lambda r: -9.0 if r["held gain"] is None else r["held gain"]
    lat = sorted(val(r) for r in rows if r["kind"] == "latin")
    empt = sorted(val(r) for r in rows if r["kind"] != "latin")
    if not lat or not empt:
        return print(variant, "not run yet")
    bar = empt[-1] + .3
    right = [x for r in rows if r["kind"] == "latin" for x in (r.get("right") or {}).values()]
    print(f"{variant:9} Latin books over every empty book by 0.3: {sum(x >= bar for x in lat):2} of {len(lat):2} | Latin low {lat[0]:+.2f} middle {lat[len(lat)//2]:+.2f} high {lat[-1]:+.2f}"
          f" | empty ({len(empt)}) highest {empt[-1]:+.2f} | spellings right {sum(x[0] for x in right)} of {sum(x[1] for x in right)}, silent called a letter {sum(x[2] for x in right)}"
          f" | all silent: Latin {sum(x == -9 for x in lat)}, empty {sum(x == -9 for x in empt)}")


if __name__ == "__main__":
    MODEL = latin_model()
    if sys.argv[1] == "write":
        write_panel(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    elif sys.argv[1] == "one":
        print(json.dumps(search_book(int(sys.argv[2])), ensure_ascii=False))
    elif sys.argv[1] == "panel":
        k, of = int(sys.argv[3]), int(sys.argv[4])
        for i, (num, shape) in enumerate(b for b in build_panel(sys.argv[2]) if not os.environ.get("KS_SKIP_EMPTY") or b[0].name.startswith("p_")):
            p = OUT / shape / (num.name.replace(".json.gz", "") + ".json")
            p.parent.mkdir(parents=True, exist_ok=True)
            if i % of != k or p.exists():
                continue
            r = search_book(num, shapes=(shape,))
            p.write_text(json.dumps(r, ensure_ascii=False), encoding="utf-8")
            print(json.dumps(r, ensure_ascii=False), flush=True)
    else:
        for v in (sys.argv[2:] or VARIANTS):
            verdict(v)
