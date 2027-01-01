"""Draw the four pictures for ENGINE.md (what our search engine does).

Writes docs/engine-1-overview, engine-2-cuts, engine-3-peel and engine-4-twins,
each as .svg and .png, from one layout each. It reuses the drawing helpers
of make_diagram.py, so the house style is the same. The numbers in the
pictures of cuts and rankings are made up to show the idea; the signs are
plain numbers, never the book's own signs or words.

Run:  python tools/diagram/make_engine.py
"""
from pathlib import Path

from make_diagram import (BG, CYAN, DARK, MAGENTA, PANEL, PANEL_EDGE, SOFT, W, WHITE, YELLOW,
                          Canvas, arrow_right, wrap)

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"
BLOCK = "#1d275a"


class TitledCanvas(Canvas):
    def __init__(self, title):
        super().__init__()
        self.title = title

    def svg(self, h):
        out = super().svg(h)
        start = out.index("<title>")
        end = out.index("</title>") + len("</title>")
        from xml.sax.saxutils import escape
        return out[:start] + f"<title>{escape(self.title)}</title>" + out[end:]


def arrow_down(c, x, y1, y2, col, sw=4):
    c.line(x, y1, x, y2 - 14, col, sw)
    c.poly([(x - 13, y2 - 16), (x + 13, y2 - 16), (x, y2)], col)


def header(c, title, sub):
    c.text(W / 2, 78, title, 48, True, WHITE, "middle")
    y = 122
    for ln in wrap(sub, 25, W - 200):
        c.text(W / 2, y, ln, 25, False, SOFT, "middle")
        y += 34
    return y + 10


def footer(c, y, line):
    c.rect(50, y, W - 100, 80, fill="#1f1d10", stroke=YELLOW, sw=3, rx=18)
    c.text(W / 2, y + 50, line, 26, True, WHITE, "middle")
    return y + 80 + 40


def save(c, h, name):
    (DOCS / f"{name}.svg").write_text(c.svg(h), encoding="utf-8")
    c.png(h).save(DOCS / f"{name}.png", optimize=True)
    print(name, W, "x", h)


# ---------------------------------------------------------------- 1. overview
def overview():
    c = TitledCanvas("What our code does: six steps from the book's signs to a published plan")
    y = header(c, "What our code does, in six steps",
               "Read from top to bottom. It prints figures only, never text.")
    steps = [
        ("The book's signs come in",
         "Each sign becomes a plain number. The text is held in memory only and is never written to disk.", CYAN, None),
        ("Cut the text every way",
         "About 136,000 ways of cutting the stream of signs into pieces, for each book.", CYAN, None),
        ("Peel layers, and re-pick the best cuts after each layer",
         "Take away one layer of pattern at a time. After each layer, rank the cuts again and keep the best 48.",
         CYAN, None),
        ("Try keys on the best cuts",
         "A key is a table that turns signs into letters. Tried for Latin, shortened Latin, Italian and German.",
         CYAN, None),
        ("Compare with 20 twins",
         "A twin is a copy of the book with no message, made from the book's own sign habits. "
         "Each twin goes through the very same steps.", YELLOW, None),
        ("Anything that stands out: a plan first, then one run",
         "A short plan with pass marks is published first. Then one run on the second typed copy of the book, "
         "which has not been explored.", MAGENTA, (12, 8)),
    ]
    x0, bw = 120, W - 240
    for i, (title, detail, col, dash) in enumerate(steps):
        lines = wrap(detail, 24, bw - 170)
        h = 78 + len(lines) * 32 + 18
        c.rect(x0, y, bw, h, fill=PANEL, stroke=col, sw=4, rx=16, dash=dash)
        c.circle(x0 + 60, y + h / 2, 32, fill=col)
        c.text(x0 + 60, y + h / 2 + 12, str(i + 1), 34, True, DARK, "middle")
        c.text(x0 + 120, y + 50, title, 30, True, WHITE)
        for k, ln in enumerate(lines):
            c.text(x0 + 120, y + 88 + k * 32, ln, 24, False, SOFT)
        y += h
        if i < len(steps) - 1:
            arrow_down(c, W / 2, y + 6, y + 52, SOFT)
            y += 58
    c.text(x0, y + 44, "The dashed box (step 6) is the only step that may use the second typed copy.",
           22, False, SOFT)
    y += 80
    y = footer(c, y, "It has not read the book, and it gives no word a meaning.")
    save(c, int(y), "engine-1-overview")


