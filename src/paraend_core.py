"""PARAEND: shared parts. How paragraphs end - the layout, the pouring and the statistics.

Rule for this whole family of files: the real manuscript is read ONLY for layout facts that do not involve the
last line of a paragraph. real_layout() below is the one place that touches the manuscript. For each paragraph it
keeps: the section, the number of lines, and the width (in signs) and word count of every line EXCEPT the last.
The last line is seen only as "a line with words in it" so that the line count is right. Its words, its length
and its word count are never read, stored or printed.

Widths are in signs: a word is as wide as its signs (src/loader.py glyphs(): ch, sh, cth ... count as one), and a
space between words counts as one sign. For the books, a word is as wide as its letters.

Pouring ("the text simply runs out"): words from a stream are laid into a paragraph's lines, word by word, a word
going onto the next line when it would pass the line's room (capacity). The paragraph stops when its total
length (drawn in advance, from a smooth curve) is used up.
"""
import math
import random
import re
import statistics as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, glyphs, load  # noqa: E402

SP = 1.0   # a space is as wide as one sign
OUT = ROOT / "results" / "paraend"
GROUPS = {"plant": {"herbal"}, "star": {"stars"}, "bathing": {"balneological"}}


def group_of(section):
    for g, s in GROUPS.items():
        if section in s:
            return g
    return "other"


def vwidth(word):
    return len(glyphs(word))


def line_width(widths):
    return sum(widths) + SP * max(len(widths) - 1, 0)


# ---------------------------------------------------------------- the one place the manuscript is read

def real_layout(which="open", reason=None):
    """Paragraphs as the reviewer cut them (split at the paragraph-end mark, page by page, paragraph lines with
    words only). Returns a list of dicts: group, n (lines), nonfinal (list of line widths in signs, all lines
    but the last), nonfinal_words (words per line, same lines), word_widths (widths of every word on those lines).
    The last line's content is NOT read: only `bool(line.words)` is used to keep the line count right."""
    pages = load(which=which, reason=reason) if which != "open" else load()
    paras = []
    for p in pages:
        lines = [l for l in p.lines if l.kind[0] == "P" and l.words]   # existence check only
        cur = []
        for l in lines:
            cur.append(l)
            if l.ends_paragraph:
                body = cur[:-1]                    # every line but the last; cur[-1] is never opened
                ww = [[vwidth(w) for w in x.words] for x in body]
                paras.append({"group": group_of(p.section), "page": p.name, "n": len(cur),
                              "nonfinal": [line_width(w) for w in ww],
                              "nonfinal_words": [len(w) for w in ww],
                              "word_widths": [v for w in ww for v in w]})
                cur = []
    return paras


# ---------------------------------------------------------------- word streams

def book_words(path):
    """Words of a book as widths (letters per word). Tokens with no letter are dropped."""
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    toks = [t for t in re.findall(r"\S+", text) if re.search(r"[^\W\d_]", t)]
    return [len(t) for t in toks]


def eva_words(path):
    """Words of a made-up EVA text (no message) as widths in signs. Lines starting with # are skipped."""
    out = []
    for line in Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("#"):
            continue
        for t in re.split(r"[\s.,]+", line):
            if t:
                out.append(vwidth(t))
    return out


class Stream:
    """An endless stream of word widths: start at a random place, wrap round at the end."""

    def __init__(self, widths, rng):
        self.w = widths
        self.i = rng.randrange(len(widths))

    def next(self):
        v = self.w[self.i]
        self.i = (self.i + 1) % len(self.w)
        return v


# ---------------------------------------------------------------- capacities and lengths

def capacities(para, mean_slot, rng):
    """Room on each line of the paragraph, in the manuscript's sign units.
    A non-final line holds what was written plus part of one more word-and-space (the next word did not fit),
    so room = written width + U * mean_slot, U uniform 0..1. The last line gets the room of the line above it
    (lines narrowed by a drawing tend to come in runs, and the last line's own width may not be used)."""
    caps = [w + rng.random() * mean_slot for w in para["nonfinal"]]
    return caps + [caps[-1]]


