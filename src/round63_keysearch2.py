"""Round 63, a second blind key search for books where only a quarter of the words speak. Made-up books only; reads NO manuscript text.

    python -X utf8 -I src/round63_keysearch2.py write-dev K OF        # write the dev panel (8 Latin + 8 shuffled, a quarter speak, start 71000+)
    python -X utf8 -I src/round63_keysearch2.py diagnose FILE...      # true key's score against 'all silent' and the old search (diagnosis only)
    python -X utf8 -I src/round63_keysearch2.py run dev|test|half K OF TAG   # blind search -> work/par/r63/keysearch_q/TAG/*.json (restart safe)
    python -X utf8 -I src/round63_keysearch2.py verdict TAG...        # the fixed pass mark

Imports the published search (round63_keysearch) and leaves it unchanged: same classes, same full score, same polish, same judge
(held-back third of the pages, read-out letters only).

Why the first search fails at a quarter (measured on the dev books with the true table, for diagnosis only): the true key scores far above
'all silent' (by about 600 to 900 nats in style A and 1,250 to 1,650 in style B) and stays put when polished, yet the search returns
'all silent'. So the score is fine and the search is stuck. Its first guesses are the cause: the 'classes that tell most about their
neighbours' are almost all SILENT (speaking classes tell least: their middle is forced by the letter, so the scribe's word-to-word habits
do not reach it), and the 40 commonest hold only about 22 speaking classes, too many silent ones for the solve to get anywhere.

What is new here: first guesses from the fronts. A speaking word's front is put on by habit whatever the letter, so a speaking class takes
fronts in about the same mix as all words; a silent class is a whole word the scribe knows, with its own fronts. The classes whose fronts
are least tied to them hold about 30 of the 37 speaking classes in the first 40. Then many cheap tries, each a short solve of a first
guess and one full polish, because the full polish finds the whole key once a guess has about 15 spellings right.
This assumes the scribe chooses the front apart from the carrier; a scribe who picks whole words for each letter would break it.
"""
import gzip
import json
import os
import random
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import round63_keysearch as ks  # noqa: E402

ROOT = ks.ROOT
PANEL_DIR = ks.PANEL_DIR
NL, IDX = ks.NL, ks.IDX
OUT = ROOT / "work/par/r63/keysearch_q"


def write_dev(k, of, count=8, first=71000, speak=.25, tag="qdev"):
    """Fresh books for development, same settings as write_panel's quarter, start numbers the test panel never used."""
    import round63_scribe as sc
    PANEL_DIR.mkdir(parents=True, exist_ok=True)
    jobs = [(order, first + i) for i in range(count) for order in ("latin", "shuffled")]
    for n, (order, seed) in enumerate(jobs):
        path = PANEL_DIR / f"p_{tag}_{order}_{seed}.json.gz"
        if n % of != k or path.exists():
            continue
        how = {**sc.BASE, "speak": speak, "order": order, "match": True, "again": .2}
        try:
            book, table, sent, quiet, tell = sc.one_book(seed, how)
        except ValueError as e:
            print(tag, seed, "not written:", e, flush=True)
            continue
        assert sc.read(book, table, how["carrier"], set(quiet)) == sent
        path.write_bytes(gzip.compress(json.dumps({"group": "dev", "seed": seed, "how": how, "units": len(sent), "table": {s: table[s][0] for s in "AB"},
                         "pages with nothing": quiet, "lines": [[p, l, ws] for (p, l), ws in book.items()]}, ensure_ascii=False).encode()))
        print("wrote", path.name, flush=True)






def front_tie(words, ids, K):
    """Letter-free sign of a speaking class: how strongly a class's front (the part before the middle) depends on the class, per word (G / n).
    A spelling's front is put on by habit, whatever the letter, so speaking classes take fronts like everyone else's; a silent word is a whole
    word the scribe knows, so its front goes with its middle. Low = more likely to speak."""
    fr = [w[:m.start()] if (m := ks.HEART.search(w)) else "-" for w in words]
    fset = {}
    F = np.array([fset.setdefault(f, len(fset)) for f in fr])
    M = np.zeros((K + 1, len(fset))); np.add.at(M, (ids, F), 1)
    g = M.sum(0) / M.sum()
    n = np.maximum(M.sum(1), 1)
    G = 2 * (M * np.log(np.maximum(M, 1e-12) / (n[:, None] * g[None, :]))).sum(1)
    return (G / n)[:K]




