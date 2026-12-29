"""Which words are drawn with flair? A description of the open pages, not a test and not a reading.

    python -I src/flair_words.py       # -> weights/flair.json; then src/word_page.py puts it into the word model

Three records are put side by side, and no typed word is saved, only its number in the word model:
    drawn    two AI lookers, each alone, said from photographs how the first letter of a paragraph is drawn (results/flair/RULES.md)
    pages    the same lookers counted other fancy letters in the top lines, for each page
    signs    the typist wrote a rare sign, which is not in the common alphabet

Tried and dropped: the size of a word's ink in Ryan Allen's glyph map. It saw 3 of 55 stretched letters, and most words it called tall were boxes
that ran over two lines of writing. Also dropped: long tails at line ends. The two lookers' counts did not go together at all (-0.05).
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import book  # noqa: E402
import runlog  # noqa: E402
import word_weights as ww  # noqa: E402

ROOT = runlog.ROOT
WHY = "which words are drawn with flair, for the word model; a description, not a test"
SIGN = re.compile(r"cth|ckh|cph|cfh|ch|sh|.", re.S)
TALL = {"p": "p", "cph": "p", "f": "f", "cfh": "f", "t": "t", "cth": "t", "k": "k", "ckh": "k"}
PAIRS = (("f1", "f2"), ("f3", "f4"))


def looked():
    """{(page, paragraph): shape both lookers gave}, "not agreed" where they differ or one called it rough. Only pages where the counts matched."""
    merged, seen = json.loads((ROOT / "results/flair_merged.json").read_text(encoding="utf-8"))["letters"]["paragraphs"], {}
    for a, b in PAIRS:
        A, B = (json.loads((ROOT / f"results/flair/{x}.json").read_text(encoding="utf-8")) for x in (a, b))
        for photo in A:
            page = "f" + re.sub(r"^\d+_|\.jpg$", "", photo)
            for n, (x, y) in enumerate(zip(A[photo]["paragraphs"], B[photo]["paragraphs"]), 1):
                u, v = (z["shape"].strip().lower() for z in (x, y))
                seen[a + b, page, n] = u if u == v and "rough" not in (x["conf"], y["conf"]) and u != "cannot see" else "not agreed"
    return {(p["page"], p["n"]): seen[p["pair"], p["page"], p["n"]] for p in merged}


def openers(pages):
    """[(page, paragraph number, first word)], numbered as in src/flair_structure.py."""
    out = []
    for p in pages:
        n = 0
        for l in p.lines:
            if l.kind[0] == "P" and l.words and (l.starts_paragraph or not n):
                n += 1
                out.append((p.name, n, l.words[0]))
    return out


def top_lines():
    """[page, how many other letters in the top lines of paragraphs are stretched, doubled or ornate, as each looker counted them]."""
    out = []
    for pair in PAIRS:
        A, B = (json.loads((ROOT / f"results/flair/{x}.json").read_text(encoding="utf-8")) for x in pair)
        for photo in A:
            top = [sum(p["line1_other"] for p in X[photo]["paragraphs"] if isinstance(p["line1_other"], int)) for X in (A, B)]
            out.append(["f" + re.sub(r"^\d+_|\.jpg$", "", photo), *top])
    return out


def main():
    with runlog.start(kind="exploration", reason=WHY, seed=0) as run:
        ask = dict(purpose="exploration", why=WHY, pages="open", copy="ZL3b", line_kinds="all", loose_text=False)
        pages = book.read(**ask, spaces="split", give="words")
        order = Counter(w for p in pages for l in p.lines for w in l.words if w and "?" not in w)
        number = {w: i for i, w in enumerate((w for w in sorted(order, key=lambda w: (-order[w], w)) if order[w] >= ww.LEAST), 1)}
        lines = {f"{p.name}.{l.number}": l for p in pages for l in p.lines}
        name = lambda w: number.get(w, "rare")  # noqa: E731
        shape = looked()
        res = {"columns": {"openers": ["page", "paragraph", "first word", "its first sign as typed", "how that sign is drawn", "the same word without that sign"],
                           "rare signs": ["place", "word", "alone or in a word"],
                           "pages": ["page", "other fancy letters in top lines, looker 1", "looker 2"]},
               "openers": [], "rare signs": [], "pages": top_lines()}
        for page, n, w in openers(pages):
            s = SIGN.findall(w)
            rest = "".join(s[1:])
            res["openers"].append([page, n, name(w), TALL.get(s[0], "other") if "?" not in w else "?", shape.get((page, n), "not looked at"),
                                   None if s[0] not in TALL or not rest else number.get(rest) or ("rare" if rest in order else "not a word")])
        for line, l in lines.items():
            for n, w in enumerate(l.words, 1):
                if any(ord(c) >= 0xE000 for c in w):
                    res["rare signs"].append([f"{line}.w{n}", name(w), "alone" if len(SIGN.findall(w)) == 1 else "in a word"])
        run.result("weights/flair.json").write_text(re.sub(r"(?<=\]), (?=\[)", "," + chr(10) + "  ", json.dumps(res)) + chr(10), encoding="utf-8", newline="")
        return res


if __name__ == "__main__":
    r = main()
    print(len(r["openers"]), "openers", len(r["rare signs"]), "rare signs", Counter(x[4] for x in r["openers"]))
    print("without the first tall sign", Counter(x[5] if isinstance(x[5], str) or x[5] is None else "a listed word" for x in r["openers"]))
    t = np.array([x[1:] for x in r["pages"] if all(isinstance(v, int) for v in x[1:])], float)
    print("pages", len(t), "sums", t.sum(0), "the two lookers go together (1 is fully): %.2f" % np.corrcoef(t.T)[0, 1])
