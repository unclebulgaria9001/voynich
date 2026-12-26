"""Leak-free shelf (language models) for the second version of the mystery-text checks: data/shelf3/.

    python -I src/any2_shelf.py

Rule (SKILLS-FIX.md, item 7): a language model may only be built from a book that is NOT the source of any
benchmark text, where the repository has such a book. What data/ holds (checked 2026-12-26):

| Language | Benchmark source book (data/compare) | Other book in data/ | Used here |
|---|---|---|---|
| German | Tucher, Baumeisterbuch (1464) | Copiale cipher plaintext, 1700s (data/copiale/raw/copiale-deciphered.txt) | Copiale only |
| Latin | Fabri, Evagatorium (1480s); Linnaeus 1753 catalogue | none | Fabri training part, first 15,000 words dropped |
| Italian | Villani, Cronica | none | Villani training part, first 15,000 words dropped |
| Hebrew | Guide for the Perplexed (Ibn Tibbon) | none | training part, first 15,000 words dropped |
| Finnish | Kalevala | none | training part, first 15,000 words dropped |
| (English) | none | Culpeper's herbal, Forme of Cury, Anglo-Saxon dictionary | not used: not a benchmark language |

"Training part" = data/compare/<name>.train.txt, the part of the book after the first 38,000 words
(make_compare_texts.py). A test text cut near the end of the first part may run on into the training part, so the
first 15,000 words of it are dropped as a margin. **This is a weakness**: for Latin, Italian, Hebrew and Finnish the
model still comes from the very book the test texts were cut from (other passages of it).

There is no list or catalogue model at all: the only catalogue in data/ (Linnaeus) is a benchmark source. The list
check in any2_checks.py works from the reading alone (function words, repeated short abbreviations).
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT  # noqa: E402

COMPARE = ROOT / "data" / "compare"
COPIALE = ROOT / "data" / "copiale" / "raw" / "copiale-deciphered.txt"
SHELF3 = ROOT / "data" / "shelf3"
MARGIN = 15000
LANGS = ["latin", "italian", "german", "hebrew", "finnish"]
FROM_COMPARE = {"latin": "latin_1484_travel", "italian": "italian_1350s_chronicle",
                "hebrew": "hebrew_1204_philosophy", "finnish": "finnish_1849_verse"}


def letters_only(text):
    """Same cleaning as make_compare_texts.letters_only: lower case, accents dropped, non-letters are gaps."""
    text = text.replace("ß", "ss").replace("æ", "ae").replace("œ", "oe").replace("Æ", "ae").replace("Œ", "oe")
    text = unicodedata.normalize("NFD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return "".join(c if c.isalpha() else " " for c in text).split()


def copiale_words(path=COPIALE):
    keep = []
    for raw in Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        if raw.strip().startswith("##"):
            continue
        line = re.sub(r"\*[^*]*\*", " ", raw)          # logograms such as *o*, *tri..*
        keep.append(line)
    return letters_only(" ".join(keep))


def shelf_words(lang):
    if lang == "german":
        return copiale_words(), "data/copiale/raw/copiale-deciphered.txt (whole; not a benchmark source)"
    name = FROM_COMPARE[lang]
    words = (COMPARE / f"{name}.train.txt").read_text(encoding="utf-8").split()
    return words[MARGIN:], f"data/compare/{name}.train.txt minus its first {MARGIN} words (benchmark source book)"


def main():
    SHELF3.mkdir(parents=True, exist_ok=True)
    info = {}
    for lang in LANGS:
        words, src = shelf_words(lang)
        lines = [" ".join(words[i:i + 15]) for i in range(0, len(words), 15)]
        (SHELF3 / f"{lang}.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        info[lang] = {"words": len(words), "source": src,
                      "leak-free": lang == "german"}
    info["_note"] = ("Built by src/any2_shelf.py. Only German comes from a book that is not a benchmark source. "
                     "No catalogue model: the only catalogue in data/ is a benchmark source.")
    (SHELF3 / "README.json").write_text(json.dumps(info, indent=1), encoding="utf-8", newline="\n")
    print(json.dumps(info, indent=1))


if __name__ == "__main__":
    main()
