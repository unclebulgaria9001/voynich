"""Round 63, tests F, G and H: the frozen second key search with other models of the hidden language. Made-up books only; reads NO
manuscript text.

    python -X utf8 -I src/round63_models.py write SET K OF        # write books (SET: dev, F, G, H)
    python -X utf8 -I src/round63_models.py run TEST K OF         # search (TEST: devF, devG, F, G, H, devH) -> work/par/r63/models/TEST/...
    python -X utf8 -I src/round63_models.py verdict TEST          # the published marks

The search (round63_keysearch2.search_book2, which uses round63_keysearch) is imported and NOT changed. Only two things are swapped:
  * ks.MODEL, the letter model of the hidden language (it is read by the search and by the judge, held_gain);
  * for shorthand, the alphabet (ks.ALPHA, ks.IDX, ks.NL and the copies ks2.NL, ks2.IDX): 23 commonest signs of the MODEL text, every
    other sign folded into one sign '*', so 24 signs in place of 20.
Search settings (time per style, starts, sizes, rescue) are the search's own.
Choices are fixed in work/par/r63/models/CHOICES.md before any test set is run.
"""
import json
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import gzip  # noqa: E402
import math  # noqa: E402
import random  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from collections import Counter  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import round63_keysearch as ks  # noqa: E402
import round63_keysearch2 as ks2  # noqa: E402
import round63_scribe as sc  # noqa: E402

ROOT = ks.ROOT
P = ks.PANEL_DIR                                   # data/library63p
OUT = ROOT / "work/par/r63/models"
LATIN20 = ks.ALPHA
SHORT = ("shorthand medicine", "shorthand school")
OTHER = {"shorthand medicine": "shorthand school", "shorthand school": "shorthand medicine"}
FOLD_KEEP = 23                                     # commonest signs of the model text kept; the rest fold into '*'
SHORT_SMOOTH = tuple(json.loads(os.environ.get("R63M_SMOOTH", "[400, 100]")))   # shorthand model smoothing (a2, a3); env only for dev trials


# ---------- texts -----------------------------------------------------------------------------------------------------------
_plain = sc.plain


def kept_signs(model_text):
    """The shorthand alphabet: the 23 commonest signs of the MODEL text (never the hidden text), then '*' for all others."""
    c = Counter(_plain(model_text))
    return "".join(k for k, _n in c.most_common(FOLD_KEEP)) + "*"


def fold(t, alpha):
    keep = set(alpha)
    return "".join(c if c in keep else "*" for c in t)


def text_of(name):
    """Scribe's text by name. 'backwards:X' = text X letters in reverse order; 'fold:H|M' = shorthand H folded to the alphabet of M."""
    if name.startswith("backwards:"):
        return _plain(name.split(":", 1)[1])[::-1]
    if name.startswith("fold:"):
        h, m = name.split(":", 1)[1].split("|")
        return fold(_plain(h), kept_signs(m))
    return _plain(name)


sc.plain = text_of                                  # the scribe's one_book reads its text through sc.plain


# ---------- models ----------------------------------------------------------------------------------------------------------
def smooth(seqs, nl, a2=20, a3=8):
    """The same counts and smoothing as round63_keysearch.latin_model (a2=20, a3=8), for any list of index sequences."""
    c3 = np.zeros((nl, nl, nl)); c2 = np.zeros((nl, nl)); c1 = np.zeros(nl)
    for t in seqs:
        t = np.asarray(t)
        if len(t) < 3:
            continue
        np.add.at(c3, (t[:-2], t[1:-1], t[2:]), 1); np.add.at(c2, (t[:-1], t[1:]), 1); np.add.at(c1, t, 1)
    p1 = (c1 + 1) / (c1.sum() + nl)
    p2 = (c2 + a2 * p1[None, :]) / (c2.sum(1, keepdims=True) + a2)
    p3 = (c3 + a3 * p2[None, :, :]) / (c3.sum(2, keepdims=True) + a3)
    return np.log(p3)


