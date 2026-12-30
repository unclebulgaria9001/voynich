"""How likely each word of the Voynich manuscript is, and what follows it. Worked out from the published word model only; opens no typed copy.

    python -X utf8 -I src/word_likelihood.py       # weights/word_weights.csv + weights/model.json -> weights/likelihood.json

A word is a number: 1 is the commonest. No word has a meaning here.
"""
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent / "weights"

if __name__ == "__main__":
    M = json.loads((HERE / "model.json").read_text(encoding="utf-8"))
    W = list(csv.DictReader((HERE / "word_weights.csv").open(encoding="utf-8", newline="")))
    total = M["counts"]["words"]
    uses = {int(r["word number"]): int(r["uses"]) for r in W}
    rows = [[n, u, round(u / total, 5), round(-math.log2(u / total), 2), float(r["line start"] or 0), float(r["line end"] or 0), float(r["paragraph start"] or 0), float(r["clumped"] or 0), float(r["comes back"] or 0)]
            for r, (n, u) in zip(W, uses.items())]
    links = [[a, b, seen, chance, round(seen / uses[a], 3), round(seen / uses[b], 3)] for a, b, seen, chance, _j in sorted(M["graphs"]["two"]["links"], key=lambda x: -x[2] / uses[x[0]])]
    head = {
        "what": "How likely each word of the manuscript is, and how likely one word is after another. For an AI to read. Nobody can read this book; no word has a meaning here.",
        "words counted": total,
        "word columns": ["word number", "uses", "likelihood", "surprise in bits", "line start", "line end", "paragraph start", "clumped", "comes back"],
        "columns explained": "likelihood is uses over all words counted. One bit more surprise is half as likely. The last five are copied from word_weights.csv and explained in README.md here.",
        "link columns": ["first", "next", "seen", "by chance", "share of the first word's uses that have this next word", "share of the next word's uses that have this first word"],
        "links explained": "Only the links over chance among the 150 commonest words, spaces as typed. The shares are a little low, because a use at the end of a line has no next word.",
        "compare": "In a Latin history of the same page shape, 'populi' is followed by 'romani' every time. Here no common word is tied that tightly to the next.",
    }
    top = max(x[4] for x in links)
    head["strongest tie"] = f"the most a next word ever reaches here is {top}"
    text = json.dumps(head, ensure_ascii=False, indent=1)[:-2] + ',\n "words": [\n  ' + ",\n  ".join(json.dumps(r) for r in rows) + '\n ],\n "next word": [\n  ' + ",\n  ".join(json.dumps(r) for r in links) + "\n ]\n}\n"
    json.loads(text)
    (HERE / "likelihood.json").write_text(text, encoding="utf-8", newline="\n")
    print(len(rows), "words,", len(links), "links; strongest", links[0], "| ten commonest hold", round(sum(r[2] for r in rows[:10]), 3))
