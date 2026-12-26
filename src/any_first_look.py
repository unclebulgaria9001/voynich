"""First look at ANY mystery text: the quick exits, then the frozen measures. Reuses measures.py; edits nothing.

    python -I src/any_first_look.py <file> [--which open|explore] [--signs chars|sep:-|list:<file>]
                                           [--lines-per-page 30] [--shuffles 20] [--no-measures] [--out name]
    python -I src/any_first_look.py --voynich [--language A|B]      # the open Voynich pages, first half only

The text must have been through `any_loader.py setaside` first (or pass --which all for a text that is only a
control). Output: results/any_<name>.json, and a short report on screen.

The checks run in order, cheapest and most decisive first, and STOP at the first verdict that ends the run:

1. RANDOM. Do signs carry any order? Mutual information between neighbouring signs in a line (word gaps
   counted as a sign), minus the same on copies with every sign moved to a random place (word lengths kept).
   Verdict "random" if this excess is below RANDOM_SHARE x the smallest value among the shelf languages.
2. PLAIN LANGUAGE. Share of words (3 signs or more) found in the word list of a shelf language
   (data/compare/*.train.txt). Verdict "plain language" if it is at least READ_MARK in some language.
3. SIMPLE SUBSTITUTION. A hill-climbing solver maps each sign to a letter of each shelf language so that the
   letter triples look like that language (one sign to one letter, or several signs to one letter if there are
   more signs than letters). The same solver is run on a copy with the signs shuffled (the wrong-pairing null).
   Verdict "simple substitution" if the solved text reaches READ_MARK of words found AND beats its null by at
   least NULL_MARGIN.
4. LETTERS MOVED INSIDE WORDS (a simple transposition). Share of words whose letters, sorted, match a sorted
   word of a shelf language. Verdict "transposition inside words" if at least READ_MARK while step 2 failed.
   Letter counts that match a language with words that do not read is only a POINTER (whole-text
   transposition), not a verdict.

If none ends the run: "no early exit". The frozen ten measures (M1-M10 of PLAN.md) and the pointers for the
cipher tests (sign count class, index of coincidence, h2, letter-count match) are written down.

Marks fixed before any smoke test was run (26 December 2026). Do not move them after seeing a result.
"""
import argparse
import json
import math
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import measures as m  # noqa: E402  frozen, imported only
from loader import ROOT  # noqa: E402

COMPARE = ROOT / "data" / "compare"
RESULTS = ROOT / "results"
SHELF = ["latin_1484_travel", "italian_1350s_chronicle", "german_1464_building", "hebrew_1204_philosophy",
         "finnish_1849_verse"]

# ---- marks, fixed before running ----
RANDOM_SHARE = 0.25     # random if sign-order information < 25% of the least ordered shelf language
READ_MARK = 0.50        # at least half the words (3+ signs) found in a word list
NULL_MARGIN = 0.30      # and at least 30 points better than the same solver on shuffled signs
MIN_LEN = 3             # words shorter than this are not counted for "found"
SOLVER_WORDS = 4000     # words of the text the solver works on
RESTARTS, STEPS = 4, 4000
MAX_SOLVER_SIGNS = 80   # more signs than this: not a letter substitution; the solver is not run
SEED = 20261226


# ---------------- the text ----------------

def running_lines(pages):
    """pages -> lines -> encoded words, running text only (kind P)."""
    out = [[l.words for l in p.lines if l.kind[:1] == "P" and l.words] for p in pages]
    return [page for page in out if page]


def flat(pages_lines):
    return [w for page in pages_lines for line in page for w in line]


# ---------------- shelf ----------------

class Language:
    def __init__(self, name):
        self.name = name
        words = (COMPARE / f"{name}.train.txt").read_text(encoding="utf-8").split()
        self.words = words
        self.vocab = {w for w in words if len(w) >= MIN_LEN}
        self.sorted_vocab = {"".join(sorted(w)) for w in self.vocab}
        counts = Counter("".join(words))
        self.letters = [c for c, _ in counts.most_common()]
        self.index = {c: i + 1 for i, c in enumerate(self.letters)}      # 0 is the word gap
        k = len(self.letters) + 1
        tri = np.zeros((k, k, k))
        for w in words:
            s = [0, 0] + [self.index[c] for c in w] + [0]
            for a, b, c in zip(s, s[1:], s[2:]):
                tri[a, b, c] += 1
        self.logp = np.log((tri + 0.1) / (tri.sum(axis=2, keepdims=True) + 0.1 * k))
        total = sum(counts.values())
        self.freq = {c: n / total for c, n in counts.items()}


