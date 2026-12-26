"""One entry point: a text file in, one verdict out (second version of the mystery-text workflow; SKILLS-FIX.md).

    python -I -X utf8 src/any2_run.py <text file> [--out results/any2_<name>.json] [--signs list:<file>]

Verdict vocabulary (the benchmark's): solved-readable, language-under-cipher-not-solved-but-identified, list,
numbers, meaningless-procedure, random, mixed, cannot-tell. Each verdict comes with a confidence (high, medium, low)
and the numbers that decided it.

Data rules: decisions use the "explore" pages only (40% of the pages, chosen from page numbers before any word is
read; 20% are held back and never read here, 40% are the check half). A reading is confirmed on the check half by
applying the SAME key (no new solve). The first 200 letters of a reading are given from the START of the file
(item 8), whatever part the decision used. Language models come from data/shelf3 only (any2_shelf.py).

Every pass mark is in MARK below. They were set from controls made by any2_controls.py (new seeds) and, where noted,
from the OLD benchmark (data/benchmark, now public training material). Marks changed after seeing an old-benchmark
result are listed in CHANGED_AFTER_OLD_RESULTS.
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import any2_checks as ac  # noqa: E402
import any_cipher_checks as cc  # noqa: E402
from any2_lang import LANGS, flat, lang, load_text, split_pages  # noqa: E402
from loader import ROOT  # noqa: E402

SEED = 20261227

# ============================ every pass mark (constants block) ============================
MARK = {
    # random (item 6): all four must hold
    "random_order": 0.05,          # order excess, bits
    "random_ioc_flat": 1.20,       # IoC x signs; random ~1.0, any language's letters >= 1.4
    "random_hapax": 0.85,          # share of different words seen once
    "random_anagram_min": 0.85,    # sorted-letter twins: in-word shuffles fall well below
    # reading (item 6)
    "read_found": 0.45, "read_margin": 0.30,
    "read_types5": 0.30,           # different 5+ letter words found
    "types5_over_markov": 0.06,    # ... and above the same language's letter chain by this
    "gibberish_types5_margin": 0.05,
    "gibberish_long_repeat": 0.22, # share of 7+ sign word types seen twice or more: letter chains fall below
    "pair_gain": 0.09, "pair_gain_none": 0.03,   # real prose 0.11-0.30 (Finnish verse 0.04-0.06); letter chains up to 0.083
    "partial_found": 0.25, "partial_margin": 0.15,
    "gap_pred_words": 0.13,        # spaces are word breaks
    "max_solver_signs": 80,
    # list without a catalogue
    "list_function_max": 0.08, "list_abbrev_min": 0.06, "list_found_min": 0.15, "list_margin": 0.15,
    "list_long_repeat": 0.20,
    "natural_long_repeat": 0.25,   # decoded 7+ letter types seen twice: real German under a foreign word list 0.31-0.32;
                                   # letter chains 0.00-0.15 (one Italian order-4 chain 0.11)
    "natural_word_tie": 0.20,      # word identity tie above a shuffle: real 0.5-0.6 (German); chains <= 0.17
    "salad_word_tie": 0.10,
    # code book (item 1)
    "code_isolation": 0.85, "code_share_min": 0.08, "code_types_max": 300, "code_len_max": 5.0,
    "code_read_found": 0.20,
    # repeating key (item 3)
    "period_ratio": 1.25, "period_steady": 0.6, "kasiski_ratio": 1.5, "column_lang_ioc": 1.35,
    # in-word shuffle
    "anagram_shuffled": 0.70, "language_ioc_flat": 1.40, "anagram_found": 0.50, "anagram_margin": 0.30,
    # spaces not word breaks
    "columnar_gain": 0.15, "unspaced_vs_markov": 1.4, "unspaced_margin": 0.10,
    "alphabet_min": 17, "alphabet_max": 32,
    "transposed_order": 0.05,      # letters of a language with no sign order: moved, not changed
    # verbose (item 2)
    "verbose_alpha": 20.0, "verbose_max_signs": 24, "verbose_extra_classes": 2, "verbose_multi_share": 0.30, "verbose_dl_gain": 0.03,
    # numbers
    "numbers_max_signs": 26, "numbers_monotone": 0.88, "numbers_double": 0.25, "numbers_monotone_accounts": 0.85, "numbers_double_accounts": 0.10, "numbers_inword_info": 0.10,
    "numbers_lead_js": 0.08, "numbers_hapax": 0.15, "numbers_hapax_max": 0.92,
    # meaningless (item 4): only from these, never from word order alone
    "copy_near": 0.08,             # near copies above a shuffle
    "grammar_m2": 0.004,           # neighbouring words independent ...
    "grammar_rigid": 0.12,         # ... and sign places in the word fixed
    # mixed (item 5)
    "mixed_p": 0.01, "mixed_z": 6.0, "mixed_near_copy_shift": 0.08, "mixed_found_shift": 0.15, "mixed_confirm_t": 2.5,
}
CHANGED_AFTER_OLD_RESULTS = []      # (mark, old value, new value, the old-set result that prompted it)


# ============================ helpers ============================

def text200(words):
    out, n = [], 0
    for w in words:
        out.append(w)
        n += len(w)
        if n >= 200:
            break
    s = " ".join(out)
    return s


def first_words(full_lines, n=400):
    return flat(full_lines)[:n]


def first_stream(full_lines, n=900):
    return [ch for w in flat(full_lines)[:n] for ch in w]


def rigidity(lines):
    from collections import Counter
    rows = []
    for w in flat(lines):
        if len(w) == 1:
            rows.append((w, "alone"))
            continue
        for i, ch in enumerate(w):
            rows.append((ch, "first" if i == 0 else "last" if i == len(w) - 1 else "middle"))
    hs = ac.entropy(Counter(s for s, _ in rows).values())
    hp = ac.entropy(Counter(p for _, p in rows).values())
    hsp = ac.entropy(Counter(rows).values())
    return float((hs + hp - hsp) / hs) if hs else 0.0


def word_tie(words, rng, shuffles=3):
    """Mutual information between neighbouring words (identity), minus the same with words shuffled."""
    real = cc.mutual_info(zip(words, words[1:]))
    base = []
    for _ in range(shuffles):
        w = list(words)
        rng.shuffle(w)
        base.append(cc.mutual_info(zip(w, w[1:])))
    return real - float(np.mean(base))


# ============================ the decision ============================

def analyse(lines, rng, full_lines=None, check_lines=None, page_numbers=None, M=MARK, check_numbers=None):
    """lines: the explore pages (decisions). full_lines: every page in file order (reading output only).
    check_lines: the check half (confirmations only). page_numbers: file page number of each explore page."""
    full_lines = full_lines if full_lines is not None else lines
    rec = {"notes": []}
    words = flat(lines)
    b = ac.basic(lines, rng)
    rec["basic"] = b
    n99 = b["signs covering 99%"]
    nsig = b["signs"]
    spaces_words = b["gap_pred"] >= M["gap_pred_words"]
    lang_like = b["ioc times flat"] >= M["language_ioc_flat"]

    def stop(verdict, why, conf, **extra):
        rec.update({"verdict": verdict, "why": why, "confidence": conf, **extra})
        return rec

    # ---- numbers (before random: place-value digits have no order) ----
    nc = ac.numbers_check(words, M)
    rec["numbers"] = nc
    if nc["found"]:
        return stop("numbers", "few signs; " + nc["kind"], "medium", method=nc["kind"])

    # ---- random (item 6: not on in-word shuffles, not on uneven counts, not on repeated words) ----
    is_random, tests = ac.random_check(b, M)
    rec["random tests"] = tests
    if is_random:
        return stop("random", "no sign order, flat sign counts, words almost never repeat, no sorted-letter twins",
                    "high")

    # ---- item 1: code book (and numbers with fixed unit words) ----
    cb = ac.codebook_split(words, M)
    rec["code book"] = {k: v for k, v in cb.items() if k != "C"}
    code_rest = None
    if cb["found"]:
        rest = ac.strip_code(words, cb["C"])
        code_rest = rest
        nc2 = ac.numbers_check(rest, M)
        rec["code book"]["numbers in the rest"] = nc2
        if nc2["found"]:
            return stop("numbers", "a few fixed words in their own signs (units or labels) set aside; the rest is "
                        "numbers: " + nc2["kind"], "medium", method="numbers with fixed unit words")
        if len(set("".join(rest))) <= M["max_solver_signs"]:
            rr = ac.read_spaced(rest, rng, M)
            bl = ac.best_lang(rr)
            n = rr[bl]["nums"]
            rec["code book"]["rest read"] = {k: v["nums"] for k, v in rr.items()}
            if n["found"] >= M["code_read_found"] and n["found"] - n["null found"] >= M["partial_margin"] and \
                    n["status"] != "gibberish":
                return stop("language-under-cipher-not-solved-but-identified",
                            f"code book: {cb['code signs']} signs used only in {cb['code types']} short frequent "
                            f"words ({cb['code token share']:.0%} of words); the rest reads as {bl} "
                            f"({n['found']:.0%} of words found, null {n['null found']:.0%})", "medium",
                            language=bl, method="nomenclator: code signs for common words, letters for the rest",
                            plain_rest200=text200(rr[bl]["plain"]))
            rec["notes"].append("code-book signs found, but the rest does not read")

    # ---- spaced reading: one or several signs per letter ----
    rs = None
    if spaces_words and nsig <= M["max_solver_signs"]:
        rs = ac.read_spaced(words, rng, M)
        rec["spaced read"] = {k: v["nums"] for k, v in rs.items()}
    best = ac.best_lang(rs) if rs else None
    bn = rs[best]["nums"] if rs else None

    # ---- item 5: mixed (page measures in order, with the best key if the text partly reads) ----
    use_key = rs is not None and bn["found"] >= M["partial_found"]
    rows = ac.page_features(lines, rs[best]["key"] if use_key else None, lang(best) if use_key else None)
    cp = ac.change_point(rows, rng)
    rec["change point"] = cp
    # the break must move a "message" measure (near copies, or words found once decoded), not only the style
    # measures: a real text's style can change from chapter to chapter (control: Hebrew prose, short words)
    rawsh = cp.get("feature shift (raw)", [0] * 5)
    msg = abs(rawsh[4]) >= M["mixed_near_copy_shift"] or (len(rawsh) > 5 and abs(rawsh[5]) >= M["mixed_found_shift"])
    cp["message measure moved"] = bool(msg)
    if cp.get("p", 1) <= M["mixed_p"] and cp.get("z", 0) >= M["mixed_z"] and msg:
        k = cp["split after"]
        where = None
        if page_numbers:
            where = int(round((page_numbers[k - 1] + page_numbers[k]) / 2))
        conf = "medium"
        if check_lines and check_numbers and where is not None:
            conf = confirm_change(check_lines, check_numbers, rows, k, rs, best, use_key, where, M)
            rec["change confirmed on check half"] = conf
        if conf != "failed":
            return stop("mixed", f"page measures change after explore page {k}"
                        + (f" (about file page {where})" if where else ""), conf,
                        change_page=where, shift=cp["feature shift (sd units)"])
        rec["notes"].append("a change point on the explore half was not confirmed on the check half")

    if rs:
        L = lang(best)
        plain_start = ac.decode_words(first_words(full_lines), rs[best]["key"])
        method = "simple substitution, spaces kept" if nsig <= L.m else             "several signs for some letters (homophonic), spaces kept"
        if bn["found"] >= M["list_found_min"]:
            # a list: checked before "reads", and only when the text is not a copy-and-change text
            lc = ac.list_check(rs[best]["plain"], L, bn, M)
            rec["list check"] = lc
            if lc["list"] and ac.near_copy(words, rng) < M["copy_near"]:
                return stop("list", f"reads as {best} letter by letter ({bn['found']:.0%} of words found, null "
                            f"{bn['null found']:.0%}) but its commonest words are nearly absent "
                            f"({lc['function share']:.0%}) and short unknown words repeat: a list or catalogue",
                            "medium", language=best, method=method, plain200=text200(plain_start))
        if bn["status"] == "reads":
            conf_half = confirm_key(check_lines, rs[best]["key"], L) if check_lines else None
            return stop("solved-readable", f"reads as {best}: {bn['found']:.0%} of words found (null "
                        f"{bn['null found']:.0%}), {bn['types5']:.0%} of long words real, word order carries "
                        f"information ({bn['pair gain']:.3f})", "high", language=best, method=method,
                        plain200=text200(plain_start), check_half=conf_half)
        if bn["status"] == "word salad" or (bn["status"] == "unconfirmed" and bn["word tie"] < M["salad_word_tie"]
                                            and bn["pair gain"] < M["pair_gain_none"]):
            # item 4: real words of a language are never "meaningless" on word order alone; code book ruled out
            return stop("language-under-cipher-not-solved-but-identified",
                        f"real {best} words ({bn['found']:.0%} found, {bn['types5']:.0%} of long words real, long "
                        f"words repeat {bn['long repeat']:.0%}) but the word order looks shuffled (pair gain "
                        f"{bn['pair gain']:.3f}, word tie {bn['word tie']:.3f}); a code book was checked for and "
                        f"not found", "medium", language=best,
                        method="language under cipher, identified; real words, word order looks shuffled",
                        plain200=text200(plain_start))
        if bn["status"] == "unconfirmed":
            conf_half = confirm_key(check_lines, rs[best]["key"], L) if check_lines else None
            if bn["word tie"] >= M["natural_word_tie"]:
                return stop("solved-readable", f"reads as {best} letter by letter ({bn['found']:.0%} of words found, "
                            f"null {bn['null found']:.0%}); the word list (another book) confirms few long words "
                            f"({bn['types5']:.0%}) but words repeat like real text (long words {bn['long repeat']:.0%},"
                            f" word tie {bn['word tie']:.3f})", "low", language=best, method=method,
                            plain200=text200(plain_start), check_half=conf_half)
            return stop("language-under-cipher-not-solved-but-identified",
                        f"reads as {best} letter by letter ({bn['found']:.0%} found) with natural word repeats, but "
                        f"neither the word list nor word order confirms a reading", "low", language=best,
                        method=method + " (reading not confirmed)", plain200=text200(plain_start))

    # ---- item 3: repeating key ----
    pc = ac.period_check(lines, M)
    rec["period"] = pc
    if pc["found"] and pc["columns like a language"]:
        g = pc["language guess"]
        return stop("language-under-cipher-not-solved-but-identified",
                    f"repeating key, period {pc['period']}: signs repeat at multiples of {pc['period']} "
                    f"(x{pc['ratio']:.2f}, Kasiski x{pc['kasiski ratio']:.2f}); each column looks like a substitution "
                    f"of a language (column IoC x signs {pc['columns']['column ioc times signs (inside pages)']:.2f})",
                    "medium", language=g["best"], method=f"repeating key (Vigenere type), period {pc['period']}"
                    + (" (key also runs over spaces)" if pc["use"] == "spaces counted" else ""))
    if pc["found"]:
        rec["notes"].append("signs repeat with a period, but the columns do not look like a language")

    # ---- letters shuffled inside words ----
    if b["anagram ratio"] < M["anagram_shuffled"] and lang_like:
        best_a = None
        ws = words[:2000]
        for name in LANGS:
            L = lang(name)
            kd = ac.anagram_solve(ws, L, rng, restarts=1, steps=2000, max_words=2000)
            _, found = ac.anagram_read(ws, kd, L)
            if best_a is None or found > best_a[1]:
                best_a = (name, found, None, kd)
        sh = ac.shuffled_signs(ws, rng)
        nk = ac.anagram_solve(sh, lang(best_a[0]), rng, restarts=1, steps=2000, max_words=2000)
        best_a = (best_a[0], best_a[1], ac.anagram_read(sh, nk, lang(best_a[0]))[1], best_a[3])
        name, found, nfound, kd = best_a
        rec["anagram"] = {"language": name, "found": found, "null found": nfound}
        if found >= M["anagram_found"] and found - nfound >= M["anagram_margin"]:
            read, _ = ac.anagram_read(first_words(full_lines), kd, lang(name))
            return stop("solved-readable", f"letters shuffled inside each word (sorted-letter twins, ratio "
                        f"{b['anagram ratio']:.2f}); sorted words found in {name}: {found:.0%} (null {nfound:.0%})",
                        "medium", language=name, method="letters shuffled inside words, then signs for letters",
                        plain200=text200(read))
        g = ac.lang_guess(cc.profile(words), nsig, cc.length_hist(words))
        return stop("language-under-cipher-not-solved-but-identified",
                    f"letters shuffled inside words (ratio {b['anagram ratio']:.2f}), uneven letter counts; not read",
                    "low", language=g["best"], method="letters shuffled inside words (transposition)")

    # ---- item 2: verbose (several-sign groups for one letter); tried on any small sign set that did not read ----
    if nsig <= M["verbose_max_signs"]:     # reached only if no reading above succeeded
        units, det = ac.verbose_units(lines, alpha=M["verbose_alpha"])
        gain = 1 - det["dl units (nats)"] / det["dl signs (nats)"]
        rec["verbose units"] = {k: v for k, v in det.items() if k not in ("lp", "floor", "bonus")}
        rec["verbose units"]["dl gain"] = gain
        if det["multi-sign share of units"] >= M["verbose_multi_share"] and gain >= M["verbose_dl_gain"]:
            _, det_v, vr = ac.verbose_read(lines, rng, M)
            bl = max(vr, key=lambda k: vr[k]["nums"]["ratio6"])
            rec["verbose read"] = {k: v["nums"] for k, v in vr.items()}
            if vr[bl]["nums"]["reads"]:
                return stop("language-under-cipher-not-solved-but-identified",
                            f"verbose cipher: {det['units']} units of 1-3 signs explain the text better than "
                            f"single signs (description length -{gain:.0%}); merged into letters they read as "
                            f"{bl} without spaces (long-word cover {vr[bl]['nums']['cover6']:.2f} against its "
                            f"letter chain {vr[bl]['nums']['markov cover6']:.2f})", "medium", language=bl,
                            method="verbose: each letter as one of several groups of signs; spaces not word breaks",
                            plain200=text200(ac.verbose_decode(full_lines[:2], det_v, vr[bl]["part"],
                                                               vr[bl]["key"], lang(bl))))
            rec["notes"].append("verbose units found but the merged stream does not read")

    # ---- spaces that are not word breaks ----
    if not spaces_words:
        work = lines
        col = cc.columnar_scan(lines)
        rec["columnar"] = {k: v for k, v in col.items() if k != "gains"}
        how = "spaces removed and put back at random"
        if col["best gain"] >= M["columnar_gain"]:
            work = cc.apply_columnar(lines, col["best"])
            how = f"letters of each line written in rows and read by columns ({col['best']})"
        if M["alphabet_min"] <= n99 <= M["alphabet_max"] or col["best gain"] >= M["columnar_gain"]:
            ur = ac.read_unspaced(cc.sign_stream(work), rng, M)
            bl = max(ur, key=lambda k: ur[k]["nums"]["ratio6"])
            rec["unspaced read"] = {k: v["nums"] for k, v in ur.items()}
            if ur[bl]["nums"]["reads"]:
                L = lang(bl)
                if work is lines:
                    st = first_stream(full_lines)
                    text = "".join(ur[bl]["key"].get(c, "?") for c in st)
                    plain = cc.coverage(text, L)[1]
                else:
                    plain = ur[bl]["split"]
                return stop("solved-readable", f"spaces are not word breaks (gap prediction {b['gap_pred']:.3f}); "
                            f"read as {bl} without spaces: long-word cover {ur[bl]['nums']['cover6']:.2f} against "
                            f"its letter chain {ur[bl]['nums']['markov cover6']:.2f}", "medium", language=bl,
                            method=how + ", then signs for letters", plain200=text200(plain))
        if lang_like and b["order excess (bits)"] < M["transposed_order"] and n99 >= M["alphabet_min"]:
            g = ac.lang_guess(cc.profile(words), nsig)
            return stop("language-under-cipher-not-solved-but-identified",
                        f"uneven letter counts like a language (IoC x signs {b['ioc times flat']:.2f}) but no sign "
                        f"order ({b['order excess (bits)']:.3f} bits) and spaces are not word breaks: letters moved "
                        f"across words (transposition)", "low", language=g["best"],
                        method="transposition (letters moved, not changed)")
        if lang_like and M["alphabet_min"] <= n99 <= M["alphabet_max"]:
            g = ac.lang_guess(cc.profile(words), nsig)
            return stop("language-under-cipher-not-solved-but-identified",
                        "spaces are not word breaks, letter counts and sign order like a language; not read",
                        "low", language=g["best"], method=how + " (not read)")

    # ---- item 4: meaningless only from a maker's own marks ----
    ncopy = ac.near_copy(words, rng)
    rec["near copies"] = ncopy
    if ncopy >= M["copy_near"]:
        return stop("meaningless-procedure", f"near copies of recent words far above a shuffle ({ncopy:.3f})",
                    "medium", method="copy-and-change (each word a changed copy of a recent word)")
    if rs and bn["status"] == "gibberish":
        return stop("meaningless-procedure", f"reads as {best} letter by letter only: long words made up "
                    f"({bn['types5']:.0%} real against {bn['markov types5']:.0%} for its letter chain) and seldom "
                    f"repeated ({b['long repeat']:.0%})", "medium", language=best,
                    method="letter-by-letter gibberish (letter chain) trained on a language")
    wt = word_tie(words, rng)
    rig = rigidity(lines)
    rec["word tie"], rec["rigidity"] = wt, rig
    real_words = rs is not None and bn["types5"] >= M["read_types5"]
    if spaces_words and abs(wt) <= M["grammar_m2"] and rig >= M["grammar_rigid"] and not real_words:
        return stop("meaningless-procedure", f"neighbouring words independent ({wt:.4f} bits), sign places in the "
                    f"word fixed ({rig:.2f}), no real words", "low", method="word-building grammar with no memory")
    if code_rest is not None:
        rec["notes"].append("code-book-like signs present, rest not read: cannot tell")
    return stop("cannot-tell", "no check was decisive", "low")


def confirm_key(check_lines, key, L):
    words = flat(check_lines)
    plain = ac.decode_words(words, key)
    return {"found on check half (same key)": cc.found_share(plain, L.vocab)}


def confirm_change(check_lines, check_numbers, rows, k, rs, best, use_key, where, M):
    """The explore half's change page is tested on the check half (same key, no new solve): for the feature that
    moved most on the explore half, check-half pages before and after the change page must differ in the same
    direction with a t statistic of at least M["mixed_confirm_t"]. Returns "high", or "failed"."""
    ex = np.array([r for r in rows if r is not None], dtype=float)
    shift = ex[:k].mean(axis=0) - ex[k:].mean(axis=0)
    j = int(np.argmax(np.abs(shift) / (ex.std(axis=0) + 1e-9)))
    crow = ac.page_features(check_lines, rs[best]["key"] if use_key else None, lang(best) if use_key else None)
    before = [r[j] for r, n in zip(crow, check_numbers) if r is not None and n <= where]
    after = [r[j] for r, n in zip(crow, check_numbers) if r is not None and n > where]
    if len(before) < 2 or len(after) < 2:
        return "failed"
    se = np.sqrt(np.var(before, ddof=1) / len(before) + np.var(after, ddof=1) / len(after)) + 1e-9
    t = (np.mean(before) - np.mean(after)) / se
    return "high" if np.sign(t) == np.sign(shift[j]) and abs(t) >= M["mixed_confirm_t"] else "failed"


# ============================ one file ============================

def run_file(path, signs=None, out=None):
    t0 = time.time()
    rng = np.random.default_rng(SEED)
    pages, full = load_text(path, signs)
    n = len(full)
    plan = split_pages(path, n)
    explore = [full[i] for i in plan["explore"]]
    check = [full[i] for i in plan["check"]]
    rec = analyse(explore, rng, full_lines=full, check_lines=check, page_numbers=[i + 1 for i in plan["explore"]],
                  check_numbers=[i + 1 for i in plan["check"]])
    rec["file"] = str(path)
    rec["pages"] = {"all": n, "explore": len(explore), "check": len(check), "held back": len(plan["heldback"])}
    rec["seconds"] = round(time.time() - t0, 1)
    rec["marks"] = MARK
    p = Path(path).resolve()
    out = Path(out) if out else ROOT / "results" / f"any2_{p.parent.parent.name}_{p.stem}.json"
    out.write_text(json.dumps(rec, indent=1, ensure_ascii=False, default=lambda o: float(o) if hasattr(o, "__float__")
                              else str(o)), encoding="utf-8", newline="\n")
    return rec, out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--out")
    ap.add_argument("--signs")
    a = ap.parse_args()
    rec, out = run_file(a.file, a.signs, a.out)
    print(Path(a.file).name, "|", rec["verdict"], "|", rec.get("language"), "|", rec.get("method"), "|",
          rec["confidence"], "|", rec["why"], "|", rec["seconds"], "s", flush=True)
    if rec.get("plain200"):
        print("   reading:", rec["plain200"][:220])


if __name__ == "__main__":
    main()
