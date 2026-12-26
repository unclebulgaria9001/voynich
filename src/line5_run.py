"""Line maker, version 5: count its settings, make texts, score them. FIRST ("explore") HALF ONLY, Currier B.

    python -I src/line5_run.py count                    # settings of version 5, by simple counting on the first half
    python -I src/line5_run.py book                     # the book's own numbers for the extra checks
    python -I src/line5_run.py score <variant> <from> <to>   # make texts for seeds from..to-1 and score them
    python -I src/line5_run.py table                    # the summary table

Variants: v1 v2 v3 v4 (saved best settings, as fitted on the first half in LINEMAKER.md) and the version 5 ladder
(see VARIANTS below). Each text is poured into the first half's own page and line layout (Currier B paragraph lines).

Scoring, unchanged from CIPHERS2.md / NUMBERS.md: the ten frozen measures (src/measures.py), each gap to the book
counted in spreads of the comparison pool in results/numbers_measures_explore.csv (Currier B rows); a hit is a gap of
half a spread or less; distance is the root mean square gap; a measure a text cannot give counts as 2 spreads.

Extra checks, never used for fitting:
  place      place-in-line drift of sh and t (PLACE.md's r, page means taken out; lines of 5+ words, ends left out)
  pagetail   page-level spread of the four switches against a stem shuffle (PAGETAIL.md)
  repeat     share of next-door word pairs in a line that are the same word, and its ratio to a page shuffle
  near       share of words with a one-sign look-alike in the three lines above (CIPHERS2.md test 2)

This script has no path to the second half: it calls numbers_run.load_half("explore") only. Held-back leaves are never
loaded (loader.load() leaves them out).
"""
import json
import random
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import measures as m
import numbers_run as nr
from loader import ROOT, glyphs

RESULTS = ROOT / "results"
SEED0 = 52000
COUNTS = RESULTS / "line5_counts_B_explore.json"
BOOK = RESULTS / "line5_book_B_explore.json"


def half_B():
    return [p for p in nr.load_half("explore") if p.language == "B"
            and any(l.kind[0] == "P" and l.words for l in p.lines)]


# ---------- the makers ----------

OLD = {"v1": ("line_make", "line_fit_B.json"), "v2": ("line_make2", "line2_fit_B.json"),
       "v3": ("line_make3", "line3_fit_B.json"), "v4": ("line_make4", "line4_fit_B.json")}


def variants():
    import line5_make as v5
    return v5.VARIANTS


def make_texts(variant, seeds):
    pages = half_B()
    import line_make as v1
    shape = [[(s, len(ws)) for s, ws in pg] for pg in v1.page_rows(pages)]
    if variant in OLD:
        mod_name, fit = OLD[variant]
        mod = __import__(mod_name)
        setting = json.loads((RESULTS / fit).read_text(encoding="utf-8"))["best"]["setting"]
        L = mod.learn(pages)
        for s in seeds:
            yield s, mod.make(setting, L, shape, seed=SEED0 + s)
    else:
        import line5_make as v5
        counts = json.loads(COUNTS.read_text(encoding="utf-8"))
        L = v5.learn(pages, counts)
        flags = v5.VARIANTS[variant]
        for s in seeds:
            yield s, v5.make(flags, L, shape, seed=SEED0 + s)


# ---------- the ten measures and the distance ----------

def pool_B():
    rows = nr.load_rows(RESULTS / "numbers_measures_explore.csv")
    here = [r for r in rows if r["pages"] == "B"]
    book = np.array([next(r for r in here if r["group"] == "book")[k] for k in m.NAMES], dtype=float)
    pool = np.array([[r[k] for k in m.NAMES] for r in here if r["group"] in ("language", "cipher", "nonsense")],
                    dtype=float)
    sample = next(r for r in here if r["name"] == "published_copy_sample")
    return book, np.nanstd(pool, axis=0), sample


