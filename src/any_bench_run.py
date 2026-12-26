"""Blind run of the mystery-text workflow on the benchmark texts, one verdict each.

    python -I -X utf8 src/any_bench_run.py t01 [t02 ...]       # writes results/any_bench_<t>.json
    python -I -X utf8 src/any_bench_run.py --collect           # gathers them into results/bench_verdicts.json

Reads ONLY data/benchmark/texts/tNN.txt (through any_loader, held-back part left out), the second-half shelf in
data/shelf2/, and the code. Never reads data/benchmark_key/ or src/bench_make.py.

Order (mystery-text-run-all): 0 intake (sign list, set aside 20%), 1-2 first look (any_first_look.first_look with
its shelf pointed at data/shelf2), 3 cipher checks (any_cipher_checks), 4 structure (any_structure), 5 kind of text
(any_kind). Stops at the first decisive verdict. Every pass mark is in MARK below or in the MARKS of the modules,
and was set from results/any_bench_calib_*.json (controls only) before any test verdict was read.
"""
import argparse
import json
import random as pyrandom
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import any_cipher_checks as cc  # noqa: E402
import any_first_look as afl  # noqa: E402
import any_kind as ak  # noqa: E402
import any_structure as st  # noqa: E402
from any_loader import load, set_aside, split_path  # noqa: E402
from loader import ROOT  # noqa: E402

TEXTS = ROOT / "data" / "benchmark" / "texts"
SIGNS = ROOT / "data" / "any" / "bench_signs.txt"
RESULTS = ROOT / "results"
SPLIT_SEED, SPLIT_SHARE = 11, 0.2
SEED = 20261226

# ---- pass marks, all fixed from the calibration files before the test texts were run ----
MARK = {
    # reading back (any solver): first-look marks plus two guards found necessary on controls
    "read_found": 0.50, "read_margin": 0.30,
    "read_types5": 0.38,       # real text 0.44-0.72; letter-chain gibberish 0.13-0.29; grammar 0.00-0.06
    "gibberish_types5": 0.30,  # below this, words that "read" are made-up words
    "pair_gain": 0.06,         # real running text >= 0.114; real words in random order <= 0.003; Markov <= 0.026
    "pair_gain_none": 0.03,
    # partial reading: a language seen but not read
    "partial_found": 0.25, "partial_margin": 0.20,
    # list (Latin only: the shelf has one catalogue)
    "list_cat_over_prose": 0.25, "list_function_max": 0.15,
    # spaces, shuffles, keys
    "gap_pred_words": 0.13,    # meaningful spaces >= 0.150; respaced/columnar/random <= 0.102 (in-word shuffle 0.10)
    "anagram_shuffled": 0.70,  # in-word shuffle 0.26-0.62; plain >= 0.94; respaced >= 0.87; columnar >= 0.83
    "language_ioc_flat": 1.40, # letters of a language: IoC x signs 1.59-1.97; flat-ish (keys, homophones) <= 1.2
    "period_ratio": 1.20,      # repeating key 1.58-1.98; everything else <= 1.007
    "columnar_gain": 0.15,     # columnar 0.33-0.81 bits; everything else <= 0.006
    "unspaced_vs_markov": 1.4, # no-spaces read: 6+ letter coverage >= 1.4 x a same-language Markov surrogate
    "unspaced_margin": 0.10,
    "alphabet_max": 32,
    "alphabet_min": 17,        # languages under one-for-one signs: 17-24 signs cover 99%; verbose 12-15        # signs covering 99%: up to this, an alphabet; above, several signs per letter
    # numbers
    # adding systems: monotone 0.90-0.94, doubled signs 0.40-0.58 (grammar up to 0.87 and 0.20; languages <= 0.70, 0.07)
    # place-value: in-word sign tie 0.02-0.07 bits (languages >= 0.44, copy-and-change 0.16), first-sign skew
    # 0.15-0.19 (random <= 0.002), once-only words 0.62-0.64 (random 0.93-0.97, grammar 0.10-0.15)
    "numbers_max_signs": 20, "numbers_monotone": 0.88, "numbers_double": 0.25, "numbers_inword_info": 0.10,
    "numbers_lead_js": 0.08, "numbers_hapax": 0.40, "numbers_hapax_max": 0.90,
    # no-message makers
    "copy_m10": 0.10,          # copy-and-change 0.36-0.40; everything else <= 0.034
    "indep_m2": 0.004, "indep_m3": 0.007,
    # mixed
    # two-part controls: split distance 0.22-0.54 bits, z 3.7-4.9 (z saturates with 16 pages); one text <= 0.017
    "mixed_z": 3.0, "mixed_js": 0.05,
    # random: second check, once-only words among different words (random 0.93-0.97; copy-and-change 0.70)
    "random_hapax": 0.85,
    "random_ioc_flat": 1.20,   # random controls 1.00; transpositions 1.59-1.97 (they fail the order test)
    # gibberish kind: made-up words with almost no real long words (grammar 0.00-0.06) vs letter chain (0.13-0.29)
    "grammar_types5": 0.08,
}