def solve(f, K, members, rng, starts, budget, lp3=None):
    """Letters for the given classes alone, as if only they spoke (as in round63_keysearch.climb, with more starts). lp3: letter model to use."""
    members = np.array(sorted(members)); M = len(members)
    back = np.full(K + 1, -1); back[members] = np.arange(M)
    sub = back[f]; sub = sub[sub >= 0]
    sub_score = ks.make_score(sub, M, ks.MODEL if lp3 is None else lp3)
    top, tkey = -1e18, None
    for _ in range(starts):
        k0 = np.array([rng.randrange(NL) for _ in range(M)] + [NL])
        c = ks.polish(k0, M, sub_score, rng, range(NL), budget / starts)
        if c > top: top, tkey = c, k0.copy()
    key = np.full(K + 1, NL); key[members] = tkey[:M]
    return key


def climb2(f, words, K, rng, budget=240.0, sizes=(30, 40, 50), starts=24, rescue=800.0):
    """First guesses from the front sign (the classes whose fronts are most like everyone else's), then the full score as before.
    What finds the key is the class-by-class polish under the full score, once a first guess has about 15 spellings right. The solve of a
    first guess gets there only now and then, and much more often when it keeps the best of many starts (dev book, style B: 1 try in 15
    with one start, 11 in 15 with eight). So: many tries until the time is spent, each the best of 'starts' solves and one full polish;
    a try within 'rescue' nats of 'all silent' gets its speaking classes solved again, as in the first search."""
    score = ks.make_score(f, K, ks.MODEL)
    order = np.argsort(front_tie(words, f, K))
    silent = np.full(K + 1, NL)
    best, bkey = score(silent), silent
    floor, t0, log = best, time.time(), []

    def more():
        """The first 30, 40 and 50 by the front sign, again and again (each solve is a new draw), and between them random handfuls
        from the front of the list, since a few silent classes in a first guess spoil it."""
        i = 0
        while time.time() - t0 < budget:
            m = sizes[i % len(sizes)]
            if i < len(sizes) or i % 2 == 0:
                yield order[:min(m, K)]
            else:
                pool = list(order[:min(K, int(m * 1.4))])
                yield np.array(rng.sample(pool, min(m, len(pool))))
            i += 1

    for members in more():
        key = solve(f, K, members, rng, starts, 60)
        cur = ks.polish(key, K, score, rng, range(NL + 1), 60)
        for _ in range(2):
            sp = np.flatnonzero(key[:K] < NL)
            if len(sp) < 5 or cur < floor - rescue:            # far below 'all silent': solving again seldom saves it; try a new guess
                break
            k2 = solve(f, K, sp, rng, starts, 60)
            c2 = ks.polish(k2, K, score, rng, range(NL + 1), 60)
            if c2 > cur + 1e-6: key, cur = k2, c2
            else: break
        log.append(round(cur - floor, 1))
        if cur > best: best, bkey = cur, key.copy()
    return bkey, score, log


def search_book2(path, least=15, budget=240.0, hold=1 / 3):
    d = load(path)
    rows = ks.words_by_page(d)
    kind = "shuffled" if d.get("how", {}).get("order") == "shuffled" else ("latin" if d.get("table") else "no message")
    gains, right, secs, silent_gain = {}, {}, {}, {}
    for s in "AB":
        ids, fit, names = split(rows, s, "core", least, path.name, hold)
        K = len(names)
        if K < 10 or len(ids) < 400:
            continue
        words = np.array([w for _p, ws in rows[s] for w in ws], dtype=object)
        t = time.time()
        rng = random.Random(f"{path.name} {s} search")
        key, score, _log = climb2(ids[fit], list(words[fit]), K, rng, budget)
        secs[s] = round(time.time() - t)
        silent_gain[s] = round(score(key) - score(np.full(K + 1, NL)), 1)
        n_fit = np.bincount(ids[fit], minlength=K + 1).astype(float)
        g = ks.held_gain(key, ids[~fit], n_fit, ks.MODEL)
        if g is not None:
            gains[s] = g
        if d.get("table"):                                          # for our own score only, after the search and the judging
            true = true_key(d, s, names)
            sp = true[:K] < NL
            right[s] = [int(((key[:K] == true[:K]) & sp).sum()), int(sp.sum()), int(((key[:K] < NL) & ~sp).sum())]
    top = max(gains.values()) if gains else None
    return {"file": path.name, "kind": kind, "held gain": None if top is None else round(top, 3), "by style": {s: round(v, 3) for s, v in gains.items()},
            "right": right, "fit score over all silent": silent_gain, "seconds": secs}


def books(which):
    P = PANEL_DIR
    if which == "devlatin":
        return sorted(P.glob("p_qdev_latin_*.json.gz"))
    if which == "dev":
        return sorted(P.glob("p_qdev_latin_*.json.gz")) + sorted(P.glob("p_qdev_shuffled_*.json.gz"))
    if which == "test":
        return (sorted(P.glob("p_quarter_latin_*.json.gz")) + sorted(P.glob("p_quarter_shuffled_*.json.gz"))
                + sorted(ks.LIB.glob("e_round46_make3_*.json.gz"))[:10] + sorted(ks.LIB.glob("e_round46_make4_*.json.gz"))[:10])
    if which == "half":
        return [P / f"p_{o}_6900{i}.json.gz" for o in ("latin", "shuffled") for i in range(8)]
    raise ValueError(which)