def pour(caps, total, stream, scale=1.0, extend=True):
    """Lay words into lines of room caps[i]*scale until `total` (in the stream's units) is used up.
    The paragraph ends with the word during which the total is reached. If more lines are needed than caps
    gives, the rooms are reused in turn (extend=True). Returns a list of lines, each a list of word widths."""
    lines, cur, used, i = [], [], 0.0, 0
    while True:
        w = stream.next()
        room = caps[min(i, len(caps) - 1) if not extend else i % len(caps)] * scale
        need = w if not cur else line_width(cur) + SP + w
        if cur and need > room:
            lines.append(cur)
            cur, i = [], i + 1
        cur.append(w)
        used += w + SP
        if used >= total:
            lines.append(cur)
            return lines


# ---------------------------------------------------------------- statistics (the same ones the plan uses)

def para_stats(lines):
    """Statistics of one finished paragraph (lines = list of lists of word widths). Needs 3 or more lines.
    k: words on the last line; fill: last line width / middle (median) width of the other lines;
    pen: penultimate width / middle width of the lines before it."""
    widths = [line_width(l) for l in lines]
    body = widths[:-1]
    med = st.median(body)
    ref = st.median(widths[:-2])
    return {"k": len(lines[-1]), "fill": widths[-1] / med if med else 0.0,
            "pen": widths[-2] / ref if ref else 1.0, "L": st.median(len(l) for l in lines[:-1])}


def summary(stats):
    n = len(stats)
    if not n:
        return {"n": 0}
    fills = [s["fill"] for s in stats]
    return {"n": n,
            "one": sum(s["k"] == 1 for s in stats) / n,
            "two": sum(s["k"] == 2 for s in stats) / n,
            "full": sum(s["fill"] >= 0.9 for s in stats) / n,
            "over": sum(s["fill"] > 1.1 for s in stats) / n,
            "short": sum(s["fill"] < 0.2 for s in stats) / n,
            "fill_mean": sum(fills) / n,
            "fifths": [sum(min(int(f * 5), 5) == k for f in fills) / n for k in range(6)],
            "pen_log": sum(math.log(max(s["pen"], 1e-3)) for s in stats) / n,
            "pen_over": sum(s["pen"] > 1.15 for s in stats) / n,
            "reviewer_expect_one": sum(1 / s["L"] for s in stats) / n}


def mean_slot_ms(paras):
    ww = [v for p in paras for v in p["word_widths"]]
    return sum(ww) / len(ww) + SP


def stream_scale(stream_widths, paras):
    """Factor that turns manuscript sign room into the stream's units, so a stream word takes the same share of a
    line as an average manuscript word does (keeps words per line the same)."""
    return (sum(stream_widths) / len(stream_widths) + SP) / mean_slot_ms(paras)


def kde_sampler(paras, group, mean_slot, rng, bw_lines=1.0):
    """A smooth curve for paragraph length (in sign units), fitted to NON-FINAL lines only.
    Each real paragraph gives A = sum of its non-final line widths + half a typical line (the last line is
    unknown, so it is put at half, the middle of what it could be). The curve is these points smoothed with a
    bell of width bw_lines x the typical line width, so where a paragraph's text stops inside a line comes from
    the smoothing, not from any real last line."""
    pts, lw = [], []
    for p in paras:
        if p["group"] != group and group != "all":
            continue
        if p["nonfinal"]:
            m = st.median(p["nonfinal"]) + mean_slot / 2
            lw.append(m)
        else:
            continue
        pts.append(sum(p["nonfinal"]) + len(p["nonfinal"]) * mean_slot / 2 + m / 2)
    h = bw_lines * st.median(lw)

    def draw():
        while True:
            v = rng.choice(pts) + rng.gauss(0, h)
            if v > 1:
                return v
    return draw