# ---------------- intake ----------------

def ensure_signs():
    if not SIGNS.exists():
        letters = "abcdefghijklmnopqrstuvwxyz"
        SIGNS.parent.mkdir(parents=True, exist_ok=True)
        SIGNS.write_text("\n".join([p + c for p in "qx" for c in letters]) + "\n", encoding="utf-8", newline="\n")
    return f"list:{SIGNS}"


def intake(t):
    path = TEXTS / f"{t}.txt"
    signs = ensure_signs()
    if not split_path(path).exists():
        set_aside(path, share=SPLIT_SHARE, seed=SPLIT_SEED)
    return path, signs


def as_lines(pages):
    return [[l.words for l in p.lines if l.kind[:1] == "P" and l.words] for p in pages]


# ---------------- extra cheap numbers (numbers check) ----------------

def double_share(words):
    pairs = [(a, b) for w in words for a, b in zip(w, w[1:])]
    return sum(a == b for a, b in pairs) / max(1, len(pairs))


def inword_info(words):
    return cc.mutual_info((a, b) for w in words for a, b in zip(w, w[1:]))


def markov_surrogate_cover6(L, nchars=6000, order=3, seed=1):
    rng = pyrandom.Random(seed)
    train = " ".join(L.words[:60000])
    table = defaultdict(Counter)
    for i in range(len(train) - order):
        table[train[i:i + order]][train[i + order]] += 1
    state, out = train[:order], []
    while len(out) < nchars * 1.3:
        nxt = table.get(state)
        if not nxt:
            state = train[:order]
            continue
        ch = rng.choices(list(nxt), list(nxt.values()))[0]
        out.append(ch)
        state = state[1:] + ch
    return cc.coverage("".join(out).replace(" ", "")[:nchars], L, long_from=6)[0]


# ---------------- reading checks ----------------

def judge_read(plain, L, found, null, rng):
    """The full 'reads back' rule on a decoded word list. Returns (status, numbers)."""
    t5 = cc.type_found(plain, L)
    pg = cc.pair_gain(plain, L, rng)[0]
    nums = {"found": found, "null found": null, "types5": t5, "pair gain": pg}
    if found >= MARK["read_found"] and found - null >= MARK["read_margin"]:
        if t5 < MARK["gibberish_types5"]:
            return "gibberish", nums
        if t5 >= MARK["read_types5"]:
            if pg >= MARK["pair_gain"]:
                return "reads", nums
            if pg < MARK["pair_gain_none"]:
                return "word salad", nums
        return "unclear", nums
    if found >= MARK["partial_found"] and found - null >= MARK["partial_margin"]:
        return ("gibberish" if t5 < MARK["gibberish_types5"] else "partial"), nums
    return "no", nums