def gaps(values, book, spread):
    gap = (np.array([values[k] for k in m.NAMES], dtype=float) - book) / spread
    gap = np.where(np.isnan(gap), nr.PENALTY, gap)
    return {"distance": float(np.sqrt((gap ** 2).mean())), "hits": int((np.abs(gap) <= nr.NEAR).sum()),
            "gaps": {k: float(g) for k, g in zip(m.NAMES, gap)}}


# ---------- extra checks ----------

def check_place(text):
    import place_run as pr
    lines = pr.lines_from_text(text)
    out = {}
    for name, fn in pr.MAIN.items():
        T = pr.collect(lines, fn)
        got = pr.place_test(T, np.random.default_rng(1), nulls=()) if T is not None else {}
        out[name] = {"r": got.get("r"), "thirds": got.get("share by third (left, middle, right)"),
                     "share": got.get("share of second form")}
    return out


def check_pagetail(text, rng, shuffles=100):
    import pagetail_run as pt
    out = {}
    for name, fn in pt.SWITCHES.items():
        toks = [(pi, r[0], r[1]) for pi, page in enumerate(text) for line in page for w in line
                for r in [fn(tuple(glyphs(w)))] if r]
        rates, n = pt.page_rates(toks)
        if len(rates) < 8:
            out[name] = None
            continue
        obs = pt.wvar(rates, n)
        by_stem = defaultdict(list)
        for i, (_p, stem, _v) in enumerate(toks):
            by_stem[stem].append(i)
        nv = []
        for _ in range(shuffles):
            vals = [v for _p, _s, v in toks]
            for idxs in by_stem.values():
                picks = [vals[i] for i in idxs]
                rng.shuffle(picks)
                for i, pk in zip(idxs, picks):
                    vals[i] = pk
            r2, n2 = pt.page_rates([(p, s, vals[i]) for i, (p, s, _v) in enumerate(toks)])
            nv.append(pt.wvar(r2, n2))
        mn = float(np.mean(nv))
        sd = float(np.std(nv))
        out[name] = {"share": sum(v for _p, _s, v in toks) / len(toks), "page sd": obs ** 0.5,
                     "expected sd": mn ** 0.5, "share explained by stem mix and chance": mn / obs if obs else None,
                     "z": (obs - mn) / sd if sd else None, "pages": len(rates)}
    return out


def check_local(text, rng):
    import ciphers2_run as c2
    return c2.near_and_repeats(text, glyphs, rng, shuffles=10)


def extra(text, seed):
    rng = random.Random(seed)
    return {"place": check_place(text), "pagetail": check_pagetail(text, rng), "local": check_local(text, rng)}


# ---------- commands ----------

def run_book():
    pages = half_B()
    text = nr.paragraph_lines(pages, "B")
    book, spread, sample = pool_B()
    out = {"half": "explore (first) only", "ten measures (from numbers_measures_explore.csv)":
           {k: float(v) for k, v in zip(m.NAMES, book)},
           "spread": {k: float(v) for k, v in zip(m.NAMES, spread)},
           "published copy-and-change sample": {"ten": {k: float(sample[k]) for k in m.NAMES},
                                                **gaps(sample, book, spread)},
           "extra": extra(text, 7)}
    BOOK.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(out["extra"], indent=1))
    print("copy sample", out["published copy-and-change sample"]["distance"],
          out["published copy-and-change sample"]["hits"])


def run_score(variant, lo, hi):
    path = RESULTS / f"line5_scores_{variant}_B_explore.json"
    done = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
    have = {r["seed"] for r in done}
    book, spread, _ = pool_B()
    t0 = time.time()
    for s, text in make_texts(variant, [s for s in range(lo, hi) if s not in have]):
        t1 = time.time()
        t = m.from_words(text, glyphs)
        ten = m.measure_all(t, seed=3000 + s)
        row = {"variant": variant, "seed": s, "words": t.n, "ten": ten, **gaps(ten, book, spread),
               "extra": extra(text, 9000 + s)}
        done.append(row)
        path.write_text(json.dumps(done, indent=1) + "\n", encoding="utf-8", newline="\n")
        print(variant, s, f"dist {row['distance']:.2f} hits {row['hits']}",
              {k: round(v, 3) for k, v in ten.items()}, f"{time.time() - t1:.0f}s", flush=True)
        if time.time() - t0 > 240:
            print("stopping early to keep the run short", flush=True)
            break