def latin_model(backwards=False):
    """Forward: the published model (same four books). Backward: the same four books, each read from its end."""
    seqs = [ks.plain(ks.BANK / f"{n}.txt") for n in ks.LATIN_FOR_MODEL]
    return smooth([s[::-1] if backwards else s for s in seqs], ks.NL)


def short_model(model_text):
    alpha = kept_signs(model_text)
    idx = {c: i for i, c in enumerate(alpha)}
    return smooth([[idx[c] for c in fold(_plain(model_text), alpha)]], len(alpha), *SHORT_SMOOTH), alpha


def set_alphabet(alpha):
    """Swap the alphabet in both search modules (the search code is unchanged; it reads these module values at run time)."""
    idx = {c: i for i, c in enumerate(alpha)}
    ks.ALPHA, ks.IDX, ks.NL = alpha, idx, len(alpha)
    ks2.IDX, ks2.NL = idx, len(alpha)


# ---------- books -----------------------------------------------------------------------------------------------------------
def plan(which):
    """[(file name, seed, how)]. Twins: same seed and settings, letters shuffled (as write_panel does)."""
    half, quarter = {"speak": .5}, {"speak": .25}
    fwd, back = "plants", "backwards:plants"
    sh = lambda i: f"fold:{SHORT[i % 2]}|{OTHER[SHORT[i % 2]]}"   # noqa: E731  even seeds hide the medicine text, odd the school text
    jobs = []

    def add(tag, first, n, text, sp, twins=0):
        for i in range(n):
            jobs.append((f"{tag}_latin_{first + i}", first + i, {"text": text(i) if callable(text) else text, **sp, "order": "latin"}))
        for i in range(twins):
            jobs.append((f"{tag}_shuffled_{first + i}", first + i, {"text": text(i) if callable(text) else text, **sp, "order": "shuffled"}))
    if which == "dev":
        add("m_dev_F_backhalf", 73000, 2, back, half, 1)
        add("m_dev_F_fwdquarter", 73010, 2, fwd, quarter)
        add("m_dev_F_backquarter", 73020, 2, back, quarter)
        add("m_dev_G_half", 73100, 2, sh, half, 1)
        add("m_dev_G_more", 73102, 6, sh, half)
        add("m_dev_H_fwd", 73200, 4, fwd, half, 4)
        add("m_dev_H_back", 73210, 4, back, half, 4)
        add("m_dev_H_short", 73220, 4, sh, half, 4)
    elif which == "F":
        add("m_F_backhalf", 74000, 12, back, half, 4)
        add("m_F_backquarter", 74012, 12, back, quarter, 4)
        add("m_F_fwdquarter", 74024, 12, fwd, quarter, 4)
    elif which == "G":
        add("m_G_half", 74100, 12, sh, half, 6)
        add("m_G_quarter", 74112, 12, sh, quarter, 6)
    elif which == "H":
        add("m_H_fwd", 74200, 12, fwd, half, 4)
        add("m_H_back", 74212, 12, back, half, 4)
        add("m_H_short", 74224, 12, sh, half, 4)
    else:
        raise ValueError(which)
    return jobs


def write(which, k, of):
    P.mkdir(parents=True, exist_ok=True)
    for n, (name, seed, how0) in enumerate(plan(which)):
        path = P / f"{name}.json.gz"
        if n % of != k or path.exists():
            continue
        how = {**sc.BASE, **how0, "match": True, "again": .2}
        try:
            book, table, sent, quiet, tell = sc.one_book(seed, how)
        except ValueError as e:
            print(name, "not written:", e, flush=True)
            continue
        assert sc.read(book, table, how["carrier"], set(quiet)) == sent          # well formed: the reader gets back exactly what was sent
        path.write_bytes(gzip.compress(json.dumps({"group": "models " + which, "seed": seed, "how": how, "units": len(sent), "letters used": "".join(sorted(set(sent))),
                         "table": {s: table[s][0] for s in "AB"}, "pages with nothing": quiet, "lines": [[p, l, ws] for (p, l), ws in book.items()]},
                                                ensure_ascii=False).encode()))
        print("wrote", path.name, len(sent), "letters", flush=True)