def subst_all(words, rng, langs=cc.LANGS, **kw):
    out = {}
    for name in langs:
        L = cc.lang(name)
        r = cc.subst_test(words, L, rng, **kw)
        status, nums = judge_read(r["plain"], L, r["found"], r["null found"], rng)
        out[name] = {"status": status, **nums, "plain": r["plain"]}
        if name.startswith("latin"):
            C = cc.lang(cc.CATALOGUE)
            cf = cc.found_share(r["plain"], C.vocab)
            out[name]["catalogue found"] = cf
            out[name]["catalogue types5"] = cc.type_found(r["plain"], C)
            out[name]["catalogue pair gain"] = cc.pair_gain(r["plain"], C, rng)[0]
            out[name]["function share"] = sum(w in set(L.top) for w in r["plain"]) / max(1, len(r["plain"]))
    return out


def best_of(res, key="found"):
    return max(res, key=lambda k: res[k][key])


def strip(res):
    return {k: {kk: vv for kk, vv in v.items() if kk != "plain"} for k, v in res.items()}


def text200(words):
    return " ".join(words)[:200]


# ---------------- the decision ----------------

def decide(lines, rng, pre, page_names=None, allow_mixed=True):
    """Returns a dict with verdict, step, numbers, and everything measured."""
    rec = {"steps": []}
    words = cc.flat(lines)
    b = cc.basic(lines)
    rec["basic"] = b
    n99 = b["signs covering 99%"]

    def stop(verdict, step, drivers, conf, **extra):
        rec.update({"verdict": verdict, "stopped at": step, "drivers": drivers, "confidence": conf, **extra})
        return rec

    # ---- step 4 precondition: is it one text or several? (structure: page-to-page change) ----
    pc = st.page_change(lines)
    rec["page change"] = pc
    if allow_mixed and pc.get("z", 0) >= MARK["mixed_z"] and pc.get("best split JS (bits)", 0) >= MARK["mixed_js"]:
        k = pc["split after page"]
        a = decide(lines[:k], rng, pre, allow_mixed=False)
        bb = decide(lines[k:], rng, pre, allow_mixed=False)
        where = page_names[k - 1] if page_names else f"open page {k}"
        return stop("mixed", "4 structure (page change)",
                    {"split JS (bits)": pc["best split JS (bits)"], "split z": pc["z"], "changes after": where},
                    "medium", parts={"front": {kk: a.get(kk) for kk in ("verdict", "language", "method", "drivers",
                                                                         "confidence", "plain200")},
                                     "back": {kk: bb.get(kk) for kk in ("verdict", "language", "method", "drivers",
                                                                        "confidence", "plain200")}})

    # ---- steps 1-2: first look (frozen code, shelf pointed at data/shelf2) ----
    # (run by the caller for the whole explore half; here only its random verdict is used)
    gp = cc.gap_pred(lines)
    ar = cc.anagram_ratio(words)
    rec.update({"gap_pred": gp, "anagram_ratio": ar})
    nl = ak.number_like(words, n99)
    nl["double share"] = double_share(words)
    nl["in-word bigram info"] = inword_info(words)
    nl["hapax share"] = b["different words"] and sum(1 for c in Counter(words).values() if c == 1) / b["different words"]
    rec["numbers"] = nl
    multi = [w for w in words if len(w) >= 2]
    nl["first-sign skew"] = st._js(Counter(w[0] for w in multi), Counter(c for w in multi for c in w[1:]))
    numbers = n99 <= MARK["numbers_max_signs"] and MARK["numbers_hapax"] <= nl["hapax share"] <=         MARK["numbers_hapax_max"] and (
        (nl["monotone share"] >= MARK["numbers_monotone"] and nl["double share"] >= MARK["numbers_double"]) or
        (nl["in-word bigram info"] <= MARK["numbers_inword_info"] and nl["first-sign skew"] >= MARK["numbers_lead_js"]))
    rec["number-like"] = bool(numbers)
    # step 1 (random), as in the first look: order between neighbouring signs against the first look's mark
    excess, _ = afl.order_info(cc.by_line(lines), rng)
    rec["order information (bits)"] = excess
    rec["random mark"] = pre["random mark"]
    fl_random = excess < pre["random mark"]
    if numbers:
        return stop("numbers", "5 kind (numbers, moved before random: see BENCH-RUN.md)",
                    {"signs covering 99%": n99, "monotone share": nl["monotone share"],
                     "double share": nl["double share"], "zero-sign start ratio": nl["zero-sign start ratio"],
                     "in-word bigram info": nl["in-word bigram info"], "first-sign skew": nl["first-sign skew"]},
                    "medium", method="adding (signs in fixed order)" if nl["monotone share"] >= MARK["numbers_monotone"]
                    else "place-value (a sign that never starts a number)")
    # the skill's second check for "random": do words repeat? Random signs give almost only once-only words;
    # copy-and-change or word-list texts have low sign order but repeat words (control: copy-and-change 0.70)
    # and a third, added after controls showed transposed texts (letters moved, not changed) pass the order test:
    # random signs have near-flat counts (IoC x signs 1.00); moved letters keep a language's uneven counts (1.59+)
    rec["random second check (once-only share)"] = nl["hapax share"]
    flat_counts = b["ioc times flat"] <= MARK["random_ioc_flat"]
    if fl_random and nl["hapax share"] < MARK["random_hapax"]:
        rec["steps"].append("first look said random, but words repeat: not called random")
    if fl_random and not flat_counts:
        rec["steps"].append("first look said random, but sign counts are uneven like a language: not called random")
    if fl_random and nl["hapax share"] >= MARK["random_hapax"] and flat_counts:
        return stop("random", "1 first look (random) + second checks", {"order information (bits)": excess,
                    "mark": pre["random mark"], "ioc times flat": b["ioc times flat"],
                    "once-only share": nl["hapax share"]}, "high")

    # ---- step 2 again, with guards: simple substitution with spaces kept ----
    small = n99 <= 80
    sub = subst_all(words, rng) if small else {}
    rec["substitution"] = strip(sub)
    if sub:
        bl = best_of(sub)
        s = sub[bl]
        # Latin plant-catalogue vocabulary: a list
        if bl.startswith("latin") and s["catalogue found"] >= MARK["read_found"] and \
                s["catalogue found"] - s["null found"] >= MARK["read_margin"] and \
                s["catalogue types5"] >= MARK["read_types5"]:
            if s["catalogue found"] - s["found"] >= MARK["list_cat_over_prose"] and \
                    s["function share"] <= MARK["list_function_max"]:
                return stop("list", "2 first look (substitution read back) + 5 kind (list)",
                            {"catalogue words found": s["catalogue found"], "prose words found": s["found"],
                             "function-word share": s["function share"], "null found": s["null found"]},
                            "medium", language="latin", method="simple substitution, spaces kept",
                            plain200=text200(s["plain"]), plain_words=s["plain"])
        if s["status"] == "reads":
            return stop("solved-readable", "2 first look (substitution read back, with guards)",
                        {"found": s["found"], "null found": s["null found"], "types5": s["types5"],
                         "pair gain": s["pair gain"]},
                        "high", language=bl.split("_")[0],
                        method="simple substitution, spaces kept" if len(set("".join(words))) <= cc.lang(bl).m
                        else "several signs for some letters (homophonic), spaces kept",
                        plain200=text200(s["plain"]), plain_words=s["plain"])
        if s["status"] == "word salad":
            return stop("meaningless-procedure", "2 first look + 4 structure (word order)",
                        {"found": s["found"], "types5": s["types5"], "pair gain": s["pair gain"]}, "medium",
                        language=bl.split("_")[0], method="real words of the language in random order (word salad)",
                        plain200=text200(s["plain"]))

    # ---- step 3: cipher checks ----
    stream = cc.sign_stream(lines)
    ps = cc.period_scan(stream[:20000])
    gaps_stream = [ch for line in cc.by_line(lines) for w in line for ch in (list(w) + ["_"])]
    ps_gap = cc.period_scan([c for c in gaps_stream][:24000])
    col = cc.columnar_scan(lines)
    rec.update({"period": {k: v for k, v in ps.items() if k != "ratios"}, "period ratios": ps["ratios"],
                "period (spaces counted)": {k: v for k, v in ps_gap.items() if k != "ratios"},
                "columnar": {k: v for k, v in col.items() if k != "gains"}})
    lang_like = b["ioc times flat"] >= MARK["language_ioc_flat"] and n99 <= MARK["alphabet_max"]
    spaces_words = gp >= MARK["gap_pred_words"]

    # 3a repeating key
    if ps["best ratio"] >= MARK["period_ratio"] or ps_gap["best ratio"] >= MARK["period_ratio"]:
        use_gap = ps["best ratio"] < MARK["period_ratio"]
        period = (ps_gap if use_gap else ps)["period"]
        tries = {}
        for name in cc.LANGS:
            L = cc.lang(name)
            if len(set(stream)) > len(L.alpha):
                continue
            w, per = cc.vigenere_solve(lines, period, L, rng, spaces_count=use_gap)
            tries[name] = {"found": cc.found_share(w, L.vocab), "score": per, "plain": w}
        guess = cc.lang_guess(words, spaces_words, cc.column_profile(lines, period))
        rec["vigenere"] = {k: {kk: vv for kk, vv in v.items() if kk != "plain"} for k, v in tries.items()}
        rec["vigenere language guess"] = guess
        if tries:
            bl = best_of(tries)
            L = cc.lang(bl)
            sh = [list(line) for page in lines for line in page]
            flatw = cc.shuffled_signs(words, rng)
            it = iter(flatw)
            null_lines = [[[next(it) for _ in line] for line in page] for page in lines]
            nw, _ = cc.vigenere_solve(null_lines, period, L, rng, spaces_count=use_gap)
            null = cc.found_share(nw or [], L.vocab)
            status, nums = judge_read(tries[bl]["plain"], L, tries[bl]["found"], null, rng)
            rec["vigenere best"] = {"language": bl, "status": status, **nums}
            if status == "reads":
                return stop("solved-readable", "3 cipher checks (repeating key, solved)",
                            {"period": period, "period IoC ratio": max(ps["best ratio"], ps_gap["best ratio"]),
                             "found": nums["found"], "null found": null, "types5": nums["types5"]},
                            "high", language=bl.split("_")[0],
                            method=f"repeating-key shift (Vigenere), period {period}" +
                            (" (key runs over spaces too)" if use_gap else ""),
                            plain200=text200(tries[bl]["plain"]), plain_words=tries[bl]["plain"])
        return stop("language-under-cipher-identified-not-solved", "3 cipher checks (repeating key, not solved)",
                    {"period": period, "period IoC ratio": max(ps["best ratio"], ps_gap["best ratio"]),
                     "language distance gap": guess["gap to second"]},
                    "low", language=guess["best"].split("_")[0], method=f"repeating key, period {period}")

    # 3b letters shuffled inside words
    if ar < MARK["anagram_shuffled"] and lang_like:
        res = {}
        for name in cc.LANGS:
            r = cc.anagram_test(words, cc.lang(name), rng, restarts=1, steps=2000, max_words=2000)
            res[name] = r
        bl = best_of(res)
        r = res[bl]
        rec["anagram"] = {k: {"found": v["found"], "null found": v["null found"]} for k, v in res.items()}
        if r["found"] >= MARK["read_found"] and r["found"] - r["null found"] >= MARK["read_margin"]:
            return stop("solved-readable", "3 cipher checks (letters shuffled inside words, unscrambled)",
                        {"anagram ratio": ar, "sorted words found": r["found"], "null found": r["null found"]},
                        "medium", language=bl.split("_")[0],
                        method="letters shuffled inside each word, then signs for letters",
                        plain200=text200(r["plain"]), plain_words=r["plain"])
        g = cc.lang_guess(words, True)
        return stop("language-under-cipher-identified-not-solved", "3 cipher checks (in-word shuffle, not solved)",
                    {"anagram ratio": ar, "ioc times flat": b["ioc times flat"], "best sorted found": r["found"]},
                    "low", language=g["best"].split("_")[0], method="letters shuffled inside words (suspected)")

    # 3c spaces that are not word breaks: columnar transposition, or spaces moved
    if not spaces_words and lang_like:
        work_lines, how = lines, "spaces removed and put back at random"
        if col["best gain"] >= MARK["columnar_gain"]:
            work_lines = cc.apply_columnar(lines, col["best"])
            how = f"letters of each line written in rows and read by columns ({col['best']})"
        st_ = cc.sign_stream(work_lines)
        res = {}
        for name in cc.LANGS:
            L = cc.lang(name)
            r = cc.unspaced_test(st_, L, rng, restarts=3, steps=3000, max_signs=12000)
            sur = markov_surrogate_cover6(L)
            res[name] = {"cover6": r["cover6"], "null cover6": r["null cover6"], "markov surrogate cover6": sur,
                         "split": r["split"]}
        bl = max(res, key=lambda k: res[k]["cover6"] / max(1e-9, res[k]["markov surrogate cover6"]))
        r = res[bl]
        rec["unspaced"] = {k: {kk: vv for kk, vv in v.items() if kk != "split"} for k, v in res.items()}
        if r["cover6"] >= MARK["unspaced_vs_markov"] * r["markov surrogate cover6"] and \
                r["cover6"] - r["null cover6"] >= MARK["unspaced_margin"]:
            return stop("solved-readable", "3 cipher checks (" + ("columnar" if work_lines is not lines else
                                                                    "spaces not word breaks") + ", solved)",
                        {"gap_pred": gp, "columnar gain": col["best gain"], "cover6": r["cover6"],
                         "markov surrogate cover6": r["markov surrogate cover6"], "null cover6": r["null cover6"]},
                        "medium", language=bl.split("_")[0], method=how + ", then signs for letters",
                        plain200=text200(r["split"]), plain_words=r["split"],
                        columnar_best=col["best"] if work_lines is not lines else None)
        g = cc.lang_guess(cc.flat(work_lines), False)
        if col["best gain"] >= MARK["columnar_gain"]:
            return stop("language-under-cipher-identified-not-solved", "3 cipher checks (columnar, not solved)",
                        {"columnar gain": col["best gain"], "gap_pred": gp, "best cover6": r["cover6"]},
                        "low", language=g["best"].split("_")[0], method=how)
        # spaces not word breaks, letters like an alphabet of a language (IoC, 17+ signs), not read: name the
        # nearest language by its sorted letter profile (right on 10 of 10 no-spaces controls), low confidence
        if n99 >= MARK["alphabet_min"] and not fl_random:     # sign order present (respaced, not shuffled)
            return stop("language-under-cipher-identified-not-solved", "3 cipher checks (spaces not word breaks)",
                        {"gap_pred": gp, "ioc times flat": b["ioc times flat"], "best cover6": r["cover6"],
                         "language distance gap": g["gap to second"]},
                        "low", language=g["best"].split("_")[0], method=how + " (not read)")

    # 3d several signs per letter (homophonic, nomenclator) with word spaces
    if n99 > MARK["alphabet_max"] and n99 <= 80 and spaces_words:
        res = subst_all(words, rng, restarts=6, steps=12000)
        rec["extended substitution"] = strip(res)
        bl = best_of(res)
        s = res[bl]
        if s["status"] == "reads":
            return stop("solved-readable", "3 cipher checks (several signs per letter, solved)",
                        {"signs covering 99%": n99, "found": s["found"], "null found": s["null found"],
                         "types5": s["types5"], "pair gain": s["pair gain"]},
                        "medium", language=bl.split("_")[0], method="several signs for some letters (homophonic)",
                        plain200=text200(s["plain"]), plain_words=s["plain"])
        if s["status"] in ("partial", "unclear", "gibberish") and s["found"] >= MARK["partial_found"] and \
                s["found"] - s["null found"] >= MARK["partial_margin"]:
            return stop("language-under-cipher-identified-not-solved", "3 cipher checks (several signs per letter)",
                        {"signs covering 99%": n99, "found": s["found"], "null found": s["null found"],
                         "types5": s["types5"]},
                        "low", language=bl.split("_")[0],
                        method="several signs per letter or code signs for words (homophonic or nomenclator)",
                        plain200=text200(s["plain"]))

    # ---- step 4: structure ----
    fz = st.frozen(lines, n=5)
    rec["frozen"] = fz
    rec["rigidity"] = st.rigidity(lines)
    rec["line edges"] = st.line_edges(lines)
    if fz["M10"] >= MARK["copy_m10"]:
        return stop("meaningless-procedure", "4 structure (near copies)",
                    {"M10 near copies": fz["M10"], "M2 word tie": fz["M2"], "M8 once-only words": fz["M8"]},
                    "medium", method="copy-and-change (each word a changed copy of a recent word)")
    # gibberish from the substitution solver: made-up words that look like a language letter by letter
    if sub:
        bl = best_of(sub)
        s = sub[bl]
        if s["status"] == "gibberish" and s["pair gain"] < MARK["pair_gain_none"]:
            chain = s["types5"] >= MARK["grammar_types5"]
            return stop("meaningless-procedure", "4 structure + 2 solver (made-up words)",
                        {"found": s["found"], "null found": s["null found"], "types5": s["types5"],
                         "pair gain": s["pair gain"]},
                        "medium", language=bl.split("_")[0] if chain else None,
                        method="letter-by-letter gibberish trained on a language (letter chain)" if chain
                        else "word-building rule with no memory (short real-looking words only)")
    if abs(fz["M2"]) <= MARK["indep_m2"] and abs(fz["M3"]) <= MARK["indep_m3"] and spaces_words and \
            rec["rigidity"] >= 0.15:
        return stop("meaningless-procedure", "4 structure (independent neighbours, rigid word shapes)",
                    {"M2 word tie": fz["M2"], "M3 sign tie": fz["M3"], "rigidity": rec["rigidity"]},
                    "low", method="word-building grammar with no memory")
    return stop("cannot-tell", "4 structure (no decisive habit)",
                {"signs covering 99%": n99, "ioc times flat": b["ioc times flat"], "gap_pred": gp,
                 "M3": fz["M3"], "M10": fz["M10"]}, "low")


