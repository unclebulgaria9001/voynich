"""Music test, part B (MUSIC-PLAN.md): the random-keys control, with planted checks Q0-Q3.

    python -I src/music_keys.py book B       # the Voynich, Currier B layout, first half only
    python -I src/music_keys.py book A
    python -I src/music_keys.py Q0           # real chant steps under their true key (B shape)
    python -I src/music_keys.py Q1           # real chant steps, random keys
    python -I src/music_keys.py Q2           # published copy-and-change sample, random keys
    python -I src/music_keys.py Q3           # plain Latin (1484), random keys
    python -I src/music_keys.py best         # best of 1,000 keys: real text against one shuffled copy (description)
    python -I src/music_keys.py summary      # Holm over the 8 book tests, verdict -> results/music_B.json

Key family (stand-in; the forum poster's keys could not be read): each sign type gets one of six actions with equal
chance: down 2, down 1, repeat, up 1, up 2, silent. Each line is one phrase; its first sounding note is 0 and each
later sounding sign moves the note by its step. A line counts if it has at least 4 notes.
Statistic: median over 100 keys. Null: 199 copies with words shuffled inside each page, same keys. Seed 20261226.
FIRST ("explore") HALF ONLY; held-back leaves never loaded (numbers_run.load_half("explore")).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import controls as c
import numbers_run as nr
from loader import ROOT, glyphs

RESULTS = ROOT / "results"
SEED = 20261226
KEYS, SHUFFLES, MIN_NOTES = 100, 199, 4
SILENT = 99
ACTIONS = np.array([-2, -1, 0, 1, 2, SILENT])
MEASURES = ["B1 range", "B2 return", "B3 gap fill", "B4 cadence"]
BETTER = {"B1 range": -1, "B2 return": 1, "B3 gap fill": 1, "B4 cadence": 1}   # melody-like direction


def arrays(pages, signs):
    """pages -> lines -> words  =>  (sign ids, line ids, number of sign types, sign names)."""
    names, ids, lids, n = {}, [], [], 0
    for page in pages:
        for line in page:
            seq = [s for w in line for s in signs(w)]
            if not seq:
                continue
            for s in seq:
                ids.append(names.setdefault(s, len(names)))
                lids.append(n)
            n += 1
    return np.array(ids, np.int32), np.array(lids, np.int32), len(names), list(names)


def measures(steps, lid):
    """steps: step per sign (SILENT for no note); lid: line id per sign. Returns the four measures."""
    snd = steps != SILENT
    s, L = steps[snd].astype(np.int64), lid[snd]
    if len(s) == 0:
        return [np.nan] * 4
    first = np.r_[True, L[1:] != L[:-1]]
    starts = np.flatnonzero(first)
    counts = np.diff(np.r_[starts, len(s)])
    mv = s.copy()
    mv[first] = 0                                     # the first note of a line is 0: its own step is not a move
    pitch = np.cumsum(mv)
    pitch = pitch - pitch[starts].repeat(counts)
    ends = np.r_[starts[1:], len(s)] - 1
    ok = counts >= MIN_NOTES
    rng_ = np.maximum.reduceat(pitch, starts) - np.minimum.reduceat(pitch, starts)
    b1 = float(rng_[ok].mean()) if ok.any() else np.nan
    b2 = float((pitch[ends][ok] == 0).mean()) if ok.any() else np.nan
    okline = ok[np.cumsum(first) - 1]                 # per sounding sign: its line counts
    nz = np.flatnonzero((mv != 0) & okline)
    if len(nz) < 2:
        return [b1, b2, np.nan, np.nan]
    same = L[nz[1:]] == L[nz[:-1]]
    leap = np.abs(mv[nz[:-1]]) >= 2
    sel = same & leap
    b3 = float((np.sign(mv[nz[1:]][sel]) != np.sign(mv[nz[:-1]][sel])).mean()) if sel.any() else np.nan
    last = np.r_[L[nz[1:]] != L[nz[:-1]], True]
    b4 = float((mv[nz[last]] < 0).mean())
    return [b1, b2, b3, b4]


def page_shuffle(pages, rng):
    out = []
    for page in pages:
        flat = [w for line in page for w in line]
        order = rng.permutation(len(flat))
        flat = [flat[i] for i in order]
        new, i = [], 0
        for line in page:
            new.append(flat[i:i + len(line)])
            i += len(line)
        out.append(new)
    return out


def random_keys(n_types, n, rng):
    return ACTIONS[rng.integers(0, len(ACTIONS), size=(n, n_types))]


def stat_random_keys(pages, signs, keys):
    ids, lid, _, _ = arrays(pages, signs)
    vals = np.array([measures(k[ids], lid) for k in keys])
    return np.nanmedian(vals, axis=0)


def stat_true_key(pages, signs, value):
    ids, lid, _, names = arrays(pages, signs)
    key = np.array([value(x) for x in names])
    return np.array(measures(key[ids], lid))


def test(pages, signs, stat):
    """stat(pages) -> 4 numbers. Returns real values, shuffle values and one-sided p per measure."""
    rng = np.random.default_rng(SEED)
    real = stat(pages)
    null = np.array([stat(page_shuffle(pages, rng)) for _ in range(SHUFFLES)])
    out = {}
    for j, name in enumerate(MEASURES):
        b = BETTER[name]
        ge = int(np.sum(b * null[:, j] >= b * real[j]))
        out[name] = {"real": float(real[j]), "shuffled mean": float(np.nanmean(null[:, j])),
                     "shuffled lowest": float(np.nanmin(null[:, j])), "shuffled highest": float(np.nanmax(null[:, j])),
                     "p": (1 + ge) / (SHUFFLES + 1)}
    return out


def holm(ps, alpha=0.05):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    passed, m = [False] * len(ps), len(ps)
    for rank, i in enumerate(order):
        if ps[i] <= alpha / (m - rank):
            passed[i] = True
        else:
            break
    return passed


def book_pages(language):
    return nr.paragraph_lines(nr.load_half("explore"), language)


def b_shape():
    return c.shape_of(book_pages("B"))


def chant_steps():
    import music_run as mr
    shape = b_shape()
    sample = mr.samples("E2", sum(map(sum, shape)), n=1)[0]
    return mr.lay_out(sample, "E2", shape)


def step_value(ch):
    import music_run as mr
    return mr.ALPHA.index(ch) - mr.STEP_CAP


def keys_for(pages, signs):
    _, _, n_types, _ = arrays(pages, signs)
    return random_keys(n_types, KEYS, np.random.default_rng(SEED))


def run(which, language="B"):
    if which == "book":
        pages, signs, label = book_pages(language), glyphs, f"book {language}"
    elif which == "Q0":
        pages, signs, label = chant_steps(), list, "Q0 chant steps, true key"
    elif which == "Q1":
        pages, signs, label = chant_steps(), list, "Q1 chant steps, random keys"
    elif which == "Q2":
        shape = b_shape()
        pages, signs, label = c.pour(nr.sample_words()[:sum(map(sum, shape))], shape), glyphs, "Q2 copy sample"
    elif which == "Q3":
        from make_compare_texts import read
        shape = b_shape()
        pages, signs, label = c.pour(read("latin_1484_travel")[:sum(map(sum, shape))], shape), list, "Q3 Latin"
    if which == "Q0":
        stat = lambda p: stat_true_key(p, signs, step_value)
    else:
        keys = keys_for(pages, signs)
        stat = lambda p: stat_random_keys(p, signs, keys)
    got = test(pages, signs, stat)
    ps = [got[k]["p"] for k in MEASURES]
    for k, h in zip(MEASURES, holm(ps)):
        got[k]["passes Holm over 4"] = h
    name = f"music_B_{which}{'_' + language if which == 'book' else ''}_explore.json"
    (RESULTS / name).write_text(json.dumps({"text": label, "results": got}, indent=1) + "\n", encoding="utf-8",
                                newline="\n")
    print(label, {k: (round(v["real"], 3), round(v["shuffled mean"], 3), v["p"]) for k, v in got.items()})


def run_best():
    out = {}
    for language in ("A", "B"):
        pages = book_pages(language)
        _, _, n_types, _ = arrays(pages, glyphs)
        keys = random_keys(n_types, 1000, np.random.default_rng(SEED + 1))
        shuf = page_shuffle(pages, np.random.default_rng(SEED + 2))
        res = {}
        for label, p in (("real", pages), ("shuffled", shuf)):
            ids, lid, _, _ = arrays(p, glyphs)
            vals = np.array([measures(k[ids], lid) for k in keys])
            res[label] = {m: float(np.nanmin(vals[:, j]) if BETTER[m] < 0 else np.nanmax(vals[:, j]))
                          for j, m in enumerate(MEASURES)}
            res[label + " median"] = {m: float(np.nanmedian(vals[:, j])) for j, m in enumerate(MEASURES)}
        out[language] = res
        print(language, res)
    (RESULTS / "music_B_best_explore.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8",
                                                       newline="\n")


def run_summary():
    def load(n):
        return json.loads((RESULTS / n).read_text(encoding="utf-8"))["results"]
    book = {lang: load(f"music_B_book_{lang}_explore.json") for lang in ("A", "B")}
    tests = [(lang, k, book[lang][k]["p"]) for lang in ("A", "B") for k in MEASURES]
    passed = holm([t[2] for t in tests])
    q = {w: load(f"music_B_{w}_explore.json") for w in ("Q0", "Q1", "Q2", "Q3")}
    qh = {w: holm([q[w][k]["p"] for k in MEASURES] + [1.0] * 4)[:4] for w in q}   # same 8-test layout as the book
    q0_ok = sum(qh["Q0"]) >= 3
    q1_any = any(qh["Q1"])
    neg_quiet = not any(qh["Q2"]) and not any(qh["Q3"])
    book_any = any(passed)
    if book_any and q0_ok and neg_quiet:
        verdict = "a lead"
    elif not book_any and q0_ok and q1_any:
        verdict = "nothing"
    else:
        verdict = "cannot tell"
    out = {"half": "explore (first) only", "tests": len(tests), "correction": "Holm at 0.05 over 8",
           "book": [{"language": l, "measure": k, "p": p, "passes Holm": h, **book[l][k]}
                    for (l, k, p), h in zip(tests, passed)],
           "planted": {w: {"results": q[w], "Holm passes (8-test layout)": qh[w]} for w in q},
           "Q0 ok": q0_ok, "Q1 sees a step notation": q1_any, "Q2 and Q3 quiet": neg_quiet, "verdict": verdict}
    (RESULTS / "music_B.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({k: v for k, v in out.items() if k not in ("planted",)}, indent=1))
    print({w: qh[w] for w in qh})


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "best":
        run_best()
    elif what == "summary":
        run_summary()
    else:
        run(what, sys.argv[2] if len(sys.argv) > 2 else "B")