def empties():
    return sorted(ks.LIB.glob("e_round46_make3_*.json.gz"))[:10] + sorted(ks.LIB.glob("e_round46_make4_*.json.gz"))[:10]


def book_files(which):
    return [P / f"{name}.json.gz" for name, _s, _h in plan(which)]


# ---------- F and G: the frozen search with a given model -------------------------------------------------------------------
def models_for(test, path):
    """[(model name, setup)] for one book. F: forward and backward Latin. G: shorthand from the OTHER shorthand text."""
    if test in ("F", "devF"):
        return ["forward", "backward"]
    if test in ("G", "devG"):
        d = json.load(gzip.open(path))
        t = d.get("how", {}).get("text", "")
        if t.startswith("fold:"):
            return ["short:" + t.split("|")[1]]
        return ["short:" + SHORT[sum(map(ord, path.name)) % 2]]            # a book without shorthand (empty books): a fixed model by name
    raise ValueError(test)


_cache = {}


def use_model(m):
    if m not in _cache:
        if m in ("forward", "backward"):
            set_alphabet(LATIN20)
            _cache[m] = (latin_model(m == "backward"), LATIN20)
        else:
            lp, alpha = short_model(m.split(":", 1)[1])
            _cache[m] = (lp, alpha)
    lp, alpha = _cache[m]
    set_alphabet(alpha)
    ks.MODEL = lp


def jobs_for(test):
    books = {"devF": [P / f"{n}.json.gz" for n in ("m_dev_F_backhalf_latin_73000", "m_dev_F_fwdquarter_latin_73010", "m_dev_F_backquarter_latin_73020",
                                                   "m_dev_F_backhalf_shuffled_73000")],
             "devG": [P / f"{n}.json.gz" for n in ("m_dev_G_half_latin_73100", "m_dev_G_half_latin_73101", "m_dev_G_more_latin_73102",
                                                   "m_dev_G_more_latin_73103")],
             "F": book_files("F") + empties(), "G": book_files("G") + empties()}[test]
    return [(b, m) for b in books for m in models_for(test, b)]


def run(test, k, of):
    if test.endswith("H"):
        return run_h(test, k, of)
    for i, (b, m) in enumerate(jobs_for(test)):
        p = OUT / (test + os.environ.get("R63M_TAG", "")) / m.replace(":", "_").replace(" ", "_") / (b.name.replace(".json.gz", "") + ".json")
        if i % of != k or p.exists():
            continue
        p.parent.mkdir(parents=True, exist_ok=True)
        use_model(m)
        t = time.time()
        r = ks2.search_book2(b)                                         # the frozen search; its judge uses the same ks.MODEL
        r["model"], r["wall seconds"] = m, round(time.time() - t)
        p.write_text(json.dumps(r, ensure_ascii=False), encoding="utf-8")
        print(json.dumps(r, ensure_ascii=False), flush=True)


MARK = 0.3


def group_of(name):
    if name.startswith("e_round46"):
        return "no message"
    parts = name.split("_")
    return parts[1] + "_" + parts[2] + ("" if parts[3] == "latin" else " twin")    # e.g. F_backhalf, F_backhalf twin