def found_share(words, vocab):
    long = [w for w in words if len(w) >= MIN_LEN]
    return sum(w in vocab for w in long) / len(long) if long else 0.0


# ---------------- 1. order information ----------------

def order_info(words_by_line, rng, shuffles=3):
    """MI between neighbouring signs in a line (gap = sign 0), minus the mean over sign-shuffled copies."""
    signs = sorted({ch for line in words_by_line for w in line for ch in w})
    ids = {s: i + 1 for i, s in enumerate(signs)}
    seqs = [[0] + [x for w in line for x in ([ids[ch] for ch in w] + [0])] for line in words_by_line]
    k = len(signs) + 1

    def mi(seq_list):
        a = np.concatenate([np.array(s[:-1]) for s in seq_list])
        b = np.concatenate([np.array(s[1:]) for s in seq_list])
        return m.tie(a, b, k, k)

    real = mi(seqs)
    allsigns = np.array([x for s in seqs for x in s if x])
    base = []
    for _ in range(shuffles):
        perm = iter(rng.permutation(allsigns))
        base.append(mi([[x if x == 0 else next(perm) for x in s] for s in seqs]))
    return float(real - np.mean(base)), float(real)


# ---------------- 3. the solver ----------------

def solve(words, lang, rng):
    """Hill-climb a sign -> letter key. Returns (key dict, score per triple)."""
    signs = [s for s, _ in Counter("".join(words)).most_common()]
    n, mlet = len(signs), len(lang.letters)
    sid = {s: i + 1 for i, s in enumerate(signs)}
    tri = Counter()
    for w in words:
        s = [0, 0] + [sid[c] for c in w] + [0]
        tri.update(zip(s, s[1:], s[2:]))
    keys = np.array(list(tri.keys()), dtype=np.int64)
    counts = np.array(list(tri.values()), dtype=float)
    a, b, c = keys[:, 0], keys[:, 1], keys[:, 2]
    many = n > mlet                                         # more signs than letters: allow several to one

    def score(key):
        return float((counts * lang.logp[key[a], key[b], key[c]]).sum())

    best_key, best = None, -math.inf
    for r in range(RESTARTS):
        key = np.zeros(n + 1, dtype=np.int64)
        if r == 0:
            key[1:] = [(i % mlet) + 1 for i in range(n)]          # frequency order to frequency order
        else:
            key[1:] = rng.permutation(mlet)[:n] + 1 if not many else rng.integers(1, mlet + 1, n)
        cur = score(key)
        for _ in range(STEPS):
            new = key.copy()
            i = rng.integers(1, n + 1)
            if many or rng.random() < 0.3:
                target = rng.integers(1, mlet + 1)
                if not many:                                         # keep it one-to-one: swap with the holder
                    holder = np.flatnonzero(new[1:] == target)
                    if holder.size:
                        new[holder[0] + 1] = new[i]
                new[i] = target
            else:
                j = rng.integers(1, n + 1)
                new[i], new[j] = new[j], new[i]
            s = score(new)
            if s >= cur:
                key, cur = new, s
        if cur > best:
            best_key, best = key, cur
    out = {s: lang.letters[best_key[sid[s]] - 1] for s in signs}
    return out, best / counts.sum()


def shuffled_signs(words, rng):
    """The same words, lengths kept, every sign moved to a random place in the text (the null)."""
    allsigns = list("".join(words))
    rng.shuffle(allsigns)
    out, at = [], 0
    for w in words:
        out.append("".join(allsigns[at:at + len(w)]))
        at += len(w)
    return out


# ---------------- pointers ----------------

def sign_class(words):
    counts = Counter("".join(words))
    total, run, k = sum(counts.values()), 0, 0
    for _, n in counts.most_common():
        run += n
        k += 1
        if run >= 0.99 * total:
            break
    kind = ("an alphabet (about 20-35 signs)" if k <= 35 else
            "a syllabary or an alphabet with extra signs (36-100)" if k <= 100 else
            "word signs mixed with sound signs (over 100)")
    return {"signs in all": len(counts), "signs covering 99%": k, "looks like": kind}


def ioc(words):
    counts = np.array(list(Counter("".join(words)).values()), dtype=float)
    total = counts.sum()
    raw = float((counts * (counts - 1)).sum() / (total * (total - 1)))
    return {"index of coincidence": raw, "times flat": raw * len(counts)}


def h2(words):
    """Unsureness about the next sign, gaps counted, in bits (as M1)."""
    text = [0] + [x for w in words for x in (list(map(ord, w)) + [0])]
    return float(m.entropy(list(Counter(zip(text, text[1:])).values())) - m.entropy(list(Counter(text[:-1]).values())))


