"""Music test, part A (MUSIC-PLAN.md): real chant in six encodings, poured into the book's lines, ten frozen measures.

    python -I src/music_run.py measures B E1      # one language, one encoding (3 samples); repeat for E1..E7, A and B
    python -I src/music_run.py local B            # neighbour repeats and near copies, every encoding and sample
    python -I src/music_run.py closest            # distances, planted checks P1-P3, verdict -> results/music_A.json

FIRST ("explore") HALF ONLY: the book's shape comes from numbers_run.load_half("explore"), which never loads the
held-back leaves. All choices are those frozen in results/music_plan.json. Seed 20261226.
"""
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import controls as c
import measures as m
import numbers_run as nr
from loader import ROOT

RESULTS = ROOT / "results"
SEED = 20261226
ALPHA = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMN"     # 40 one-character signs
STEP_CAP = 6
ENCODINGS = ["E1", "E2", "E3", "E4", "E5", "E6", "E7"]
OUTLINES = [""] + [a for a in "UDS"] + [a + b for a in "UDS" for b in "UDS"] + \
           [a + b + d for a in "UDS" for b in "UDS" for d in "UDS"]          # 40 outlines, up to 4 notes


def chants():
    return json.loads((RESULTS / "music_texts.json").read_text(encoding="utf-8"))["data"]


def pitch_sign(d):
    return ALPHA[max(0, min(len(ALPHA) - 1, d + 15))]


def step_sign(s, long_=False):
    s = max(-STEP_CAP, min(STEP_CAP, s))
    return ALPHA[s + STEP_CAP + (13 if long_ else 0)]


def outline_sign(neume):
    ds = []
    for (a, _), (b, _) in zip(neume, neume[1:]):
        ds.append("U" if b > a else "D" if b < a else "S")
    return ALPHA[OUTLINES.index("".join(ds[:3]))]


def encode(chant, enc):
    """A chant -> list of phrases, each a list of words (strings). Empty words are dropped."""
    phrases, words, prev = [], [], None
    for syl in chant["syllables"]:
        unit_words = []
        if enc in ("E1", "E2", "E3", "E6", "E7"):
            groups = [[note for neume in syl["neumes"] for note in neume]]
        else:
            groups = [list(neume) for neume in syl["neumes"]]
        for g in groups:
            w = []
            for d, long_ in g:
                if enc in ("E1", "E5"):
                    w.append(pitch_sign(d))
                elif enc in ("E2", "E4", "E7", "E3"):
                    if prev is not None:
                        w.append(step_sign(d - prev, long_ and enc == "E3"))
                prev = d
            if enc == "E6":
                w = [outline_sign(neume) for neume in syl["neumes"]]
            if w:
                unit_words.append("".join(w))
        words += unit_words
        if syl.get("bar_after") and words:
            phrases.append(words)
            words = []
    if words:
        phrases.append(words)
    return phrases


def samples(enc, size, n=3):
    """n samples of at least `size` words, carrying on through the shuffled chant order (no chant shared)."""
    out, cur, pos = [], [], 0
    base = "E2" if enc == "E7" else enc
    data = chants()
    while len(out) < n and pos < len(data):
        cur.append(encode(data[pos], base))
        pos += 1
        if sum(len(w) for ph in cur for w in ph) >= size:
            out.append(cur)
            cur = []
    return out


def book_shape(language):
    return c.shape_of(nr.paragraph_lines(nr.load_half("explore"), language))


def lay_out(sample, enc, shape):
    words = [w for chant in sample for ph in chant for w in ph]
    size = sum(map(sum, shape))
    if enc != "E7":
        return c.pour(words[:size], shape)
    phrases = [ph for chant in sample for ph in chant]
    pages, it, total = [], iter(phrases), 0
    for page_shape in shape:
        page = []
        for _ in page_shape:
            ph = next(it, None)
            if ph is None or total >= size:
                break
            page.append(ph)
            total += len(ph)
        if page:
            pages.append(page)
    return pages


def texts(language, encs=ENCODINGS):
    shape = book_shape(language)
    size = sum(map(sum, book_shape("B")))      # samples are cut to the B size; A uses the first part of each
    for enc in encs:
        for k, sample in enumerate(samples(enc, size), 1):
            yield enc, k, lay_out(sample, enc, shape)


def run_measures(language, enc):
    path = RESULTS / f"music_measures_{language}_{enc}_explore.csv"
    rows = []
    for e, k, text in texts(language, [enc]):
        t = m.from_words(text)
        row = {"pages": language, "name": f"music.{e}.{k}", "group": "music", "kind": e, "seed": k, "words": t.n,
               "signs": len(set("".join(c.flat(text)))),
               "mean signs per word": float(np.mean([len(w) for w in c.flat(text)]))}
        row.update(m.measure_all(t, seed=SEED + k))
        rows.append(row)
        print(language, row["name"], {x: round(row[x], 3) for x in m.NAMES}, flush=True)
        nr.save_rows(path, rows)