def verdict(test):
    if test.endswith("H"):
        return verdict_h(test)
    rows = {}
    for p in (OUT / test).glob("*/*.json"):
        r = json.loads(p.read_text(encoding="utf-8"))
        rows.setdefault(r["file"], {})[r["model"]] = r
    out = {}
    for f, by in sorted(rows.items()):
        name = f.replace(".json.gz", "")
        if len(by) < len(models_for(test.split("_")[0].replace("dev", ""), P / f if (P / f).exists() else ks.LIB / f)):
            continue
        fit = {m: sum(r["fit score over all silent"].values()) for m, r in by.items()}
        pick = max(sorted(by), key=lambda m: (fit[m], m == "forward"))              # better fit on the fitted pages; a tie (all silent) goes to forward
        r = by[pick]
        found = [s for s, g in r["by style"].items() if g >= MARK]
        g = group_of(name)
        want = "backward" if "back" in name else "forward"
        o = out.setdefault(g, {"books": 0, "found books": 0, "found right way": 0, "tables found": 0, "tables": 0, "right way": 0, "right": [0, 0, 0], "gains": []})
        o["books"] += 1
        o["tables"] += 2
        o["tables found"] += len(found)
        o["found books"] += bool(found)
        o["right way"] += pick == want
        o["found right way"] += bool(found) and pick == want
        o["gains"].append(r["held gain"])
        for x in (r.get("right") or {}).values():
            o["right"] = [a + b for a, b in zip(o["right"], x)]
    for g, o in out.items():
        gs = sorted(-9 if x is None else x for x in o.pop("gains"))
        print(f"{test} {g:22} books {o['books']:2} | found {o['found books']:2} (right way and found {o['found right way']:2}) | tables {o['tables found']}/{o['tables']}"
              f" | direction right {o['right way']} | spellings right {o['right'][0]}/{o['right'][1]}, silent called a letter {o['right'][2]} | best held gain low {gs[0]:+.2f} high {gs[-1]:+.2f}")
    return out


# ---------- H: no language --------------------------------------------------------------------------------------------------
# No model of any language is used anywhere here: no Latin, no shorthand, no letter counts from any text. The labels are 20 plain
# symbols with no meaning (the search's 20 places), plus 'silent'. The letter model is LEARNED from the fitted pages' own read-out.
#
# Score of a key on the fitted pages (what the frozen search maximises, with its letter model swapped for a learned one):
#   the search's own charges for silent and speaking words (round63_keysearch.make_score with a model of all zeros gives exactly
#   those, since its letter term is then 0), plus the letter term cross-fitted: the fitted pages are cut into two halves by page;
#   a 3-letter model learned (same smoothing formula as the published model) from the read-out of one half scores the read-out
#   of the other, and the other way round. So a key gains only when its letter habits carry from one half of the fitted pages to
#   the other: learning and scoring on the same words would reward any key.
# Search: the frozen polish (round63_keysearch.polish: class by class, every label or silent, until nothing helps) under that score,
#   from first guesses taken as in the second search: the 30, 40 or 50 classes with the lowest front sign (round63_keysearch2.front_tie,
#   which looks at word shapes only), given labels at random; many tries until the search's own time per style (240 s) is spent.
# Judge (held-back third, never seen): the frozen held_gain, with the 3-letter model learned from the read-out of ALL fitted pages.
H_SMOOTH = tuple(json.loads(os.environ.get("R63H_SMOOTH", "[20, 8]")))
H_SIZES = (30, 40, 50)
H_BUDGET = float(os.environ.get("R63H_BUDGET", 240))


def fast_model(L, nl, a2, a3):
    """smooth() for one read-out, with bincount (same numbers)."""
    c1 = np.bincount(L, minlength=nl).astype(float)
    c2 = np.bincount(L[:-1] * nl + L[1:], minlength=nl * nl).reshape(nl, nl).astype(float) if len(L) > 1 else np.zeros((nl, nl))
    c3 = (np.bincount((L[:-2] * nl + L[1:-1]) * nl + L[2:], minlength=nl ** 3).reshape(nl, nl, nl).astype(float) if len(L) > 2
          else np.zeros((nl, nl, nl)))
    p1 = (c1 + 1) / (c1.sum() + nl)
    p2 = (c2 + a2 * p1[None, :]) / (c2.sum(1, keepdims=True) + a2)
    p3 = (c3 + a3 * p2[None, :, :]) / (c3.sum(2, keepdims=True) + a3)
    return np.log(p3)


def h_score(f, K, half, sm):
    """Cross-fitted score (see above). half: True for fitted words on the first half of the fitted pages."""
    nl = ks.NL
    base = ks.make_score(f, K, np.zeros((nl, nl, nl)))          # the search's silent/speaking charges, letter term 0

    def lat(L, lp):
        return lp[L[:-2], L[1:-1], L[2:]].sum() if len(L) > 2 else 0.0

    def score(key):
        L = key[f]
        m = L < nl
        a, b = L[m & half], L[m & ~half]
        return base(key) + lat(b, fast_model(a, nl, *sm)) + lat(a, fast_model(b, nl, *sm))
    return score