def letter_distance(raw_words, lang):
    """Half the summed gap between letter shares (0 = same letter counts, 1 = nothing shared)."""
    counts = Counter("".join(raw_words))
    total = sum(counts.values())
    keys = set(counts) | set(lang.freq)
    return 0.5 * sum(abs(counts.get(k, 0) / total - lang.freq.get(k, 0)) for k in keys)


# ---------------- the run ----------------

def first_look(pages, name, raw_lines=None, do_measures=True, shuffles=20, decode=None):
    t0 = time.time()
    rng = np.random.default_rng(SEED)
    lines = running_lines(pages)
    words = flat(lines)
    by_line = [line for page in lines for line in page]
    raw = raw_lines if raw_lines is not None else [decode(w) for w in words]
    report = {"name": name, "words": len(words), "different words": len(set(words)), "lines": len(by_line),
              "pages": len(lines), "marks": {"RANDOM_SHARE": RANDOM_SHARE, "READ_MARK": READ_MARK,
                                             "NULL_MARGIN": NULL_MARGIN, "MIN_LEN": MIN_LEN},
              "checks": [], "verdict": None, "stop": False}
    shelf = [Language(n) for n in SHELF]
    size = len(words)

    def done(verdict, why):
        report["verdict"], report["stop"], report["why"] = verdict, True, why

    # 1. random
    excess, mi_raw = order_info(by_line, rng)
    shelf_excess = {}
    for lang in shelf:
        cut = lang.words[:size]
        shelf_excess[lang.name] = order_info([cut[i:i + 10] for i in range(0, len(cut), 10)], rng)[0]
    floor = RANDOM_SHARE * min(shelf_excess.values())
    report["checks"].append({"check": "1 random", "order information (bits)": excess, "raw MI": mi_raw,
                             "shelf": shelf_excess, "mark": floor, "passes as random": excess < floor})
    if excess < floor:
        done("random or near-random", f"neighbouring signs carry {excess:.3f} bits of order, under the mark "
             f"{floor:.3f} (a quarter of the least ordered shelf language)")

    # 2. plain language
    if not report["stop"]:
        shares = {lang.name: found_share(raw, lang.vocab) for lang in shelf}
        best = max(shares, key=shares.get)
        report["checks"].append({"check": "2 plain language", "words found": shares, "mark": READ_MARK})
        if shares[best] >= READ_MARK:
            done(f"plain language ({best.split('_')[0]})",
                 f"{shares[best]:.0%} of words of {MIN_LEN}+ signs are in the {best} word list")

    # 3. simple substitution
    if not report["stop"]:
        sample = words[:SOLVER_WORDS]
        nsigns = len(set("".join(sample)))
        row = {"check": "3 simple substitution", "signs": nsigns, "solver words": len(sample), "languages": {}}
        if nsigns > MAX_SOLVER_SIGNS:
            row["skipped"] = f"{nsigns} signs: too many for a one-for-one letter substitution"
        else:
            null_sample = shuffled_signs(sample, rng)
            keys_seen = {}
            for lang in shelf:
                key, per = solve(sample, lang, rng)
                plain = ["".join(key[c] for c in w) for w in sample]
                keys_seen[lang.name] = {(decode(s) if decode else s): v for s, v in key.items()}
                nkey, nper = solve(null_sample, lang, rng)
                nplain = ["".join(nkey[c] for c in w) for w in null_sample]
                row["languages"][lang.name] = {
                    "words found": found_share(plain, lang.vocab), "score per triple": per,
                    "null words found": found_share(nplain, lang.vocab), "null score per triple": nper,
                    "first words solved": " ".join(plain[:25])}
            best = max(row["languages"], key=lambda k: row["languages"][k]["words found"])
            b = row["languages"][best]
            row["best"] = best
            row["best key"] = keys_seen[best]
            row["passes"] = b["words found"] >= READ_MARK and b["words found"] - b["null words found"] >= NULL_MARGIN
            if row["passes"]:
                kind = "simple substitution" if nsigns <= len(shelf[SHELF.index(best)].letters) else \
                    "substitution with several signs for some letters"
                done(f"{kind} ({best.split('_')[0]}): the solver reads it back",
                     f"the solver's text has {b['words found']:.0%} of words in the {best} word list; on shuffled "
                     f"signs it reaches {b['null words found']:.0%}")
        report["checks"].append(row)

    # 4. letters moved inside words
    if not report["stop"]:
        row = {"check": "4 transposition", "sorted words found": {}, "letter-count distance": {}}
        for lang in shelf:
            row["sorted words found"][lang.name] = found_share(["".join(sorted(w)) for w in raw], lang.sorted_vocab)
            row["letter-count distance"][lang.name] = letter_distance(raw, lang)
        best = max(row["sorted words found"], key=row["sorted words found"].get)
        report["checks"].append(row)
        if row["sorted words found"][best] >= READ_MARK:
            done(f"transposition inside words ({best.split('_')[0]})",
                 f"{row['sorted words found'][best]:.0%} of words, letters sorted, match sorted {best} words")

    # pointers for the next skill
    report["pointers"] = {"sign count": sign_class(words), "coincidence": ioc(words), "h2 (bits)": h2(words),
                          "shelf h2": {lang.name: h2(lang.words[:size]) for lang in shelf},
                          "mean word length (signs)": float(np.mean([len(w) for w in words])),
                          "shelf mean word length": {lang.name: float(np.mean([len(w) for w in lang.words[:size]]))
                                                     for lang in shelf}}
    # Added AFTER the first smoke runs (the 1753 Latin catalogue read only 23%): a pointer, never a verdict.
    found = next((r["words found"] for r in report["checks"] if r["check"] == "2 plain language"), {})
    if found and not report["stop"] and max(found.values()) >= 0.15:
        report["pointers"]["partly read"] = (f"{max(found.values()):.0%} of words are in a shelf word list: "
                                             "far above chance. Try a bigger word list of that language before "
                                             "going on; the shelf lists come from one book each")
    dist = report["checks"][-1].get("letter-count distance") if not report["stop"] else None
    if dist and min(dist.values()) < 0.08:
        report["pointers"]["note"] = ("letter counts match a shelf language but the words do not read: try "
                                      "transposition solvers (mystery-text-cipher-tests)")
    if report["verdict"] is None:
        report["verdict"] = "no early exit"
        report["why"] = "not random, not a shelf language, no simple substitution or in-word transposition solved"

    # the frozen measures (only when the run goes on: a decided text does not need them)
    if do_measures and not report["stop"]:
        t = m.from_words(lines, signs=list)
        report["measures"] = m.measure_all(t, n=shuffles, seed=1)
        report["measures shuffles"] = shuffles
    report["seconds"] = round(time.time() - t0, 1)
    return report