# ---------------------------------------------------------------- 2. cuts
SIGNS = [4, 2, 7, 1, 5, 3, 8, 2, 6, 4, 9, 1, 2, 8, 5, 3, 4, 6]
TALL = {8, 9}
MARKER = {4}
WRITTEN = {3: "wide", 5: "narrow", 9: "wide", 11: "narrow", 15: "wide"}


def cuts_diagram():
    c = TitledCanvas("The ways of cutting: one strip of signs cut six different ways")
    y = header(c, "The ways of cutting the text",
               "The same strip of signs, cut six ways. Numbers stand in for the signs. "
               "A cut is a yellow line; each piece is underlined.")
    # key
    ky = y + 10
    c.rect(120, ky, 42, 42, fill=BLOCK, stroke=CYAN, sw=3, rx=6)
    c.text(141, ky + 30, "2", 22, True, WHITE, "middle")
    c.text(176, ky + 30, "one sign", 22, False, WHITE)
    c.rect(380, ky - 14, 42, 56, fill=BLOCK, stroke=YELLOW, sw=3, rx=6)
    c.text(401, ky + 30, "8", 22, True, WHITE, "middle")
    c.text(436, ky + 30, "taller box: a tall sign", 22, False, WHITE)
    c.rect(760, ky, 42, 42, fill=MAGENTA, stroke=WHITE, sw=2, rx=6, dash=(5, 4))
    c.text(781, ky + 30, "4", 22, True, DARK, "middle")
    c.text(816, ky + 30, "dashed magenta box: a marker sign (a very common sign)", 22, False, WHITE)
    y = ky + 80

    pitch, bw_, sx = 56, 42, 510
    n = len(SIGNS)
    rows = [
        ("The spaces as written", sorted(WRITTEN), "thick line: wide gap, thin: narrow gap"),
        ("No spaces, pieces of two", list(range(2, n, 2)), None),
        ("Cut after a marker sign", [i + 1 for i, s in enumerate(SIGNS) if s in MARKER and i + 1 < n], None),
        ("Cut at the tall signs", [i for i, s in enumerate(SIGNS) if s in TALL and i > 0], None),
        ("Only the wide gaps", [k for k, v in WRITTEN.items() if v == "wide"], None),
        ("Cut where the next sign is hardest to guess", [2, 7, 12, 16], "bars: how hard the next sign is to guess"),
    ]
    surprise = {i: (0.9 if i in (2, 7, 12, 16) else 0.15 + 0.25 * ((i * 7) % 4) / 3) for i in range(1, n)}
    panel_top = y
    row_h = 132
    c.rect(50, panel_top, W - 100, row_h * len(rows) + 60, fill=PANEL, stroke=PANEL_EDGE, sw=2, rx=18)
    y += 30
    for r, (label, cuts, note) in enumerate(rows):
        by = y + 52
        c.circle(100, by + 21, 22, fill=CYAN)
        c.text(100, by + 30, str(r + 1), 24, True, DARK, "middle")
        lines = wrap(label, 24, 330, True)
        for k, ln in enumerate(lines):
            c.text(140, by + 30 + k * 30 - (len(lines) - 1) * 15, ln, 24, True, WHITE)
        if r == 5:
            for i in range(1, n):
                hh = 40 * surprise[i]
                gx = sx + i * pitch - (pitch - bw_) / 2
                c.rect(gx - 5, by - 12 - hh, 10, hh, fill=YELLOW if i in cuts else SOFT)
        for i, s in enumerate(SIGNS):
            x = sx + i * pitch
            tall = s in TALL
            top = by - 14 if tall else by
            hgt = 56 if tall else 42
            if s in MARKER:
                c.rect(x, top, bw_, hgt, fill=MAGENTA, stroke=WHITE, sw=2, rx=6, dash=(5, 4))
                c.text(x + bw_ / 2, by + 30, str(s), 22, True, DARK, "middle")
            else:
                c.rect(x, top, bw_, hgt, fill=BLOCK, stroke=YELLOW if tall else CYAN, sw=3, rx=6)
                c.text(x + bw_ / 2, by + 30, str(s), 22, True, WHITE, "middle")
        for ct in cuts:
            gx = sx + ct * pitch - (pitch - bw_) / 2
            wide = r in (0, 4) and WRITTEN.get(ct) == "wide"
            if r == 0 and not wide:
                c.line(gx, by - 8, gx, by + 50, YELLOW, 3, dash=(5, 4))
            else:
                c.line(gx, by - 10, gx, by + 52, YELLOW, 7 if wide else 5)
        edges = [0] + sorted(cuts) + [n]
        for a, b in zip(edges, edges[1:]):
            c.line(sx + a * pitch + 3, by + 64, sx + b * pitch - (pitch - bw_) - 3, by + 64, CYAN, 4)
        if note:
            c.text(sx, by + 94, note, 20, False, SOFT)
        y += row_h
    y = panel_top + row_h * len(rows) + 60 + 30

    # other choices
    items = [
        "Line ends: break a piece, or let lines run on",
        "First signs: kept, or the first sign of each line dropped, or the first line of each page dropped",
        "Words: all words, only the hard words, or only the easy words",
        "Word order: as written, reversed, neighbours swapped, or a repeating pattern",
        "Writing styles: both together, or each alone",
    ]
    blocks = [wrap(s, 24, W - 320) for s in items]
    h = 100 + sum(len(b) * 32 + 14 for b in blocks) + 120
    c.rect(50, y, W - 100, h, fill=PANEL, stroke=PANEL_EDGE, sw=2, rx=18)
    c.text(100, y + 56, "Each way of cutting is combined with these other choices", 30, True, WHITE)
    sy = y + 96
    for lines in blocks:
        c.poly([(110, sy), (132, sy + 14), (110, sy + 28)], CYAN)
        for k, ln in enumerate(lines):
            c.text(150, sy + 24 + k * 32, ln, 24, False, WHITE)
        sy += len(lines) * 32 + 14
    c.rect(100, sy + 14, W - 200, 76, fill="#1f1d10", stroke=YELLOW, sw=3, rx=12)
    c.text(W / 2, sy + 62, "About 136,000 combinations for each book (choices that give the same pieces count once)",
           26, True, WHITE, "middle")
    y += h + 40
    save(c, int(y), "engine-2-cuts")


