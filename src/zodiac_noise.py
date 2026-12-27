"""Zodiac crib test, step 0b: how often do the two typed copies disagree? This sets the noise rate for the planted proof.

Compares the Zandbergen-Landini copy with the Takahashi copy, line by line, on OPEN pages that are NOT zodiac pages
(so the zodiac pages' content is never looked at). Counts only.

    python -I src/zodiac_noise.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import IT, ROOT, glyphs, load


def main():
    zl = {p.name: p for p in load() if p.section != "zodiac"}
    it = {p.name: p for p in load(IT) if p.section != "zodiac" and p.name in zl}
    words = words_diff = 0
    signs = signs_diff = 0
    len_diff = 0
    lines_used = 0
    for name, p2 in it.items():
        l1 = {l.number: l for l in zl[name].lines}
        for l in p2.lines:
            a = l1.get(l.number)
            if a is None or len(a.words) != len(l.words) or not l.words:
                continue
            lines_used += 1
            for w1, w2 in zip(a.words, l.words):
                g1, g2 = glyphs(w1), glyphs(w2)
                words += 1
                words_diff += w1 != w2
                if len(g1) != len(g2):
                    len_diff += 1
                    continue
                signs += len(g1)
                signs_diff += sum(x != y for x, y in zip(g1, g2))
    out = {"pages compared": len(it), "lines with the same word count": lines_used, "words compared": words,
           "share of words that differ at all": round(words_diff / words, 4),
           "share of words whose length in signs differs": round(len_diff / words, 4),
           "share of signs that differ, in words of equal length": round(signs_diff / signs, 4),
           "note": "Disagreement between two copies is roughly the sum of both copies' errors, so it is a generous "
                   "(high) guess at one copy's error rate. Lines whose word counts differ were skipped, so space "
                   "disagreements are under-counted."}
    (ROOT / "results/zodiac_noise.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
