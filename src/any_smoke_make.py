"""Make the three smoke-test texts for any_first_look.py, from a comparison text already in data/compare.

    python -I src/any_smoke_make.py            # writes data/any/smoke/*.txt and their held-back splits

- latin_plain.txt     the first 12,000 words of latin_1484_travel.txt, in its own lines, 30 lines to a page
- latin_subst.txt     the same, every letter swapped for another sign by one fixed key (controls.substitution)
- latin_shuffled.txt  the same, every letter moved to a random place in the text (word lengths and lines kept)
- latin_1753_plain.txt a second, harder plain-Latin check: a 1753 plant catalogue (a different book from the
                       shelf's Latin), same layout

The key of the substitution is saved beside it (latin_subst.key.json) so the solved text can be checked.
"""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import controls as c  # noqa: E402
from any_loader import SPLIT_DIR, set_aside  # noqa: E402
from loader import ROOT  # noqa: E402

OUT = SPLIT_DIR / "smoke"
WORDS, PER_PAGE, SEED = 12000, 30, 7


def lines_of(name):
    rows, total = [], 0
    for line in (ROOT / "data/compare" / f"{name}.txt").read_text(encoding="utf-8").splitlines():
        words = line.split()
        if not words:
            continue
        rows.append(words)
        total += len(words)
        if total >= WORDS:
            break
    return rows


def write(name, rows):
    out = []
    for i, words in enumerate(rows):
        if i % PER_PAGE == 0:
            out.append(f"#page p{i // PER_PAGE + 1}")
        out.append(" ".join(words))
    path = OUT / f"{name}.txt"
    path.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    return path


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = lines_of("latin_1484_travel")
    paths = [write("latin_plain", rows)]
    words = [w for r in rows for w in r]
    coded, key = c.substitution(words, SEED)
    it = iter(coded)
    paths.append(write("latin_subst", [[next(it) for _ in r] for r in rows]))
    (OUT / "latin_subst.key.json").write_text(json.dumps(key, indent=1), encoding="utf-8", newline="\n")
    letters = list("".join(words))
    random.Random(SEED).shuffle(letters)
    at, shuffled = 0, []
    for r in rows:
        line = []
        for w in r:
            line.append("".join(letters[at:at + len(w)]))
            at += len(w)
        shuffled.append(line)
    paths.append(write("latin_shuffled", shuffled))
    paths.append(write("latin_1753_plain", lines_of("latin_1753_catalogue")))
    for p in paths:
        set_aside(p, share=0.2, seed=1, force=True)
        print("made", p)


if __name__ == "__main__":
    main()