# ---------------------------------------------------------------- 3. peel
def peel_diagram():
    c = TitledCanvas("Peel and re-pick: rank the cuts again after each layer is peeled")
    y = header(c, "Peel a layer, then rank the cuts again",
               "Shorter bar = fewer bits of surprise left (the next piece is easier to guess) = a better cut. "
               "The numbers are made up, to show the idea.")
    names = {"S": "Spaces as written", "P": "Pieces of two", "M": "After a marker sign",
             "T": "At the tall signs", "G": "Only the wide gaps", "H": "Hardest to guess"}
    rounds = [
        ("Round 1", "Peel: how common each piece is",
         [("S", 3.90), ("G", 4.00), ("H", 4.10), ("M", 4.30), ("T", 4.40), ("P", 4.60)]),
        ("Round 2", "Peel: the piece before",
         [("H", 3.10), ("S", 3.20), ("M", 3.35), ("G", 3.40), ("P", 3.60), ("T", 3.70)]),
        ("Round 3", "Peel: page and style habits",
         [("H", 3.06), ("S", 3.17), ("M", 3.33), ("G", 3.38), ("P", 3.57), ("T", 3.68)]),
    ]
    colw, gap, x0 = 420, 70, 75
    top = y + 10
    row_h = 74
    list_top = top + 130
    pos = {}
    for ci, (rname, layer, rows) in enumerate(rounds):
        cx = x0 + ci * (colw + gap)
        h = 130 + row_h * len(rows) + 60
        c.rect(cx, top, colw, h, fill=PANEL, stroke=PANEL_EDGE, sw=2, rx=16)
        c.text(cx + 24, top + 46, rname, 30, True, WHITE)
        c.rect(cx + 20, top + 66, colw - 40, 42, fill="#10142a", stroke=CYAN, sw=2, rx=21)
        c.text(cx + colw / 2, top + 95, layer, 21, False, WHITE, "middle")
        for r, (k, v) in enumerate(rows):
            ry = list_top + r * row_h
            c.text(cx + 24, ry + 24, f"{r + 1}.", 21, True, SOFT)
            c.text(cx + 56, ry + 24, names[k], 21, k in "HG", WHITE)
            L = 240 * v / 4.6
            if k == "H":
                c.rect(cx + 56, ry + 36, L, 22, fill=YELLOW, rx=4)
            elif k == "G":
                c.rect(cx + 56, ry + 36, L, 22, fill=MAGENTA, stroke=WHITE, sw=2, dash=(6, 4))
            else:
                c.rect(cx + 56, ry + 36, L, 22, fill=CYAN, rx=4)
            c.text(cx + 66 + L, ry + 54, f"{v:.2f}", 20, True, WHITE)
            pos[(ci, k)] = (cx, ry + 47)
        c.text(cx + 24, top + h - 22, "Best 48 kept (6 shown)", 20, False, SOFT)
    # arrows between columns
    for ci in range(2):
        for k in names:
            xa, ya = pos[(ci, k)]
            xb, yb = pos[(ci + 1, k)]
            x1, x2 = xa + colw + 4, xb - 4
            if k == "H":
                c.line(x1, ya, x2 - 14, yb, YELLOW, 5)
                arrow_right(c, x2 - 16, yb, YELLOW, 10)
            elif k == "G":
                c.line(x1, ya, x2 - 14, yb, MAGENTA, 4, dash=(7, 5))
                arrow_right(c, x2 - 16, yb, MAGENTA, 9)
            else:
                c.line(x1, ya, x2, yb, SOFT, 1)
    y = top + 130 + row_h * 6 + 60 + 30
    # legend
    c.rect(110, y, 60, 22, fill=YELLOW, rx=4)
    c.text(185, y + 19, "moves up after a layer is peeled (solid arrow)", 22, False, WHITE)
    c.rect(880, y, 60, 22, fill=MAGENTA, stroke=WHITE, sw=2, dash=(6, 4))
    c.text(955, y + 19, "moves down (dashed arrow)", 22, False, WHITE)
    y += 60
    y = c.para(110, y + 10, "Why re-pick: the best way to cut what is left after a layer can differ "
               "from the best way to cut the raw text.", 24, W - 220, fill=SOFT) + 50

    # stop and keys
    boxes = [
        ("Stop", "Stops when peeling another layer stops helping: the saving gets very small twice running "
                 "(or after 12 rounds).", YELLOW),
        ("Then keys", "Keys are tried on the final top 10, and on the top 3 of every round, so a key "
                      "that only shows early is not missed.", MAGENTA),
    ]
    bw2 = (W - 100 - 40) / 2
    hs = []
    for _, txt, _ in boxes:
        hs.append(80 + len(wrap(txt, 23, bw2 - 60)) * 30 + 20)
    hb = max(hs)
    for i, (t, txt, col) in enumerate(boxes):
        bx = 50 + i * (bw2 + 40)
        c.rect(bx, y, bw2, hb, fill=PANEL, stroke=col, sw=4, rx=16)
        c.text(bx + 30, y + 48, t, 30, True, WHITE)
        c.para(bx + 30, y + 88, txt, 23, bw2 - 60, fill=WHITE)
    y += hb + 30
    c.para(110, y + 10, "Each layer is learned on the odd pages and checked on the even pages, so a layer "
           "cannot score well by memorising the pages it is checked on.", 22, W - 220, fill=SOFT)
    y += 90
    save(c, int(y), "engine-3-peel")