def run(which, k, of, tag):
    out = OUT / tag
    out.mkdir(parents=True, exist_ok=True)
    for i, b in enumerate(books(which)):
        p = out / (b.name.replace(".json.gz", "") + ".json")
        if i % of != k or p.exists():
            continue
        r = search_book2(b, budget=float(os.environ.get("KS2_BUDGET", 240)))
        p.write_text(json.dumps(r, ensure_ascii=False), encoding="utf-8")
        print(json.dumps(r, ensure_ascii=False), flush=True)


def verdict(tag):
    rows = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((OUT / tag).glob("*.json"))]
    val = lambda r: -9.0 if r["held gain"] is None else r["held gain"]
    lat = sorted(val(r) for r in rows if r["kind"] == "latin")
    empt = sorted(val(r) for r in rows if r["kind"] != "latin")
    if not lat or not empt:
        return print(tag, "not run yet")
    bar = empt[-1] + .3
    right = [x for r in rows if r["kind"] == "latin" for x in (r.get("right") or {}).values()]
    secs = [sum(r["seconds"].values()) for r in rows]
    print(f"{tag}: Latin books over every empty book by 0.3: {sum(x >= bar for x in lat)} of {len(lat)} | Latin low {lat[0]:+.2f} middle {lat[len(lat)//2]:+.2f} high {lat[-1]:+.2f}"
          f" | empty ({len(empt)}) highest {empt[-1]:+.2f}, empty books with any key (not all silent) {sum(x != -9 for x in empt)}"
          f" | spellings right {sum(x[0] for x in right)} of {sum(x[1] for x in right)}, silent called a letter {sum(x[2] for x in right)}"
          f" | all silent: Latin {sum(x == -9 for x in lat)}, empty {sum(x == -9 for x in empt)} | seconds a book, middle {sorted(secs)[len(secs)//2]}")


def load(path):
    return json.load(gzip.open(path))


def split(rows, s, shape, least, seed, hold=1 / 3):
    """Ids of one style, and which words are in the fitted part. Its own chance numbers, so the split does not depend on the search."""
    ids, pageof, names = ks.to_ids(rows[s], shape, least)
    pages = sorted(set(pageof.tolist()))
    random.Random(f"{seed} {s} split").shuffle(pages)
    test = set(pages[:max(1, int(len(pages) * hold))])
    fit = ~np.isin(pageof, list(test))
    return ids, fit, names


def true_key(d, s, names):
    """DIAGNOSIS ONLY: the true table on the classes."""
    return np.array([IDX.get(d["table"][s].get(c, "-"), NL) for c in names] + [NL])


def diagnose(path, budget=120.0, least=15):
    d = load(path)
    rows = ks.words_by_page(d)
    out = {"file": path.name}
    for s in "AB":
        ids, fit, names = split(rows, s, "core", least, path.name)
        K = len(names)
        f = ids[fit]
        score = ks.make_score(f, K, ks.MODEL)
        tk = true_key(d, s, names)
        silent = np.full(K + 1, NL)
        r = {"K": K, "words": int(len(f)), "true speaking classes": int((tk[:K] < NL).sum()), "speaking words": int((tk[f] < NL).sum()),
             "true": round(score(tk), 1), "all silent": round(score(silent), 1)}
        k2 = tk.copy()
        r["true polished"] = round(ks.polish(k2, K, score, random.Random(1), range(NL + 1), 60), 1)
        r["true polished right"] = int(((k2[:K] == tk[:K]) & (tk[:K] < NL)).sum())
        t = time.time()
        key, _ = ks.climb(f, K, ks.MODEL, random.Random(path.name + s), budget)
        r["old found"] = round(score(key), 1)
        r["old right"] = int(((key[:K] == tk[:K]) & (tk[:K] < NL)).sum())
        r["old speaking classes"] = int((key[:K] < NL).sum())
        r["old seconds"] = round(time.time() - t)
        n_fit = np.bincount(f, minlength=K + 1).astype(float)
        r["held gain true"] = ks.held_gain(tk, ids[~fit], n_fit, ks.MODEL)
        out[s] = r
    return out


if __name__ == "__main__":
    ks.MODEL = ks.latin_model()
    if sys.argv[1] == "write-dev":
        write_dev(int(sys.argv[2]), int(sys.argv[3]))
    elif sys.argv[1] == "run":
        run(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
    elif sys.argv[1] == "verdict":
        for t in sys.argv[2:]:
            verdict(t)
    elif sys.argv[1] == "diagnose":
        for p in sys.argv[2:]:
            print(json.dumps(diagnose(Path(p))), flush=True)
