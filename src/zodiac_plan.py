"""Zodiac crib test: write the frozen plan to results/zodiac_plan.json (settings, crib lists, counts, test count,
and the SHA-256 of the code the real run will use). Reads no word of any real page: only the crib lists and
results/zodiac_structure.json (counts and lengths).

    python -I src/zodiac_plan.py
"""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from zodiac_core import (ALPHA, FAMILIES, MIN_SIGNS, N_RUNS, N_SIGN_SHUFFLES, N_WORD_SHUFFLES, POWER_NEEDED,
                         SECOND_PAGE, SEED, SIGN_CHECK, SLOTS, UNITS)
from zodiac_cribs import (LANGUAGES, MERGE_CLASSES, MIN_LETTERS, MIN_SKELETON, OPEN_PAGES, PLANET_TWIN, SIGNS,
                          family_names, table)

ROOT = Path(__file__).resolve().parent.parent
CODE = ("src/zodiac_real.py", "src/zodiac_core.py", "src/zodiac_cribs.py", "src/loader.py")


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def main():
    structure = json.loads((ROOT / "results/zodiac_structure.json").read_text(encoding="utf-8"))
    counts = {}
    for lang in LANGUAGES:
        counts[lang] = {}
        for slot in SLOTS:
            counts[lang][slot] = {"a": len(family_names(lang, slot, "a")), "b": len(family_names(lang, slot, "b")),
                                  "c (most over the 8 merge classes)":
                                      max(len(family_names(lang, slot, "c", m)) for m in MERGE_CLASSES)}
    pages = {p: {"sign": OPEN_PAGES[p], "label lines": v["label lines"], "label words": v["label words"],
                 "ring words": v["ring words (all non-label words)"]} for p, v in structure["pages"].items()}
    out = {
        "frozen": "26 December 2026, before any crib search on a real page",
        "open zodiac pages": pages,
        "held-back zodiac pages (never loaded)": structure[
            "held-back zodiac pages (names from data/holdout.json only, never loaded)"],
        "signs on open pages": list(SLOTS),
        "totals": {"label words": sum(v["label words"] for v in pages.values()),
                   "label lines": sum(v["label lines"] for v in pages.values()),
                   "ring words": sum(v["ring words"] for v in pages.values())},
        "languages": list(LANGUAGES), "families": {"a": "one sign for one letter, the same on every page",
                                                   "b": "the same, vowels (a e i o u y) not written",
                                                   "c": "the same as a, one class of letters may share a sign"},
        "merge classes for family c": ["".join(m) for m in MERGE_CLASSES],
        "units": {"labels": "label words, plus each label line of 2 or more words joined",
                  "all": "labels as above plus every ring (circle) word"},
        "name rules": {"shortest name, families a and c": MIN_LETTERS, "shortest consonant skeleton, family b":
                       MIN_SKELETON, "normalising": "lower case, accents off, letters only, j -> i, v -> u "
                       "(family b: j and v are consonants, then written i and u)"},
        "score": "1000 + letters fixed for each sign matched (5 possible; the two Aries pages count as one sign), "
                 f"+{SECOND_PAGE} if the second Aries page matches too; one table for all pages; each name used once "
                 "(except that the two Aries pages may share one)",
        "main null": f"{N_WORD_SHUFFLES} shuffles moving words between the six pages, only between places holding a "
                     "word of the same length class (2 or less, 3, 4, 5, 6, 7, 8 or more), labels with labels, ring "
                     "with ring; p = (1 + shuffles scoring at least the real score) / (1 + shuffles)",
        "check null": f"{N_SIGN_SHUFFLES} shuffles giving each open sign a wrong sign (never itself or the sign "
                      "sharing its ruling planet), distinct signs, from all 12",
        "planet twins": {k: v for k, v in PLANET_TWIN.items() if v},
        "counted runs": N_RUNS, "test count on the real book": N_RUNS,
        "pass marks": {"Holm family error rate on the main null's p": ALPHA,
                       "first Holm step": round(ALPHA / N_RUNS, 6),
                       "check null p at most": SIGN_CHECK,
                       "signs matched at least": MIN_SIGNS,
                       "planted power with names on all pages at least": POWER_NEEDED,
                       "planted false alarms per run at most": round(0.1 / N_RUNS, 5)},
        "verdicts": {"lead": "a run passes Holm, its check null p <= 0.05, its table fits >= 3 signs, and the "
                             "planted proof for its family and unit has power >= 0.6 with acceptable false alarms",
                     "cannot tell": "no lead, and either some run passes Holm but fails another rule, or no run "
                                    "comes from a family and unit the planted proof says can see a name",
                     "nothing": "otherwise"},
        "seed": SEED,
        "names per sign (counts) on the open pages' signs": counts,
        "crib lists after normalising": table(),
        "real run command": "python -I src/zodiac_real.py",
        "real run needs": "results/zodiac_go.txt (not created by the plan), results/zodiac_planted.json",
        "sha256 of the code the real run uses": {c: sha(c) for c in CODE},
    }
    (ROOT / "results/zodiac_plan.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("totals", "counted runs", "pass marks", "sha256 of the code the real run uses")},
                     indent=1))
    print(json.dumps(counts["latin"]))


if __name__ == "__main__":
    main()