# ---------------- one text ----------------

def run_text(t):
    t0 = time.time()
    rng = np.random.default_rng(SEED)
    path, signs = intake(t)
    pages = load(path, "explore", signs=signs)
    lines = as_lines(pages)
    names = [p.name for p in pages if any(l.kind[:1] == "P" and l.words for l in p.lines)]
    # steps 1-2: the frozen first look, shelf = second halves
    afl.COMPARE = cc.SHELF2
    afl.SHELF = list(cc.LANGS)
    fl = afl.first_look(pages, t, do_measures=False, decode=pages.decode)
    for row in fl["checks"]:
        row.pop("best key", None)
    rec_first = {"verdict": fl["verdict"], "stop": fl["stop"], "why": fl.get("why"), "checks": fl["checks"],
                 "pointers": fl.get("pointers")}
    rnd = fl["checks"][0]
    pre = {"random mark": rnd["mark"]}
    res = decide(lines, rng, pre, names)
    res["first look"] = rec_first
    res["file"] = f"{t}.txt"
    res["explore pages"] = len(lines)
    res["explore words"] = len(cc.flat(lines))
    # confirm a reading once on the check half (another seed): the skill's "check it a second way"
    if res["verdict"] in ("solved-readable", "list") and res.get("language"):
        res["check half"] = confirm(path, signs, res)
    res["seconds"] = round(time.time() - t0, 1)
    res.pop("plain_words", None)
    out = RESULTS / f"any_bench_{t}.json"
    out.write_text(json.dumps(res, indent=1, ensure_ascii=False, default=float), encoding="utf-8", newline="\n")
    return res