def run_local(language):
    import random
    import ciphers2_run as cr
    rng = random.Random(SEED)
    out = []
    for e, k, text in texts(language):
        got = cr.near_and_repeats(text, list, rng, shuffles=10)
        out.append({"pages": language, "name": f"music.{e}.{k}", "kind": e, **got})
        print(language, e, k, {x: round(v, 3) for x, v in got.items() if v is not None}, flush=True)
    (RESULTS / f"music_local_{language}_explore.json").write_text(json.dumps(out, indent=1) + "\n",
                                                                     encoding="utf-8", newline="\n")


# ---------- distances, planted checks, verdict ----------

def dist(row, ref, spread):
    gap = (np.array([row[k] for k in m.NAMES], float) - np.array([ref[k] for k in m.NAMES], float)) / spread
    gap = np.where(np.isnan(gap), nr.PENALTY, gap)
    return float(np.sqrt((gap ** 2).mean())), int((np.abs(gap) <= nr.NEAR).sum()), gap


def run_closest():
    old = nr.load_rows(RESULTS / "numbers_measures_explore.csv")
    music = []
    for lang in ("A", "B"):
        for enc in ENCODINGS:
            p = RESULTS / f"music_measures_{lang}_{enc}_explore.csv"
            music += nr.load_rows(p)
    out = {"half": "explore (first) only", "plan": "results/music_plan.json", "by language": {}, "planted": {}}
    verdict_dist = {}
    for lang in ("A", "B"):
        here = [r for r in old if r["pages"] == lang]
        book = next(r for r in here if r["group"] == "book")
        spread = np.nanstd(np.array([[r[k] for k in m.NAMES] for r in here
                                     if r["group"] in ("language", "cipher", "nonsense")]), axis=0)
        prose = [r for r in here if r["group"] == "language"]
        makers = [r for r in here if r["group"] == "nonsense"]
        mus = [r for r in music if r["pages"] == lang]
        rows = []
        for r in [book] + prose + makers + mus:
            d, h, gap = dist(r, book, spread)
            rows.append({"name": r["name"], "group": r["group"], "distance": d, "hits": h,
                         **{k: r[k] for k in m.NAMES}, "gaps": [round(float(g), 3) for g in gap]})
        by_enc = {}
        for enc in ENCODINGS:
            ds = [x["distance"] for x in rows if x["group"] == "music" and x["name"].split(".")[1] == enc]
            hs = [x["hits"] for x in rows if x["group"] == "music" and x["name"].split(".")[1] == enc]
            if ds:
                by_enc[enc] = {"median distance": float(np.median(ds)), "median hits": float(np.median(hs)),
                               "distances": ds}
        out["by language"][lang] = {"book": {k: book[k] for k in m.NAMES}, "spread": spread.tolist(),
                                    "rows": rows, "by encoding": by_enc}
        verdict_dist[lang] = {e: v["median distance"] for e, v in by_enc.items() if e != "E7"}

        # planted checks
        def nearest(ref, music_cands, other_cands):
            md = min(dist(r, ref, spread)[0] for r in music_cands)
            od = min(dist(r, ref, spread)[0] for r in other_cands)
            return md, od
        core = [r for r in mus if r["kind"] != "E7"]
        x1 = next(r for r in core if r["kind"] == "E2" and str(r["seed"]) in ("3", "3.0"))
        md, od = nearest(x1, [r for r in core if str(r["seed"]) not in ("3", "3.0")], prose + makers)
        p1 = md < od
        x2 = next(r for r in makers if r["name"] == "published_copy_sample")
        md2, od2 = nearest(x2, core, prose + [r for r in makers if r is not x2])
        p2 = not (md2 < od2)
        x3 = next(r for r in prose if r["name"] == "latin_1484_travel.plain")
        md3, od3 = nearest(x3, core, [r for r in prose if r is not x3])
        p3 = not (md3 < od3)
        out["planted"][lang] = {"P1 music as unknown": {"nearest music": md, "nearest other": od, "pass": p1},
                                "P2 copy sample as unknown": {"nearest music": md2, "nearest other": od2, "pass": p2},
                                "P3 Latin as unknown": {"nearest music": md3, "nearest other": od3, "pass": p3}}
    planted_ok = all(v["pass"] for lang in out["planted"].values() for v in lang.values())
    lead_encs = [e for e in verdict_dist["B"] if verdict_dist["A"].get(e, 9) < 1.95 and verdict_dist["B"][e] < 1.95]
    out["verdict"] = ("cannot tell" if not planted_ok else "a lead" if lead_encs else "nothing")
    out["encodings under 1.95 in A and B"] = lead_encs
    (RESULTS / "music_A.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    for lang in ("A", "B"):
        print(lang, {e: round(v, 2) for e, v in verdict_dist[lang].items()}, out["planted"][lang])
    print("verdict:", out["verdict"], lead_encs)


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "measures":
        run_measures(sys.argv[2], sys.argv[3])
    elif what == "local":
        run_local(sys.argv[2])
    elif what == "closest":
        run_closest()
