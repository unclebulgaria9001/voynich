"""Round 17, family D, a check on plain texts only (no Voynich text): does an alphabet's ORDER predict how common its
letters are, or how often they start or end words? If not, a string of signs being "an ordered alphabet" makes no
fixed, testable prediction about the text, which is one reason family D is fixed at "cannot tell".

Reads the project's plain comparison texts in data/compare (Latin 1484, Italian 1350s, German 1464).

    python -I src/wheel_alphabet.py
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT

TEXTS = {"latin": "latin_1484_travel.txt", "italian": "italian_1350s_chronicle.txt", "german": "german_1464_building.txt"}
ALPHABET = "abcdefghiklmnopqrstuxyz"           # the Latin alphabet as usually listed in the period (no j, v, w)


def spearman(a, b):
    ra = np.argsort(np.argsort(a))
    rb = np.argsort(np.argsort(b))
    return float(np.corrcoef(ra, rb)[0, 1])


def main():
    out = {}
    for lang, f in TEXTS.items():
        text = (ROOT / "data/compare" / f).read_text(encoding="utf-8", errors="ignore").lower()
        text = text.replace("j", "i").replace("v", "u").replace("w", "uu")
        words = re.findall(r"[a-z]+", text)
        allc = Counter(c for w in words for c in w)
        first = Counter(w[0] for w in words)
        last = Counter(w[-1] for w in words)
        pos = list(range(len(ALPHABET)))
        out[lang] = {k: round(spearman(pos, [-c[x] for x in ALPHABET]), 3)
                     for k, c in (("all letters", allc), ("first letters", first), ("last letters", last))}
    res = {"what": "rank correlation of alphabet position with commonness rank (positive = earlier letters commoner)",
           "alphabet": ALPHABET, "results": out}
    (ROOT / "results/wheel_alphabet.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