def voynich_pages(language=None):
    """The open Voynich pages, FIRST half only, encoded one character per sign, with EVA spellings kept."""
    import ideas_common as ic
    from loader import glyphs
    pages = ic.load_half("explore")
    if language:
        pages = [p for p in pages if p.language == language]
    table, raw = {}, []
    back = {}
    for p in pages:
        for l in p.lines:
            if l.kind[:1] != "P":
                continue
            coded = []
            for w in l.words:
                g = glyphs(w)
                for s in g:
                    table.setdefault(s, chr(0xE000 + len(table)))
                coded.append("".join(table[s] for s in g))
                raw.append(w)
            l.words = coded
    back.update({v: k for k, v in table.items()})
    return pages, raw, lambda w: "".join(back.get(ch, "?") for ch in w)


def show(report):
    print(f"{report['name']}: {report['words']} words, {report['pages']} pages")
    for row in report["checks"]:
        print("  " + row["check"], {k: v for k, v in row.items() if k not in ("check", "languages", "shelf", "best key")})
    print(f"VERDICT: {report['verdict']}  (stop={report['stop']})  {report.get('why', '')}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file", nargs="?")
    ap.add_argument("--voynich", action="store_true")
    ap.add_argument("--language")
    ap.add_argument("--which", default="open")
    ap.add_argument("--signs", default="chars")
    ap.add_argument("--lines-per-page", type=int)
    ap.add_argument("--shuffles", type=int, default=20)
    ap.add_argument("--no-measures", action="store_true")
    ap.add_argument("--out")
    a = ap.parse_args()
    if a.voynich:
        pages, raw, decode = voynich_pages(a.language)
        name = a.out or ("voynich_explore" + (f"_{a.language}" if a.language else ""))
        report = first_look(pages, name, raw_lines=raw, decode=decode, do_measures=not a.no_measures, shuffles=a.shuffles)
    else:
        from any_loader import load
        pages = load(a.file, a.which, signs=a.signs, lines_per_page=a.lines_per_page)
        name = a.out or Path(a.file).stem
        report = first_look(pages, name, do_measures=not a.no_measures, shuffles=a.shuffles, decode=pages.decode)
    report["source"] = a.file or "Voynich open pages, first (explore) half, loader.load()"
    path = RESULTS / f"any_{name}.json"
    path.write_text(json.dumps(report, indent=1, ensure_ascii=False), encoding="utf-8", newline="\n")
    show(report)
    print(f"written: {path}")


if __name__ == "__main__":
    main()
