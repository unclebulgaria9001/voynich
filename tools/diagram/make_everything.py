"""Draw docs/everything-tried.svg and docs/everything-tried.png from one layout.

One infographic: everything tried on the Voynich manuscript, and what we know
now. It reuses the Canvas, fonts and colours of make_diagram.py, so both
pictures share one look.

Facts come from README.md ("Where things stand, 31 December 2026" and
"Where things stood, 29 December 2026"), HIDING-PLACES.md, TRIED.csv,
TESTS-LEDGER.md, OBJECTIVE.md, ROUND65-RESULT.md, ROUNDS68-76.md,
NEXT-ROUNDS.md and SOURCES.md, plus the results of 1 January 2027 that are
not yet written up in the repository. The counts in part 1 are worked out
from TRIED.csv when the script runs. No manuscript words or signs are shown.

Run:  python tools/diagram/make_everything.py
"""
import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_diagram import (  # noqa: E402
    CYAN, DARK, MAGENTA, PANEL, PANEL_EDGE, SOFT, W, WHITE, YELLOW,
    Canvas, arrow_right, wrap,
)

ROOT = Path(__file__).resolve().parents[2]
OUT_SVG = ROOT / "docs" / "everything-tried.svg"
OUT_PNG = ROOT / "docs" / "everything-tried.png"
TITLE = "Everything we tried, and what we know now"
SUBTITLE = "The Voynich manuscript, 1 January 2027. Not read. No word has a meaning."

FILL_A = "#1d275a"
FILL_B = "#10142a"
GAP = 22          # space between sections
PAD = 110         # room for the section number and title


# ---------- counts from TRIED.csv ----------

def tried_counts():
    rows = list(csv.DictReader(open(ROOT / "TRIED.csv", encoding="utf-8")))
    passed = {"yes": 0, "no": 0, "-": 0}
    lead = cannot = nothing = 0
    for r in rows:
        passed[r["passed (yes/no)"].strip()] = passed.get(r["passed (yes/no)"].strip(), 0) + 1
        t = r["result"].lower()
        if re.search(r"\bleads?\b", t) and not re.search(r"no leads?|0 leads|not a lead", t):
            lead += 1
        elif re.search(r"cannot tell|can.t tell", t):
            cannot += 1
        elif re.search(r"\bnothing\b|no key|not passed|did not pass|\bnone\b", t):
            nothing += 1
    return {
        "rows": len(rows), "yes": passed["yes"], "no": passed["no"], "nomark": passed["-"],
        "lead": lead, "cannot": cannot, "nothing": nothing,
        "other": len(rows) - lead - cannot - nothing,
    }


# ---------- shapes that carry the meaning as well as the colour ----------

def marker(c, kind, cx, cy, s=16):
    if kind == "ruled out":          # a cross
        c.line(cx - s, cy - s, cx + s, cy + s, YELLOW, 6)
        c.line(cx - s, cy + s, cx + s, cy - s, YELLOW, 6)
    elif kind == "nothing found":    # an empty ring
        c.circle(cx, cy, s, stroke=CYAN, sw=5)
    elif kind == "unlikely":         # a triangle pointing down
        c.poly([(cx - s, cy - s * 0.8), (cx + s, cy - s * 0.8), (cx, cy + s)], CYAN)
    elif kind == "no trace":         # a dashed ring
        c.circle(cx, cy, s, stroke=WHITE, sw=3, dash=(5, 4))
    elif kind == "open":             # a dashed square with a question mark
        c.rect(cx - s, cy - s, 2 * s, 2 * s, stroke=MAGENTA, sw=3, dash=(6, 4))
        c.text(cx, cy + s * 0.55, "?", int(s * 1.5), True, MAGENTA, "middle")
    elif kind == "lead":             # a triangle pointing up
        c.poly([(cx - s, cy + s * 0.8), (cx + s, cy + s * 0.8), (cx, cy - s)], YELLOW)
    elif kind == "running":          # a play arrow
        arrow_right(c, cx - s * 0.6, cy, CYAN, s)
    elif kind == "numbers":          # a small bar chart
        for i, hh in enumerate([0.8, 1.4, 1.0]):
            c.rect(cx - s + i * s * 0.75, cy + s - hh * s, s * 0.5, hh * s, fill=SOFT)