def summarise(rows):
    def mean(xs):
        xs = [x for x in xs if x is not None]
        return float(np.mean(xs)) if xs else None

    out = {"texts": len(rows), "distance mean": mean([r["distance"] for r in rows]),
           "distance range": [min(r["distance"] for r in rows), max(r["distance"] for r in rows)],
           "hits mean": mean([r["hits"] for r in rows]), "hits range": [min(r["hits"] for r in rows),
                                                                        max(r["hits"] for r in rows)],
           "measures (mean)": {k: mean([r["ten"][k] for r in rows]) for k in m.NAMES},
           "measures (range)": {k: [min(r["ten"][k] for r in rows), max(r["ten"][k] for r in rows)]
                                for k in m.NAMES},
           "gap in spreads (mean)": {k: mean([r["gaps"][k] for r in rows]) for k in m.NAMES},
           "hit share by measure": {k: mean([abs(r["gaps"][k]) <= nr.NEAR for r in rows]) for k in m.NAMES}}
    ex = [r["extra"] for r in rows]
    out["place r (mean)"] = {k: mean([e["place"][k]["r"] for e in ex]) for k in ("ch / sh", "k / t")}
    out["place thirds (mean)"] = {k: [mean([e["place"][k]["thirds"][i] for e in ex]) for i in range(3)]
                                  for k in ("ch / sh", "k / t")}
    out["pagetail (mean)"] = {k: {f: mean([e["pagetail"][k][f] for e in ex if e["pagetail"][k]])
                                  for f in ("share", "page sd", "expected sd",
                                            "share explained by stem mix and chance", "z")}
                              for k in ex[0]["pagetail"]}
    out["local (mean)"] = {k: mean([e["local"][k] for e in ex]) for k in ex[0]["local"]}
    return out


def run_table():
    names = list(OLD) + list(variants())
    book = json.loads(BOOK.read_text(encoding="utf-8"))
    out = {"half": "explore (first) only, Currier B", "book": book, "variants": {}}
    for v in names:
        path = RESULTS / f"line5_scores_{v}_B_explore.json"
        if path.exists():
            rows = json.loads(path.read_text(encoding="utf-8"))
            out["variants"][v] = summarise(rows)
    (RESULTS / "line5_summary_B_explore.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8",
                                                          newline="\n")
    bp = book["extra"]["place"]
    print(f"{'book':8} place sh {bp['ch / sh']['r']} t {bp['k / t']['r']}  "
          f"near {book['extra']['local']['near copy rate']:.3f} rep {book['extra']['local']['repeat rate']:.4f}")
    for v, s in out["variants"].items():
        miss = [k for k, h in s["hit share by measure"].items() if h < 0.5]
        print(f"{v:8} n {s['texts']:2} dist {s['distance mean']:.2f} hits {s['hits mean']:.1f} "
              f"({s['hits range'][0]}-{s['hits range'][1]})  place sh {s['place r (mean)']['ch / sh']:+.3f} "
              f"t {s['place r (mean)']['k / t']:+.3f}  near {s['local (mean)']['near copy rate']:.3f} "
              f"rep {s['local (mean)']['repeat rate']:.4f} ({s['local (mean)']['repeat ratio']:.2f})  miss {' '.join(miss)}")


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "count":
        import line5_make as v5
        got = v5.count(half_B())
        COUNTS.write_text(json.dumps(got, indent=1) + "\n", encoding="utf-8", newline="\n")
        print(json.dumps(got, indent=1))
    elif what == "book":
        run_book()
    elif what == "score":
        run_score(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    elif what == "table":
        run_table()