def h_search(f, words, pages, K, rng, budget, sm=None):
    sm = sm or H_SMOOTH
    ps = sorted(set(pages.tolist()))
    rng2 = random.Random(f"{len(f)} {K} halves")
    rng2.shuffle(ps)
    half = np.isin(pages, ps[:len(ps) // 2])
    score = h_score(f, K, half, sm)
    order = np.argsort(ks2.front_tie(words, f, K))
    silent = np.full(K + 1, ks.NL)
    best, bkey, t0, i, log = score(silent), silent.copy(), time.time(), 0, []
    floor = best
    while time.time() - t0 < budget:
        m = min(H_SIZES[i % len(H_SIZES)], K)
        members = order[:m] if i < len(H_SIZES) or i % 2 == 0 else np.array(rng.sample(list(order[:min(K, int(m * 1.4))]), m))
        key = silent.copy()
        key[members] = [rng.randrange(ks.NL) for _ in members]
        cur = ks.polish(key, K, score, rng, range(ks.NL + 1), max(1.0, budget - (time.time() - t0)))
        log.append(round(cur - floor, 1))
        if cur > best:
            best, bkey = cur, key.copy()
        i += 1
    return bkey, best - floor, log


def h_book(path, budget=None, least=15, hold=1 / 3, sm=None):
    """One book, both styles, no language model anywhere. Same split of pages as the second search."""
    budget = budget or H_BUDGET
    sm = sm or H_SMOOTH
    set_alphabet(LATIN20)                                       # only its SIZE (20 labels) is used; the letters mean nothing here
    d = json.load(gzip.open(path))
    rows = ks.words_by_page(d)
    kind = "shuffled" if d.get("how", {}).get("order") == "shuffled" else ("latin" if d.get("table") else "no message")
    gains, right, secs, fitg, tries = {}, {}, {}, {}, {}
    for s in "AB":
        ids, fit, names = ks2.split(rows, s, "core", least, path.name, hold)
        K = len(names)
        if K < 10 or len(ids) < 400:
            continue
        _ids2, pageof, _n = ks.to_ids(rows[s], "core", least)
        words = np.array([w for _p, ws in rows[s] for w in ws], dtype=object)
        t = time.time()
        rng = random.Random(f"{path.name} {s} no language")
        key, fg, log = h_search(ids[fit], list(words[fit]), pageof[fit], K, rng, budget, sm)
        secs[s], fitg[s], tries[s] = round(time.time() - t), round(fg, 1), len(log)
        L = key[ids[fit]]
        lp_fit = fast_model(L[L < ks.NL], ks.NL, *sm)             # learned from the fitted pages only
        n_fit = np.bincount(ids[fit], minlength=K + 1).astype(float)
        g = ks.held_gain(key, ids[~fit], n_fit, lp_fit)
        if g is not None:
            gains[s] = g
        if d.get("table"):                                      # for our own count only, after the search and the judging
            tab = d["table"][s]
            true = [tab.get(c) for c in names]
            n = n_fit[:K]
            vote = {}
            for c in range(K):
                if key[c] < ks.NL and true[c] is not None:
                    vote.setdefault(int(key[c]), Counter())[true[c]] += n[c]
            lab = {l: v.most_common(1)[0][0] for l, v in vote.items()}   # each label read as the letter most of its words carry
            sp = [c for c in range(K) if true[c] is not None]
            right[s] = [sum(1 for c in sp if key[c] < ks.NL and lab.get(int(key[c])) == true[c]), len(sp),
                        sum(1 for c in range(K) if key[c] < ks.NL and true[c] is None), len({true[c] for c in sp})]
    top = max(gains.values()) if gains else None
    return {"file": path.name, "kind": kind, "held gain": None if top is None else round(top, 3), "by style": {s: round(v, 3) for s, v in gains.items()},
            "right": right, "fit score over all silent": fitg, "seconds": secs, "tries": tries, "smooth": list(sm)}


def h_books(test):
    if test == "H":
        return book_files("H") + empties()
    if test == "devH":                                          # 12 dev books with a message, 12 dev twins, 4 no-message books the tests never use
        extra = sorted(ks.LIB.glob("e_round46_make3_*.json.gz"))[10:12] + sorted(ks.LIB.glob("e_round46_make4_*.json.gz"))[10:12]
        hb = [b for b in book_files("dev") if "_H_" in b.name]
        lat, twin = [b for b in hb if "_latin_" in b.name], [b for b in hb if "_shuffled_" in b.name]
        by = lambda t, i: [b for b in lat if f"_H_{t}_" in b.name][i:i + 1] + [b for b in twin if f"_H_{t}_" in b.name][i:i + 1]   # noqa: E731
        first = [x for t in ("fwd", "back", "short") for x in by(t, 0) + by(t, 1)]
        return first + extra + [x for i in (2, 3) for t in ("fwd", "back", "short") for x in by(t, i)]
    if test == "devH4":                                         # a small set for comparing ways quickly
        return [P / f"{n}.json.gz" for n in ("m_dev_H_fwd_latin_73200", "m_dev_H_back_latin_73210", "m_dev_H_short_latin_73220",
                                             "m_dev_H_fwd_shuffled_73200", "m_dev_H_short_shuffled_73220")] + \
            sorted(ks.LIB.glob("e_round46_make3_*.json.gz"))[10:11] + sorted(ks.LIB.glob("e_round46_make4_*.json.gz"))[10:11]
    raise ValueError(test)


def run_h(test, k, of):
    tag = os.environ.get("R63M_TAG", "")
    for i, b in enumerate(h_books(test)):
        p = OUT / (test + tag) / (b.name.replace(".json.gz", "") + ".json")
        if (of > 0 and i % of != k) or p.exists():
            continue
        p.parent.mkdir(parents=True, exist_ok=True)
        if of == 0:                                             # 'of' 0: any number of workers, each book claimed by a lock file
            try:
                os.close(os.open(str(p) + ".lock", os.O_CREAT | os.O_EXCL))
            except FileExistsError:
                continue
        r = h_book(b)
        p.write_text(json.dumps(r, ensure_ascii=False), encoding="utf-8")
        print(json.dumps(r, ensure_ascii=False), flush=True)


H_MARK = None                                                   # set in CHOICES.md from the dev empty books before the test


def verdict_h(test, mark=None):
    mark = mark if mark is not None else (H_MARK if H_MARK is not None else MARK)
    out = {}
    for p in sorted((OUT / test).glob("*.json")):
        r = json.loads(p.read_text(encoding="utf-8"))
        name = r["file"].replace(".json.gz", "")
        g = group_of(name) if not name.startswith("m_dev") else ("dev " + name.split("_")[3] + ("" if "_latin_" in name else " twin"))
        if name.startswith("e_round46"):
            g = "no message"
        found = [s for s, v in r["by style"].items() if v >= mark]
        o = out.setdefault(g, {"books": 0, "found books": 0, "tables found": 0, "tables": 0, "right": [0, 0, 0], "gains": []})
        o["books"] += 1; o["tables"] += 2; o["tables found"] += len(found); o["found books"] += bool(found)
        o["gains"] += [v for v in r["by style"].values()] or [-9]
        for x in (r.get("right") or {}).values():
            o["right"] = [a + b for a, b in zip(o["right"], x[:3])]
    for g, o in sorted(out.items()):
        gs = sorted(o.pop("gains"))
        print(f"{test} mark {mark:+.2f} {g:22} books {o['books']:2} | found {o['found books']:2} | tables {o['tables found']}/{o['tables']}"
              f" | classes read right (label taken as its commonest letter) {o['right'][0]}/{o['right'][1]}, silent given a label {o['right'][2]}"
              f" | table gains low {gs[0]:+.3f} middle {gs[len(gs)//2]:+.3f} high {gs[-1]:+.3f}")
    return out


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "write":
        write(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    elif cmd == "run":
        run(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    elif cmd == "verdict":
        for t in sys.argv[2:]:
            verdict(t)
