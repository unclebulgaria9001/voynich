"""Generic kind-of-text checks for ANY text (step 5 of mystery-text-run-all), for the blind benchmark run.

Cheap direct tests only; no built texts poured into the mystery text's shape (see BENCH-RUN.md for why).

- number_like(): few signs, and either the signs inside a word follow one fixed order (an adding numeral system,
  like Roman numerals, writes bigger signs first), or one common sign never starts a word of two or more signs
  (a zero in a place-value system).
- list_like(): only on a text that has been read back. Share of words found in the plant-catalogue word list
  against the prose word list of the same language, and the share of the prose's 30 commonest words (function
  words are rare in a catalogue).
- procedure_like(): signs of a no-message maker, from the structure numbers: near copies (copy-and-change),
  neighbouring words that do not depend on each other (a grammar with no memory, words in random order).
"""
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from any_cipher_checks import CATALOGUE, MIN_LEN, flat, found_share, lang  # noqa: E402

# The pass marks actually used are all in any_bench_run.MARK (one place), set from the calibration files.
MARKS = None


def monotone_share(words):
    """Best single order of the signs, by pairwise precedence wins; share of ordered pairs inside words that agree."""
    prec = Counter()
    for w in words:
        for i, j in combinations(range(len(w)), 2):
            if w[i] != w[j]:
                prec[(w[i], w[j])] += 1
    signs = {s for pair in prec for s in pair}
    wins = {s: sum(prec[(s, t)] - prec[(t, s)] for t in signs) for s in signs}
    rank = {s: r for r, s in enumerate(sorted(signs, key=wins.get, reverse=True))}
    agree = sum(c for (a, b), c in prec.items() if rank[a] < rank[b])
    total = sum(prec.values())
    return agree / total if total else 0.0


def zero_sign(words):
    """Among signs with at least 5% of all signs, the lowest share of 2+ sign words it starts, relative to its share
    of signs (0 = it never starts a word)."""
    counts = Counter("".join(words))
    total = sum(counts.values())
    multi = [w for w in words if len(w) >= 2]
    starts = Counter(w[0] for w in multi)
    out = {}
    for s, c in counts.items():
        if c / total >= 0.05:
            out[s] = (starts.get(s, 0) / max(1, len(multi))) / (c / total)
    return min(out.values()) if out else 1.0


def number_like(words, signs99):
    return {"signs covering 99%": signs99, "monotone share": monotone_share(words[:6000]),
            "zero-sign start ratio": zero_sign(words)}


def list_like(plain_words, lang_name):
    if not lang_name.startswith("latin"):
        prose = lang(lang_name)
        return {"prose found": found_share(plain_words, prose.vocab), "catalogue found": None,
                "function share": sum(w in set(prose.top) for w in plain_words) / max(1, len(plain_words)),
                "note": "the shelf has a catalogue for Latin only"}
    prose, cat = lang("latin_1484_travel"), lang(CATALOGUE)
    return {"prose found": found_share(plain_words, prose.vocab),
            "catalogue found": found_share(plain_words, cat.vocab),
            "function share": sum(w in set(prose.top) for w in plain_words) / max(1, len(plain_words))}


def procedure_like(frozen):
    return {"M10 near copies": frozen.get("M10"), "M2 word tie": frozen.get("M2"), "M3 sign tie": frozen.get("M3")}


__all__ = ["number_like", "list_like", "procedure_like", "monotone_share", "zero_sign", "MIN_LEN", "flat"]