def confirm(path, signs, res):
    pages = load(path, "check", reason="confirming a reading claimed on the explore half (blind benchmark run)",
                 signs=signs)
    lines = as_lines(pages)
    words = cc.flat(lines)
    rng = np.random.default_rng(SEED + 1)
    lang_name = next(n for n in cc.LANGS if n.startswith(res["language"]))
    L = cc.lang(lang_name)
    m = res.get("method", "")
    if m.startswith("simple substitution"):
        r = cc.subst_test(words, L, rng)
        vocab = cc.lang(cc.CATALOGUE).vocab if res["verdict"] == "list" else L.vocab
        return {"found": cc.found_share(r["plain"], vocab), "null found": r["null found"]}
    if m.startswith("several signs"):
        r = cc.subst_test(words, L, rng, restarts=6, steps=12000)
        return {"found": r["found"], "null found": r["null found"]}
    if m.startswith("repeating"):
        period = res["drivers"]["period"]
        w, _ = cc.vigenere_solve(lines, period, L, rng, spaces_count="spaces too" in m)
        return {"found": cc.found_share(w, L.vocab)}
    if m.startswith("letters shuffled"):
        r = cc.anagram_test(words, L, rng, restarts=1, steps=2000, max_words=2000)
        return {"found": r["found"], "null found": r["null found"]}
    work = lines
    if res.get("columnar_best"):
        work = cc.apply_columnar(lines, res["columnar_best"])
    r = cc.unspaced_test(cc.sign_stream(work), L, rng, restarts=3, steps=3000, max_signs=12000)
    return {"cover6": r["cover6"], "null cover6": r["null cover6"]}


