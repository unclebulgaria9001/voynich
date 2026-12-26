"""A leak-reduced shelf for the blind benchmark run: each comparison book's SECOND half only.

    python -I src/any_shelf2.py

The benchmark texts were made from the books in data/compare. The first-look shelf word lists
(data/compare/*.train.txt) are "the rest of the book" after the first 38,000 words, so they may
contain the very passages a test text was cut from. Here each book is joined back in reading order
(<name>.txt then <name>.train.txt) and only its second half is kept, as data/shelf2/<name>.train.txt,
so that any_first_look.py (with COMPARE pointed here) and the any_* checks learn letter and word
statistics from the second half only. The FIRST half is used only to make calibration controls.

This lowers the leak; it cannot remove it. If a test text was cut from a book's second half, the
shelf still holds its words. The reading order of the two files is assumed from make_compare_texts.py
(first 38,000 words kept as the test part, the rest as training).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT  # noqa: E402

COMPARE = ROOT / "data" / "compare"
SHELF2 = ROOT / "data" / "shelf2"
BOOKS = ["latin_1484_travel", "italian_1350s_chronicle", "german_1464_building", "hebrew_1204_philosophy",
         "finnish_1849_verse", "latin_1753_catalogue"]


def book_words(name):
    words = (COMPARE / f"{name}.txt").read_text(encoding="utf-8").split()
    train = COMPARE / f"{name}.train.txt"
    if train.exists():
        words += train.read_text(encoding="utf-8").split()
    return words


def halves(name):
    w = book_words(name)
    return w[:len(w) // 2], w[len(w) // 2:]


def main():
    SHELF2.mkdir(parents=True, exist_ok=True)
    info = {}
    for name in BOOKS:
        first, second = halves(name)
        lines = [" ".join(second[i:i + 15]) for i in range(0, len(second), 15)]
        (SHELF2 / f"{name}.train.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        info[name] = {"book words": len(first) + len(second), "second half words": len(second)}
    (SHELF2 / "README.json").write_text(json.dumps(info, indent=1), encoding="utf-8", newline="\n")
    print(json.dumps(info, indent=1))


if __name__ == "__main__":
    main()