# ---------------------------------------------------------------- 4. twins
def twins_diagram():
    c = TitledCanvas("Paying for luck: the book's best score beside the best scores of 20 twins")
    y = header(c, "Paying for luck: the book against 20 twins",
               "A search this big always finds something. So the book and 20 twins go through the very same search, "
               "and only a book that beats every twin is worth a closer look.")
    # flow row
    fy = y + 20
    c.rect(120, fy, 70, 110, fill="#1f1d10", stroke=YELLOW, sw=4, rx=6)
    c.text(155, fy + 140, "the book", 22, True, WHITE, "middle")
    for i in range(20):
        col, row = i % 10, i // 10
        c.rect(250 + col * 38, fy + row * 58, 28, 46, fill=BLOCK, stroke=CYAN, sw=2, rx=4)
    c.text(250 + 5 * 38 - 20, fy + 140, "20 twins (no message, same sign habits)", 22, False, WHITE, "middle")
    c.line(650, fy + 55, 720, fy + 55, SOFT, 4)
    arrow_right(c, 718, fy + 55, SOFT, 12)
    c.rect(750, fy, 360, 110, fill=PANEL, stroke=CYAN, sw=3, rx=14)
    c.text(930, fy + 46, "The very same search", 26, True, WHITE, "middle")
    c.text(930, fy + 80, "same settings, same stopping rule", 21, False, SOFT, "middle")
    c.line(1120, fy + 55, 1190, fy + 55, SOFT, 4)
    arrow_right(c, 1188, fy + 55, SOFT, 12)
    c.text(1230, fy + 46, "one best score", 24, True, WHITE)
    c.text(1230, fy + 78, "for each of the 21", 24, False, WHITE)
    y = fy + 190

    twins_a = [1.2, 2.0, 1.6, 2.4, 1.1, 1.9, 2.6, 1.4, 2.2, 1.7, 2.9, 1.3, 2.1, 1.8, 2.5, 1.5, 2.3, 1.0, 2.7, 1.9]
    cases = [
        ("The book stands clear of every twin", "worth a planned run", 3.9, "arrow"),
        ("The book sits among the twins", "nothing there", 2.0, "cross"),
    ]
    pw = (W - 100 - 40) / 2
    ph = 560
    for ci, (t1, t2, book, mark) in enumerate(cases):
        px = 50 + ci * (pw + 40)
        col = YELLOW if ci == 0 else SOFT
        c.rect(px, y, pw, ph, fill=PANEL, stroke=col, sw=4, rx=16, dash=None if ci == 0 else (12, 8))
        c.text(px + 30, y + 50, t1, 28, True, WHITE)
        c.text(px + 30, y + 86, t2, 26, False, YELLOW if ci == 0 else SOFT)
        base = y + ph - 70
        scale = 80
        ax = px + 70
        c.line(ax, base, px + pw - 30, base, SOFT, 2)
        c.line(ax, base, ax, y + 130, SOFT, 2)
        c.poly([(ax - 9, y + 138), (ax + 9, y + 138), (ax, y + 120)], SOFT)
        c.text(ax + 16, y + 138, "higher = more pattern found", 20, False, SOFT)
        # book marker
        bx = ax + 50
        c.rect(bx, base - book * scale, 36, book * scale, fill=YELLOW, rx=3)
        c.poly([(bx - 6, base - book * scale - 4), (bx + 42, base - book * scale - 4),
                (bx + 18, base - book * scale - 30)], YELLOW)
        c.text(bx + 18, base + 30, "the book", 20, True, WHITE, "middle")
        # twins
        tx0 = bx + 90
        step = (px + pw - 60 - tx0) / 19
        for i, v in enumerate(twins_a):
            x = tx0 + i * step
            c.line(x, base, x, base - v * scale, CYAN, 2)
            c.circle(x, base - v * scale, 8, fill=PANEL, stroke=CYAN, sw=3)
        c.text(tx0 + 9.5 * step, base + 30, "20 twins", 20, True, WHITE, "middle")
        best = max(twins_a)
        c.line(bx - 10, base - best * scale, px + pw - 40, base - best * scale, MAGENTA, 2, dash=(8, 6))
        c.text(px + pw - 40, base - best * scale - 10, "best twin", 20, False, WHITE, "end")
        if ci == 0:
            gx = bx + 60
            c.line(gx, base - book * scale + 4, gx, base - best * scale - 4, YELLOW, 3)
            c.line(gx - 8, base - book * scale + 4, gx + 8, base - book * scale + 4, YELLOW, 3)
            c.line(gx - 8, base - best * scale - 4, gx + 8, base - best * scale - 4, YELLOW, 3)
            c.text(gx + 14, base - (book + best) / 2 * scale + 8, "clear gap", 22, True, WHITE)
        else:
            above = sum(v > book for v in twins_a)
            c.text(tx0 + 9.5 * step, y + 180, f"{above} of the 20 twins score higher", 22, True, WHITE, "middle")
    y += ph + 30
    y = c.para(110, y + 10, "If there is no message, the book beats all 20 twins by luck only about 1 time in 21. "
               "The numbers here are made up, to show the idea.", 24, W - 220, fill=SOFT) + 40
    y = footer(c, y + 10, "Even a clear gap is not a reading: it only earns a planned run.")
    save(c, int(y), "engine-4-twins")


def main():
    overview()
    cuts_diagram()
    peel_diagram()
    twins_diagram()


if __name__ == "__main__":
    main()