def section(c, top, num, title):
    """Draw the heading now; the panel is put behind it once its height is known."""
    idx = len(c.ops)
    c.circle(100, top + 48, 26, fill=CYAN)
    c.text(100, top + 58, str(num), 30, True, DARK, "middle")
    c.text(142, top + 60, title, 34, True, WHITE)
    return idx


def close_section(c, idx, top, bottom):
    c.ops.insert(idx, ("rect", 50, top, W - 100, bottom - top, PANEL, PANEL_EDGE, 2, 18, None))
    return bottom + GAP


def cards(c, y, items, cols=2, x0=90, x1=W - 90, size=21, head=24, gap=16, shape_w=64):
    """items: (marker kind, status word, heading, text). Returns the new y."""
    cw = (x1 - x0 - gap * (cols - 1)) / cols
    tw = cw - shape_w - 24
    rows = [items[i:i + cols] for i in range(0, len(items), cols)]
    for row in rows:
        laid = []
        for kind, word, a, b in row:
            ha = wrap(a, head, tw, True)
            hb = wrap(b, size, tw)
            laid.append((kind, word, ha, hb))
        h = max(14 + len(ha) * head * 1.2 + len(hb) * size * 1.25 + 8 for _, _, ha, hb in laid)
        h = max(h, 76)
        for j, (kind, word, ha, hb) in enumerate(laid):
            tx = x0 + j * (cw + gap)
            c.rect(tx, y, cw, h, fill=FILL_B, stroke=PANEL_EDGE, sw=2, rx=8)
            marker(c, kind, tx + shape_w / 2 + 2, y + 30, 14)
            c.text(tx + shape_w / 2 + 2, y + 66, word, 15, True, WHITE, "middle")
            yy = y + 12 + head
            for ln in ha:
                c.text(tx + shape_w + 8, yy, ln, head, True, WHITE)
                yy += head * 1.2
            for ln in hb:
                c.text(tx + shape_w + 8, yy + 2, ln, size, False, SOFT)
                yy += size * 1.25
        y += h + gap
    return y - gap


