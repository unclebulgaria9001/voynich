"""PARAEND control: a real manuscript typed with its own line breaks - the Copiale cipher (18th century, German
plaintext enciphered sign by sign and written out by hand). Does a real scribe of a fixed, enciphered text avoid
one-word last lines?

    python -I src/paraend_copiale.py data/copiale/raw/copiale-deciphered.txt

The solvers' plaintext file keeps the manuscript's own lines, one document line per text line (1,819 lines, the
same count as the cipher transcription, page markers in the same places). The cipher is letter for letter, so a
plaintext line's letters stand for the width of the cipher line.

Where does a paragraph end? The file has no paragraph mark. To avoid the circular choice ("a short line is a
paragraph end"), an end is taken as: a line whose last token is the full stop "." AND whose two lines before do
not end in "." (so the paragraph has 3 or more lines, and stacked one-line headings are left out). Length plays
no part in choosing the ends. Expected rates come from pouring Copiale's own words into the same paragraphs
(same line counts, room from each paragraph's own non-final lines), exactly as for the manuscript.

Untrusted download: read only with python -I, path passed as an argument. Writes results/paraend/copiale.json.
"""
import json
import random
import statistics as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paraend_core import OUT, SP, Stream, line_width, para_stats, summary  # noqa: E402
from paraend_sim import pour_cond  # noqa: E402


def read(path):
    pages, cur = [], []
    for raw in Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        s = raw.strip()
        if s.startswith("##"):
            if "PAGE" in s and cur:
                pages.append(cur)
                cur = []
            continue
        if not s:
            continue
        cur.append(s.split())
    if cur:
        pages.append(cur)
    return pages


def width(tok):
    return len(tok)


def main(path):
    pages = read(path)
    paras = []          # (lines as token lists)
    for pg in pages:
        start = 0
        for i, toks in enumerate(pg):
            if toks and toks[-1] == ".":
                if i - start >= 2 and all(pg[j][-1] != "." for j in range(start, i)):
                    paras.append(pg[start:i + 1])
                start = i + 1
    def wl(line):   # word widths, the full stop and colons riding on the word before
        return [width(t) for t in line if t not in (".", ":", ",")]
    real = []
    for P in paras:
        lines = [wl(l) for l in P]
        if any(not l for l in lines):
            continue
        real.append(lines)
    obs = summary([para_stats(l) for l in real])
    # expected: pour Copiale's own words (non-final lines of these paragraphs) into the same paragraphs
    words = [w for P in real for l in P[:-1] for w in l]
    slot = sum(words) / len(words) + SP
    exp = []
    for r in range(200):
        rng = random.Random(r)
        stream = Stream(words, rng)
        S = []
        for P in real:
            caps = [line_width(l) + rng.random() * slot for l in P[:-1]]
            caps.append(caps[-1])
            S.append(para_stats(pour_cond(caps, len(P), stream, 1.0, rng)))
        exp.append(summary(S))
    E = {k: st.mean(e[k] for e in exp) for k in ("one", "two", "full", "fill_mean", "pen_log", "pen_over")}
    sd = {k: st.pstdev([e[k] for e in exp]) for k in ("one", "two", "full", "pen_log")}
    res = {"source": "Copiale cipher, solvers' plaintext with the manuscript's own lines (see data/copiale/README.md)",
           "lines": sum(len(p) for p in pages), "pages": len(pages),
           "paragraphs_3plus_lines_found": len(real),
           "words_per_nonfinal_line_median": st.median(len(l) for P in real for l in P[:-1]),
           "observed": obs, "expected_free_pour": E, "expected_spread": sd,
           "one_word_count": round(obs["one"] * obs["n"]), "one_word_expected": round(E["one"] * obs["n"], 1),
           "two_word_count": round(obs["two"] * obs["n"]), "two_word_expected": round(E["two"] * obs["n"], 1)}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "copiale.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