def collect():
    rows = []
    for i in range(1, 25):
        t = f"t{i:02d}"
        p = RESULTS / f"any_bench_{t}.json"
        if not p.exists():
            continue
        r = json.loads(p.read_text(encoding="utf-8"))
        row = {"file": r["file"], "verdict": r["verdict"], "language": r.get("language"),
               "method": r.get("method"), "confidence": r["confidence"], "stopped at": r["stopped at"],
               "drivers": r["drivers"], "seconds": r["seconds"]}
        if r["verdict"] == "solved-readable" or r.get("plain200"):
            row["plain200"] = r.get("plain200")
        if r["verdict"] == "mixed":
            row["parts"] = r["parts"]
        if "check half" in r:
            row["check half"] = r["check half"]
        rows.append(row)
    out = RESULTS / "bench_verdicts.json"
    out.write_text(json.dumps(rows, indent=1, ensure_ascii=False, default=float), encoding="utf-8", newline="\n")
    print("written", out, len(rows))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("texts", nargs="*")
    ap.add_argument("--collect", action="store_true")
    a = ap.parse_args()
    if a.collect:
        collect()
        return
    for t in a.texts:
        r = run_text(t)
        print(t, r["verdict"], r.get("language"), r.get("method"), r["confidence"], r["stopped at"],
              json.dumps(r["drivers"], default=float), r["seconds"], "s", flush=True)


if __name__ == "__main__":
    main()