def build():
    n = tried_counts()
    c = Canvas()
    y = 78
    c.text(W / 2, y, TITLE, 52, True, WHITE, "middle")
    y += 46
    c.text(W / 2, y, SUBTITLE, 26, False, SOFT, "middle")
    y += 34

    # ---------- 1. the numbers ----------
    top = y
    idx = section(c, top, 1, "The numbers at a glance")
    tiles = [
        (f"{n['rows']}", "tries listed, one row each", "in our list of every test (TRIED.csv)"),
        ("5,726", "tests on the book, at least", "a floor, not a total (TESTS-LEDGER.md)"),
        ("226", "pages of writing", "26,548 places where one word follows another in a line"),
        ("about 25", "signs carry the text", "the single sign is the building block"),
    ]
    tw_, th_ = (W - 180 - 3 * 20) / 4, 146
    ty = top + 84
    for i, (big, lab, small) in enumerate(tiles):
        tx = 90 + i * (tw_ + 20)
        c.rect(tx, ty, tw_, th_, fill=FILL_A, stroke=CYAN, sw=2, rx=10)
        c.text(tx + 20, ty + 56, big, 46, True, YELLOW if i == 1 else WHITE)
        c.text(tx + 20, ty + 88, lab, 22, True, WHITE)
        for k, ln in enumerate(wrap(small, 18, tw_ - 40)):
            c.text(tx + 20, ty + 114 + k * 21, ln, 18, False, SOFT)
    y = ty + th_ + 40
    c.text(90, y, "How the listed tries came out, from the words in each row's result "
           "(the rows are not written the same way, so these are about):", 22, True, WHITE)
    y += 22
    chips = [
        ("lead", f"about {n['lead']}", "gave a lead"),
        ("nothing found", f"about {n['nothing']}", "found nothing"),
        ("open", f"about {n['cannot']}", "cannot tell"),
        ("numbers", f"about {n['other']}", "checks and steps, numbers only"),
    ]
    cw_ = (W - 180 - 3 * 20) / 4
    for i, (kind, num, lab) in enumerate(chips):
        tx = 90 + i * (cw_ + 20)
        c.rect(tx, y, cw_, 74, fill=FILL_B, stroke=PANEL_EDGE, sw=2, rx=8)
        marker(c, kind, tx + 36, y + 37, 15)
        c.text(tx + 70, y + 34, num, 28, True, WHITE)
        c.text(tx + 70, y + 60, lab, 18, False, SOFT)
    y += 74 + 34
    y = c.para(90, y, f"Against a pass mark set before the run: {n['yes']} passed, {n['no']} did not, "
               f"{n['nomark']} had no mark. Most tries were on books we made ourselves, to check our tests "
               "before using them on the manuscript.", 20, W - 180, fill=SOFT)
    y = close_section(c, idx, top, y + 24)

    # ---------- 2. hiding places ----------
    top = y
    idx = section(c, top, 2, "Where a message could hide, and where each place stands")
    legend = [("ruled out", "ruled out"), ("nothing found", "nothing found"), ("unlikely", "unlikely"),
              ("no trace", "no trace"), ("open", "open")]
    lx = 142
    ly = top + 104
    for kind, word in legend:
        marker(c, kind, lx + 14, ly - 8, 12)
        c.text(lx + 36, ly, word, 20, False, WHITE)
        lx += 60 + c_text_w(word, 20)
    c.text(W - 90, ly, "Only for the ways of hiding we tried.", 20, False, SOFT, "end")
    places = [
        ("ruled out", "ruled out", "Every other word, down the columns, first word of each line",
         "In the plain form only: one code word for each word"),
        ("nothing found", "nothing", "First signs of the lines", "Nothing found"),
        ("nothing found", "nothing", "Labels that come back in the text like names", "Nothing found"),
        ("unlikely", "unlikely", "The whole text, one code word for each word",
         "It would leave far more word order than the book has"),
        ("no trace", "no trace", "Half of the book is content, the rest filler",
         "The odd word order is even everywhere; the engine misses this on test books"),
        ("open", "open", "A quarter or a tenth of the book, the rest decoy",
         "Harder to see: a quarter showed in 30 of 40 test books, a tenth in 10"),
        ("open", "open", "A whole word stands for each letter", "Showed in 32 of 40 test books"),
        ("open", "open", "Very loose word codes, or a language of about 300 words",
         "Our finder misses many of them"),
        ("open", "open", "Only the rare words", "Not tested"),
        ("open", "open", "The order of the signs, with the spaces ignored",
         "Some forms tested; the engine is searching it now"),
        ("open", "open", "Small choices: one sign or another, fancy letters, gap widths",
         "Mostly open; one weak lead is explained by a small habit"),
        ("open", "open", "Scrambled before it was written, or a key in the word order",
         "Putting words back in order has not worked yet"),
    ]
    y = cards(c, top + 118, places, size=19, head=21, gap=10)
    y = close_section(c, idx, top, y + 30)

    # ---------- 3. kinds of key ----------
    top = y
    idx = section(c, top, 3, "Kinds of key and cipher tried")
    keys = [
        ("ruled out", "no key", "A fixed table to Latin letters",
         "Round 65, planned first, run once: no key in either writing style"),
        ("nothing found", "nothing", "One sign for each letter",
         "Round 59, five ways of cutting the signs: nothing found"),
        ("nothing found", "nothing", "Wheels (the key turns as you write)",
         "No repeats at a steady distance; test books made this way look wrong"),
        ("unlikely", "unlikely", "Code books (one code word for each word)",
         "Test books made this way do not give the book's figures"),
        ("unlikely", "unlikely", "Shortened Latin, as clerks wrote it",
         "Its words hold 20 times more memory than the book's"),
        ("nothing found", "nothing", "A match to a known language",
         "No nearer to any language than noise made from the book's own signs"),
        ("unlikely", "unlikely", "Each letter as a short run of signs",
         "Ours remembers one letter back; the book, a whole word"),
        ("ruled out", "ruled out", "Words re-ordered by a simple rule",
         "All 147 re-orderings tried made the signs flow worse"),
        ("no trace", "no trace", "Content in half the words, filler in the rest",
         "No sign of it in the book"),
        ("nothing found", "nothing", "Sign lists and the margin sign used as keys",
         "Rounds 66 and 67: nothing, or cannot tell; no lead"),
    ]
    y = cards(c, top + 88, keys, size=19, head=21, gap=10)
    y = close_section(c, idx, top, y + 30)

    # ---------- 4. the onion ----------
    top = y
    idx = section(c, top, 4, "What the onion showed: peel one layer of pattern at a time")
    c.para(142, top + 98, "Numbers are bits of surprise (how hard the next word is to guess), for each word. "
           "Lower means more of the text is explained.", 21, W - 240, fill=SOFT)
    ocx, ocy = 250, top + 290
    for i, r in enumerate([130, 110, 90, 70, 52]):
        c.circle(ocx, ocy, r, fill="#18204a" if i % 2 == 0 else FILL_A, stroke=CYAN, sw=3)
    c.circle(ocx, ocy, 40, fill=MAGENTA, stroke=WHITE, sw=3, dash=(8, 6))
    c.text(ocx, ocy + 9, "core", 24, True, DARK, "middle")
    rows = [
        ("At the start, nothing taken away", 39.6, "39.6"),
        ("Which signs are common", 23.3, "23.3"),
        ("Each sign leans on the two before it", 11.5, "11.5"),
        ("Style, section and page habits", 10.8, "10.8"),
        ("Line starts and ends", 10.65, "10.65"),
        ("Copying a nearby word", 10.63, "10.63"),
        ("The core nobody has explained", 10.6, "about 10.6"),
    ]
    lx, bx, bw = 470, 960, 440
    ry = top + 150
    c.text(lx, ry, "After taking away", 21, True, WHITE)
    c.text(bx, ry, "Bits of surprise left, for each word", 21, True, WHITE)
    ry += 14
    for i, (lab, v, vs) in enumerate(rows):
        rowy = ry + i * 38
        core = i == len(rows) - 1
        c.text(lx, rowy + 30, lab, 21, core, WHITE)
        L = bw * v / 40.0
        if core:
            c.rect(bx, rowy + 12, L, 24, fill=MAGENTA, stroke=WHITE, sw=2, dash=(8, 5))
        else:
            c.rect(bx, rowy + 12, L, 24, fill=CYAN, rx=4)
        c.text(bx + L + 10, rowy + 32, vs, 21, True, WHITE)
    y = ry + 7 * 38 + 26
    y = c.para(lx, y, "The first two layers take 28 of the 39.6 bits. "
               "Everything after that takes about one bit.", 21, W - lx - 90, fill=YELLOW)
    y = close_section(c, idx, top, y + 24)

    # ---------- 5. how the text is built ----------
    top = y
    idx = section(c, top, 5, "What we know now about how the text is built")
    facts = [
        "The building block is the single sign, about 25 of them, not the word.",
        "The spaces are real boundaries between words.",
        "A list of the book's words adds nothing to the sign rule. In readable books it always does.",
        "The two writing styles are one system: same signs, same roles, different habits.",
        "Copying a nearby word explains little: 1.5 to 4 words in 100.",
        "Hard pages share a sheet of parchment: the text follows how the book was made.",
        "Labels have partly their own table of signs.",
    ]
    fy = top + 106
    colw = (W - 200) / 2
    half = (len(facts) + 1) // 2
    ys = [fy, fy]
    for i, f in enumerate(facts):
        col = 0 if i < half else 1
        x = 110 + col * (colw + 20)
        yy = ys[col]
        c.circle(x + 8, yy - 8, 7, fill=CYAN)
        lines = wrap(f, 21, colw - 40)
        for k, ln in enumerate(lines):
            c.text(x + 28, yy + k * 28, ln, 21, False, WHITE)
        ys[col] = yy + len(lines) * 27 + 8
    y = close_section(c, idx, top, max(ys) + 4)

    # ---------- 6. the core find ----------
    top = y
    idx = section(c, top, 6, "The core find: the end of one word steers the start of the next")
    c.para(142, top + 98, "Real counts from the book. Typed letters stand in for the book's signs; "
           "they are not sounds.", 21, W - 240, fill=SOFT)
    cols = [160, 400, 700, 860, 1070]
    heads = ["Word ends with", "Next word starts with", "Seen", "By chance", "How often"]
    table = [
        ("y", "q", "3,085", "1,781", "1.7 times as often", True),
        ("r", "a", "751", "232", "3.2 times as often", True),
        ("s", "a", "254", "48", "5 times as often", True),
        ("y", "a", "98", "655", "one seventh as often (avoided)", False),
        ("r", "q", "208", "631", "one third as often (avoided)", False),
    ]
    hy = top + 160
    c.rect(142, hy - 30, W - 284, 42, fill=FILL_A, rx=6)
    for x, hd in zip(cols, heads):
        c.text(x, hy, hd, 21, True, WHITE)
    for i, row in enumerate(table):
        ry2 = hy + 40 + i * 34
        if row[5]:
            c.poly([(1030, ry2 - 2), (1040, ry2 - 20), (1050, ry2 - 2)], YELLOW)
        else:
            c.line(1028, ry2 - 10, 1052, ry2 - 10, MAGENTA, 4, dash=(5, 4))
        for x, v in zip(cols, row[:5]):
            c.text(x, ry2, v, 21, x == cols[4], WHITE)
        c.line(142, ry2 + 13, W - 142, ry2 + 13, PANEL_EDGE, 1)
    ly = hy + 40 + 5 * 34 + 20
    ly = c.para(142, ly, "The whole table is 12 times stronger than with the words of each line shuffled.",
                21, W - 284, bold=True, fill=YELLOW)
    ly = c.para(142, ly + 32, "Not new: first seen by Currier, 1976; measured by Smith and Ponzi, 2019. "
                "What this project adds: it is spread evenly over the whole book, and it is what is left "
                "when every other layer is peeled.", 21, W - 284, fill=CYAN)
    y = close_section(c, idx, top, ly + 26)

    # ---------- 7. new results ----------
    top = y
    idx = section(c, top, 7, "New results of 1 January 2027")
    c.text(W - 90, top + 60, "Not yet in the written pages", 20, False, SOFT, "end")
    news = [
        ("open", "too weak", "A writer with no message, who leans on the last word",
         "Built, but too weak to be a fair test. So \"meaning or habit\" is still open."),
        ("lead", "found if strong", "A key hidden in the choice of the next word, on test books",
         "Strong (2 or 4 choices a word): 10 to 12 of 12 books, none of 12 no-message copies. "
         "Faint: only with an aimed table."),
        ("ruled out", "not yet", "Putting re-ordered words back",
         "Did not work yet: 0 of 12 test books."),
        ("running", "running now", "A fast engine, on the book and 20 no-message copies",
         "About 187,000 ways of cutting the text, peel the layers, then keys: 6 to 7 million "
         "key changes a second on each of 14 processor threads."),
        ("numbers", "3 found, 2 not", "The engine on known answers",
         "Found: the Borg cipher, runs of signs, re-ordered words. Not found: content hidden "
         "in half the words, or a template."),
    ]
    y = cards(c, top + 88, news, cols=1, size=19, head=22, gap=10, shape_w=130)
    y = close_section(c, idx, top, y + 30)

    # ---------- 8. still open ----------
    top = y
    idx = section(c, top, 8, "Still open, and what is next")
    nxt = [
        ("Still open", "Meaning or habit: is the word order a message, or a writer leaning on the word just written?"),
        ("Next", "A template (a card with holes): one for every page, or a few with a key choosing."),
        ("Next", "A key in the word order."),
        ("Next", "A stronger no-message writer, with the end-to-start habit built in."),
        ("Next", "One run on the second typed copy, not yet explored, for anything that stands out."),
    ]
    sy = top + 92
    for lab, s in nxt:
        marker(c, "open", 116, sy + 12, 14)
        c.text(150, sy + 22, lab + ":", 22, True, WHITE)
        lines = wrap(s, 22, W - 360)
        for k, ln in enumerate(lines):
            c.text(150 + 130, sy + 22 + k * 30, ln, 22, False, WHITE)
        sy += len(lines) * 30 + 10
    y = close_section(c, idx, top, sy + 8)

    # ---------- footer ----------
    c.rect(50, y, W - 100, 150, fill="#1f1d10", stroke=YELLOW, sw=3, rx=18)
    c.text(W / 2, y + 50, "Not read. No word has a meaning. AI did this work; no person has checked it.",
           28, True, WHITE, "middle")
    c.text(W / 2, y + 88, "AI: artificial intelligence. Round: one numbered test run, planned and written down. "
           "Test books: books we made, so we know the answer.", 19, False, SOFT, "middle")
    c.text(W / 2, y + 118, "Processor thread: one of the parts of a computer chip that work at the same time. "
           "Template: a card with holes laid on a table of signs.", 19, False, SOFT, "middle")
    y += 150 + 36
    return c, int(y)


def c_text_w(s, size):
    from make_diagram import text_w
    return text_w(s, size)


def main():
    c, h = build()
    svg = c.svg(h)
    svg = re.sub(r"<title>.*?</title>", f"<title>{TITLE}: {SUBTITLE}</title>", svg, count=1)
    OUT_SVG.write_text(svg, encoding="utf-8")
    c.png(h).save(OUT_PNG, optimize=True)
    print(OUT_SVG.name, OUT_PNG.name, W, "x", h)


if __name__ == "__main__":
    main()
