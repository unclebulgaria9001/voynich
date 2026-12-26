"""Calibrate the blind benchmark checks on controls of known kind (never on the test texts).

    python -I src/any_bench_calibrate.py cheap  [--seeds 2]
    python -I src/any_bench_calibrate.py solve  --kinds plain_sub,salad [--langs latin_1484_travel,...]
    python -I src/any_bench_calibrate.py vig    [--seeds 1]
    python -I src/any_bench_calibrate.py unspaced|anagram|columnar|homophonic

Each part writes results/any_bench_calib_<part>[_<kinds>].json. The pass marks in any_cipher_checks.MARKS,
any_structure.MARKS, any_kind.MARKS and any_bench_run.py were chosen from these files, before any verdict on a test
text was looked at. Fixed seeds throughout.
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import any_bench_controls as bc  # noqa: E402
import any_cipher_checks as cc  # noqa: E402
import any_kind as ak  # noqa: E402
import any_structure as st  # noqa: E402
from loader import ROOT  # noqa: E402

RESULTS = ROOT / "results"
SEED = 20261226


def cheap_stats(pages, frozen=True):
    words = cc.flat(pages)
    b = cc.basic(pages)
    ps = cc.period_scan(cc.sign_stream(pages)[:20000])
    col = cc.columnar_scan(pages)
    out = {"basic": b, "gap_pred": cc.gap_pred(pages), "anagram_ratio": cc.anagram_ratio(words),
           "period best ratio": ps["best ratio"], "period": ps["period"],
           "columnar best": col["best"], "columnar gain": col["best gain"], "base bigram info": col["base bigram info"],
           "rigidity": st.rigidity(pages), "numbers": ak.number_like(words, b["signs covering 99%"]),
           "page change": st.page_change(pages, shuffles=20),
           "lang guess": cc.lang_guess(words)["best"],
           "lang guess (no word lengths)": cc.lang_guess(words, spaces_meaningful=False)["best"]}
    if frozen:
        out["frozen"] = st.frozen(pages, n=3)
    return out


def part_cheap(seeds):
    rows = []
    for kind in bc.LANG_KINDS:
        for lang in cc.LANGS:
            for s in range(seeds):
                t0 = time.time()
                pages, info = bc.make(kind, lang, SEED + s)
                rows.append({"kind": kind, "lang": lang, "seed": s, "info": info, **cheap_stats(pages),
                             "seconds": round(time.time() - t0, 1)})
                print(kind, lang, s, rows[-1]["seconds"], flush=True)
    for kind in bc.FREE_KINDS:
        for s in range(seeds * 2):
            pages, info = bc.make(kind, None, SEED + s)
            rows.append({"kind": kind, "lang": None, "seed": s, "info": info, **cheap_stats(pages)})
            print(kind, s, flush=True)
    return rows


def solve_row(pages, langs, rng):
    words = cc.flat(pages)
    res = {}
    for name in langs:
        r = cc.subst_test(words, cc.lang(name), rng)
        L = cc.lang(name)
        res[name] = {k: r[k] for k in ("found", "null found", "score", "null score")}
        res[name]["types5"] = cc.type_found(r["plain"], L)
        res[name]["pair gain"] = cc.pair_gain(r["plain"], L, rng)[0]
        if name.startswith("latin"):
            C = cc.lang(cc.CATALOGUE)
            res[name]["catalogue found"] = cc.found_share(r["plain"], C.vocab)
            res[name]["catalogue types5"] = cc.type_found(r["plain"], C)
        res[name]["sample"] = " ".join(r["plain"][:20])
    best = max(res, key=lambda k: res[k]["found"])
    return {"best": best, "best found": res[best]["found"], "best null": res[best]["null found"], "all": res}


def part_solve(kinds, langs):
    rng = np.random.default_rng(SEED)
    rows = []
    for kind in kinds:
        if kind in bc.FREE_KINDS:
            for s in range(2):
                pages, _ = bc.make(kind, None, SEED + s)
                t0 = time.time()
                rows.append({"kind": kind, "lang": None, "seed": s, **solve_row(pages, cc.LANGS, rng),
                             "seconds": round(time.time() - t0, 1)})
                b = rows[-1]["all"][rows[-1]["best"]]
                print(kind, s, rows[-1]["best"], round(rows[-1]["best found"], 3), round(rows[-1]["best null"], 3),
                      round(b["types5"], 3), round(b["pair gain"], 3), b.get("catalogue found"),
                      rows[-1]["seconds"], flush=True)
        else:
            for lang in langs:
                pages, _ = bc.make(kind, lang, SEED)
                t0 = time.time()
                rows.append({"kind": kind, "lang": lang, "seed": 0, **solve_row(pages, cc.LANGS, rng),
                             "seconds": round(time.time() - t0, 1)})
                b = rows[-1]["all"][rows[-1]["best"]]
                print(kind, lang, rows[-1]["best"], round(rows[-1]["best found"], 3),
                      round(rows[-1]["best null"], 3), round(b["types5"], 3), round(b["pair gain"], 3),
                      rows[-1]["seconds"], flush=True)
    return rows


def part_vig(seeds, langs):
    rng = np.random.default_rng(SEED)
    rows = []
    for lang in langs:
        for s in range(seeds):
            pages, info = bc.make("vigenere", lang, SEED + s)
            ps = cc.period_scan(cc.sign_stream(pages)[:20000])
            t0 = time.time()
            words, per = cc.vigenere_solve(pages, ps["period"], cc.lang(lang), rng)
            f = cc.found_share(words, cc.lang(lang).vocab) if words else None
            rows.append({"lang": lang, "seed": s, "true period": info["period"], "found period": ps["period"],
                         "ratio": ps["best ratio"], "found": f, "sample": " ".join((words or [])[:20]),
                         "seconds": round(time.time() - t0, 1)})
            print(rows[-1], flush=True)
    return rows


def part_unspaced(langs):
    rng = np.random.default_rng(SEED)
    rows = []
    for kind in ["respaced", "plain_sub", "markov", "verbose_rs", "random"]:
        for lang in (langs if kind != "random" else [None]):
            pages, _ = bc.make(kind, lang, SEED)
            stream = cc.sign_stream(pages)
            res = {}
            t0 = time.time()
            for name in cc.LANGS:
                r = cc.unspaced_test(stream, cc.lang(name), rng, restarts=3, steps=3000, max_signs=12000)
                res[name] = {"cover": r["cover"], "null cover": r["null cover"], "cover6": r["cover6"],
                             "null cover6": r["null cover6"], "sample": " ".join(r["split"][:25])}
            best = max(res, key=lambda k: res[k]["cover6"])
            rows.append({"kind": kind, "lang": lang, "best": best, "cover": res[best]["cover"],
                         "null": res[best]["null cover"], "cover6": res[best]["cover6"],
                         "null6": res[best]["null cover6"], "all": res, "seconds": round(time.time() - t0, 1)})
            print(kind, lang, best, round(res[best]["cover6"], 3), round(res[best]["null cover6"], 3),
                  rows[-1]["seconds"], flush=True)
    return rows


def part_anagram(langs):
    rng = np.random.default_rng(SEED)
    rows = []
    for kind in ["inword", "markov", "random"]:
        for lang in (langs if kind != "random" else [None]):
            pages, _ = bc.make(kind, lang, SEED)
            words = cc.flat(pages)
            res = {}
            t0 = time.time()
            for name in (cc.LANGS if kind != "inword" else [lang, cc.LANGS[(cc.LANGS.index(lang) + 1) % 5]]):
                r = cc.anagram_test(words, cc.lang(name), rng, restarts=1, steps=2000, max_words=2000)
                res[name] = {"found": r["found"], "null found": r["null found"], "sample": " ".join(r["plain"][:20])}
            best = max(res, key=lambda k: res[k]["found"])
            rows.append({"kind": kind, "lang": lang, "best": best, "found": res[best]["found"],
                         "null": res[best]["null found"], "all": res, "seconds": round(time.time() - t0, 1)})
            print(kind, lang, best, round(res[best]["found"], 3), round(res[best]["null found"], 3),
                  rows[-1]["seconds"], flush=True)
    return rows


def part_columnar(langs):
    rows = []
    for lang in langs:
        for s in range(2):
            pages, info = bc.make("columnar", lang, SEED + s)
            c = cc.columnar_scan(pages)
            rows.append({"lang": lang, "seed": s, "true width": info["width"], "best": c["best"],
                         "gain": c["best gain"], "base": c["base bigram info"]})
            print(rows[-1], flush=True)
    return rows


def part_extra():
    """Number checks (doubled signs, in-word sign tie, once-only words) on every kind, and mixed texts."""
    import any_bench_run as br
    rows = []
    for kind in bc.LANG_KINDS + bc.FREE_KINDS:
        for lang in (cc.LANGS if kind in bc.LANG_KINDS else [None, None]):
            seed = SEED + (len(rows) % 2 if lang is None else 0)
            pages, _ = bc.make(kind, lang, seed)
            words = cc.flat(pages)
            from collections import Counter
            c = Counter(words)
            rows.append({"kind": kind, "lang": lang, "double share": br.double_share(words),
                         "in-word bigram info": br.inword_info(words),
                         "hapax share": sum(1 for v in c.values() if v == 1) / len(c),
                         "signs99": cc.basic(pages)["signs covering 99%"],
                         "monotone": ak.monotone_share(words[:6000]), "zero": ak.zero_sign(words)})
    mixed = []
    pairs = [("plain_sub", "latin_1484_travel", "grammar", None), ("plain_sub", "latin_1484_travel", "random", None),
             ("plain_sub", "italian_1350s_chronicle", "markov", "italian_1350s_chronicle"),
             ("plain_sub", "german_1464_building", "plain_sub", "finnish_1849_verse"),
             ("vigenere", "latin_1484_travel", "plain_sub", "latin_1484_travel"),
             ("homophonic", "hebrew_1204_philosophy", "copy_change", None)]
    for k1, l1, k2, l2 in pairs:
        a, _ = bc.make(k1, l1, SEED)
        b, _ = bc.make(k2, l2, SEED + 7)
        # different sign labels in the two parts unless relabelled together: put both through one random relabel
        both = bc.relabel(a[:8] + b[:8], SEED + 9)
        pc = st.page_change(both, shuffles=40)
        mixed.append({"front": f"{k1} {l1}", "back": f"{k2} {l2}", **pc})
    for kind, lang in [("plain_sub", l) for l in cc.LANGS] + [("nomenclator", l) for l in cc.LANGS]:
        a, _ = bc.make(kind, lang, SEED + 3)
        mixed.append({"front": f"{kind} {lang} (one text)", "back": "-", **st.page_change(a, shuffles=40)})
    for r in rows:
        print(r["kind"], r["lang"], {k: round(v, 3) for k, v in r.items() if isinstance(v, float)}, r["signs99"])
    for r in mixed:
        print(r["front"], "|", r["back"], round(r.get("z", 0), 2), round(r.get("best split JS (bits)", 0), 4))
    return {"numbers": rows, "mixed": mixed}


def random_mark(size=4000):
    import any_first_look as afl
    rng = np.random.default_rng(SEED)
    ex = []
    for name in cc.LANGS:
        cut = cc.lang(name).words[:size]
        ex.append(afl.order_info([cut[i:i + 10] for i in range(0, len(cut), 10)], rng)[0])
    return afl.RANDOM_SHARE * min(ex)


def part_decide(kinds, langs):
    """The whole decision chain of any_bench_run.decide on one control per kind (and language)."""
    import any_bench_run as br
    rng = np.random.default_rng(SEED)
    pre = {"random mark": random_mark()}
    rows = []
    for kind in kinds:
        if kind.startswith("mixed"):
            a, _ = bc.make("plain_sub", "italian_1350s_chronicle", SEED + 21)
            b, _ = bc.make("grammar", None, SEED + 22)
            todo = [(kind, None, bc.relabel(a[:8] + b[:8], SEED + 23))]
        elif kind in bc.FREE_KINDS:
            todo = [(kind, None, bc.make(kind, None, SEED + 20)[0])]
        else:
            todo = [(kind, lang, bc.make(kind, lang, SEED + 20)[0]) for lang in langs]
        for k, lang, pages in todo:
            t0 = time.time()
            r = br.decide(pages, rng, pre)
            rows.append({"kind": k, "lang": lang, "verdict": r["verdict"], "language": r.get("language"),
                         "method": r.get("method"), "confidence": r["confidence"], "stopped at": r["stopped at"],
                         "drivers": r["drivers"], "plain200": (r.get("plain200") or "")[:80],
                         "seconds": round(time.time() - t0, 1)})
            print(json.dumps(rows[-1], ensure_ascii=False, default=float), flush=True)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("part")
    ap.add_argument("--seeds", type=int, default=2)
    ap.add_argument("--kinds", default="")
    ap.add_argument("--langs", default=",".join(cc.LANGS))
    a = ap.parse_args()
    langs = a.langs.split(",")
    t0 = time.time()
    if a.part == "cheap":
        rows = part_cheap(a.seeds)
    elif a.part == "solve":
        rows = part_solve(a.kinds.split(","), langs)
    elif a.part == "vig":
        rows = part_vig(a.seeds, langs)
    elif a.part == "unspaced":
        rows = part_unspaced(langs)
    elif a.part == "anagram":
        rows = part_anagram(langs)
    elif a.part == "decide":
        rows = part_decide(a.kinds.split(","), langs)
    elif a.part == "extra":
        rows = part_extra()
    elif a.part == "columnar":
        rows = part_columnar(langs)
    else:
        raise SystemExit("unknown part")
    tag = a.part + (("_" + a.kinds.replace(",", "_")) if a.kinds else "") + \
        (("_" + "_".join(x.split("_")[0] for x in langs)) if a.langs != ",".join(cc.LANGS) else "")
    path = RESULTS / f"any_bench_calib_{tag}.json"
    path.write_text(json.dumps({"seed": SEED, "rows": rows, "seconds": round(time.time() - t0, 1)}, indent=1,
                               ensure_ascii=False), encoding="utf-8", newline="\n")
    print("written", path, round(time.time() - t0, 1), "s")


if __name__ == "__main__":
    main()
