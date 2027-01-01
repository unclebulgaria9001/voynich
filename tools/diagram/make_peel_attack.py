"""Draw docs/peel-attack-tool.svg and .png: the tool that peels, cuts and attacks.

One tall picture in six numbered parts, in the house style of make_engine.py
(same helpers, same colours). Content comes from README.md ("Later on 2 January:
nine methods of the 1400s, and a tool that peels and attacks") and ENGINE.md.
The speed figures are the measured ones; nothing in the picture is a reading of
the book, and no sign or word of the book is shown.

Run:  python tools/diagram/make_peel_attack.py
"""
import math

from make_diagram import (CYAN, DARK, MAGENTA, PANEL, PANEL_EDGE, SOFT, W, WHITE, YELLOW,
                          arrow_right, wrap)
from make_engine import BLOCK, TitledCanvas, arrow_down, save

X0, X1 = 50, W - 50          # panel edges
TXT = 24                     # body text size (about 16 px on a 1080 px wide phone)


# ---------------------------------------------------------------- small parts
def tag(c, x, y, built):
    """A status pill whose right edge is at x. Works today: solid cyan.
    Being built: dashed magenta outline. Each has its word, so colour is never the only signal."""
    label = "works today" if built else "being built"
    w = 170
    if built:
        c.rect(x - w, y, w, 40, fill=CYAN, rx=20)
        c.text(x - w / 2, y + 28, label, 21, True, DARK, "middle")
    else:
        c.rect(x - w, y, w, 40, fill=PANEL, stroke=MAGENTA, sw=3, rx=20, dash=(8, 5))
        c.text(x - w / 2, y + 28, label, 21, True, WHITE, "middle")


def part_head(c, y, num, title, status=None):
    """Panel heading: number disc, title and (optionally) a status pill. Returns y below it."""
    c.circle(X0 + 56, y + 50, 30, fill=YELLOW)
    c.text(X0 + 56, y + 62, str(num), 32, True, DARK, "middle")
    c.text(X0 + 106, y + 62, title, 34, True, WHITE)
    if status is not None:
        tag(c, X1 - 30, y + 30, status)
    return y + 100


def bullet(c, x, y, s, width, size=TXT, fill=WHITE, mark=CYAN):
    lines = wrap(s, size, width)
    c.poly([(x, y - size * 0.75), (x + 18, y - size * 0.75 + 11), (x, y - size * 0.75 + 22)], mark)
    for k, ln in enumerate(lines):
        c.text(x + 34, y + k * size * 1.3, ln, size, False, fill)
    return y + len(lines) * size * 1.3


def band(cx, cy, r1, r2, a0, a1, n=24):
    """Points of a curved strip (part of a ring), angles in degrees, 0 = right, 90 = down."""
    pts = []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        pts.append((cx + r2 * math.cos(a), cy + r2 * math.sin(a)))
    for i in range(n, -1, -1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        pts.append((cx + r1 * math.cos(a), cy + r1 * math.sin(a)))
    return pts


def onion(c, cx, cy):
    """An onion with its outer layers peeling away."""
    shades = ["#2a1f5c", "#3a2a7a", "#4b3796", "#5d45b0", "#7055c8"]
    # tip and roots
    c.poly([(cx - 46, cy - 140), (cx + 46, cy - 140), (cx, cy - 215)], shades[1])
    for dx in (-30, -12, 6, 24):
        c.line(cx + dx, cy + 150, cx + dx * 1.6, cy + 190, SOFT, 3)
    radii = [160, 128, 96, 64, 32]
    for r, col in zip(radii, shades):
        c.circle(cx, cy, r, fill=col, stroke=CYAN, sw=2)
    # three layers peeling off to the right, each pushed out a little further
    for i, (a0, a1, push) in enumerate([(-75, -35, 50), (-25, 15, 80), (25, 60, 50)]):
        mid = math.radians((a0 + a1) / 2)
        ox, oy = push * math.cos(mid), push * math.sin(mid)
        c.poly(band(cx + ox, cy + oy, 160, 182, a0, a1), YELLOW)
        # a short arrow showing the layer moving away
        ax, ay = cx + (205 + push) * math.cos(mid), cy + (205 + push) * math.sin(mid)
        bx, by = cx + (240 + push) * math.cos(mid), cy + (240 + push) * math.sin(mid)
        c.line(ax, ay, bx, by, YELLOW, 4)
        px, py = -math.sin(mid), math.cos(mid)
        tx, ty = bx + 16 * math.cos(mid), by + 16 * math.sin(mid)
        c.poly([(bx + 9 * px, by + 9 * py), (bx - 9 * px, by - 9 * py), (tx, ty)], YELLOW)
    # the gaps the peeled layers left on the onion
    for a0, a1 in [(-75, -35), (-25, 15), (25, 60)]:
        c.poly(band(cx, cy, 132, 160, a0, a1), PANEL)


def strip(c, x, y, kind):
    """A row of little sign boxes showing one way of cutting. Cuts are yellow bars."""
    s, g = 30, 8
    tall = {3, 6}
    pos, xx = [], x
    gaps = {"kept": {2, 5}, "removed": set(), "sign": set(), "chunks": set(),
            "tall": set(), "line": set()}[kind]
    for i in range(8):
        if i in gaps:
            xx += 22
        pos.append(xx)
        xx += s + g
    for i, px in enumerate(pos):
        if kind == "sign" and i in (2, 5):
            c.circle(px + s / 2, y + s / 2, 11, fill=MAGENTA)      # the space, as a sign of its own
        elif kind == "tall" and i in tall:
            c.rect(px, y - 14, s, s + 14, fill=BLOCK, stroke=YELLOW, sw=3, rx=4)
        else:
            c.rect(px, y, s, s, fill=BLOCK, stroke=CYAN, sw=2, rx=4)
    cuts = []
    if kind == "chunks":
        cuts = [pos[i] - g / 2 for i in (2, 4, 6)]
    elif kind == "tall":
        cuts = [pos[i] - g / 2 for i in tall]
    for cx in cuts:
        c.line(cx, y - 18, cx, y + s + 6, YELLOW, 4)
    if kind == "line":
        end = pos[-1] + s
        c.line(x, y + s + 12, end, y + s + 12, YELLOW, 4)
        c.line(x, y + s + 4, x, y + s + 14, YELLOW, 4)
        c.line(end, y + s + 4, end, y + s + 14, YELLOW, 4)


# ---------------------------------------------------------------- the picture
def build():
    c = TitledCanvas("The tool: peel, cut, attack. How the search for a message is being rebuilt")
    c.text(W / 2, 78, "The tool: peel, cut, attack", 50, True, WHITE, "middle")
    y = 122
    for ln in wrap("Read from top to bottom. It counts patterns and prints figures; it gives no word a meaning.",
                   25, W - 200):
        c.text(W / 2, y, ln, 25, False, SOFT, "middle")
        y += 34
    # key to the status pills
    y += 6
    tag(c, 330, y, True)
    c.text(350, y + 28, "runs today", 22, False, WHITE)
    tag(c, 830, y, False)
    c.text(850, y + 28, "still being written (dashed outline)", 22, False, WHITE)
    y += 80

    # ---- 1. what goes in
    top = y
    y = part_head(c, y, 1, "What goes in", True)
    bw = 560
    lx, rx = X0 + 60, X1 - 60 - bw
    bh = 190
    c.rect(lx, y, bw, bh, fill="#1f1d10", stroke=YELLOW, sw=4, rx=14)
    # a page icon
    c.rect(lx + 30, y + 40, 80, 110, fill="#2b2810", stroke=YELLOW, sw=3, rx=6)
    for k in range(5):
        c.line(lx + 44, y + 64 + k * 18, lx + 96, y + 64 + k * 18, YELLOW, 3)
    c.text(lx + 140, y + 80, "The typed text of the book", 26, True, WHITE)
    c.para(lx + 140, y + 118, "the signs as scholars typed them up", 22, bw - 170, fill=SOFT)
    c.rect(rx, y, bw, bh, fill=PANEL, stroke=CYAN, sw=4, rx=14)
    for i in range(20):
        col, row = i % 5, i // 5
        c.rect(rx + 26 + col * 24, y + 38 + row * 30, 18, 24, fill=BLOCK, stroke=CYAN, sw=2, rx=3)
    c.text(rx + 170, y + 66, "20 copies with no message", 26, True, WHITE)
    c.para(rx + 170, y + 104, "made from the book's own tables of which sign follows which", 22, bw - 200, fill=SOFT)
    y += bh
    mx = W / 2
    c.line(lx + bw / 2, y, lx + bw / 2, y + 40, SOFT, 4)
    c.line(rx + bw / 2, y, rx + bw / 2, y + 40, SOFT, 4)
    c.line(lx + bw / 2, y + 40, rx + bw / 2, y + 40, SOFT, 4)
    arrow_down(c, mx, y + 40, y + 86, SOFT)
    y += 86
    c.rect(mx - 420, y + 6, 840, 96, fill=PANEL, stroke=YELLOW, sw=3, rx=14)
    c.text(mx, y + 46, "Both go down exactly the same path.", 26, True, WHITE, "middle")
    c.text(mx, y + 82, "So if a copy does as well as the book, it was luck.", 23, False, SOFT, "middle")
    y += 130
    c.rect(X0, top, X1 - X0, y - top, stroke=PANEL_EDGE, sw=2, rx=18)
    y += 14
    arrow_down(c, W / 2, y, y + 50, SOFT)
    y += 62

    # ---- 2. peel
    top = y
    y = part_head(c, y, 2, "Peel: take a known layer out", False)
    c.para(X0 + 106, y + 4, "One layer alone, or chains of up to three layers, one after another.",
           TXT, 1300, fill=SOFT)
    y += 50
    ocx, ocy = X0 + 250, y + 260
    onion(c, ocx, ocy)
    c.text(ocx, ocy + 250, "an onion: each layer is a known habit", 21, False, SOFT, "middle")
    c.text(ocx, ocy + 278, "of the writing, lifted off in turn", 21, False, SOFT, "middle")
    layers = [
        "The first and last lines of each paragraph",
        "Copies of the word just before, or the word above",
        "The tie between the end of one word and the start of the next",
        "Tall signs",
        "One writing style, one sheet, or one scribe at a time",
        "The slow drift of the hand, then a smoothing filter",
        "What starts afresh on each plant page",
        "The main patterns of a table of counts (its main axes)",
    ]
    lx = X0 + 640
    ly = y + 30
    c.text(lx, ly, "The layers", 26, True, WHITE)
    ly += 46
    for s in layers:
        ly = bullet(c, lx, ly, s, X1 - 40 - lx - 34, mark=YELLOW) + 14
    y = max(ly, ocy + 300) + 20
    c.rect(X0, top, X1 - X0, y - top, stroke=MAGENTA, sw=3, rx=18, dash=(12, 8))
    y += 14
    arrow_down(c, W / 2, y, y + 50, SOFT)
    y += 62

    # ---- 3. cut
    top = y
    y = part_head(c, y, 3, "Cut: chunk what is left", True)
    c.para(X0 + 106, y + 4, "A cut is a yellow bar. Little boxes stand for signs; none of the book's signs is shown.",
           22, 1300, fill=SOFT)
    y += 60
    cuts = [
        ("Spaces kept", "kept"), ("Spaces removed", "removed"),
        ("Space as one more sign (the dot)", "sign"), ("Fixed chunks, the same size", "chunks"),
        ("A cut before each tall sign", "tall"), ("The whole line as one piece", "line"),
    ]
    cw, ch, gap = (X1 - X0 - 60 - 30) / 2, 140, 24
    for i, (label, kind) in enumerate(cuts):
        col, row = i % 2, i // 2
        cx, cy = X0 + 30 + col * (cw + 30), y + row * (ch + gap)
        c.rect(cx, cy, cw, ch, fill=PANEL, stroke=CYAN, sw=2, rx=12)
        c.text(cx + 24, cy + 44, label, 24, True, WHITE)
        strip(c, cx + 24, cy + 76, kind)
    y += 3 * (ch + gap) + 6
    c.rect(X0 + 80, y, X1 - X0 - 160, 76, fill="#1f1d10", stroke=YELLOW, sw=3, rx=12)
    c.text(W / 2, y + 48, "About 136,000 cuts of the book in the first full run", 27, True, WHITE, "middle")
    y += 110
    c.rect(X0, top, X1 - X0, y - top, stroke=CYAN, sw=3, rx=18)
    y += 14
    arrow_down(c, W / 2, y, y + 50, SOFT)
    y += 62

    # ---- 4. attack
    top = y
    y = part_head(c, y, 4, "Attack: look for a message")
    attacks = [
        ("The engine's own score: how much easier the next piece becomes to guess", True),
        ("Keys in 41 languages (a key is a table that turns signs into letters)", True),
        ("A code-book match: compare how words are used with 62 languages, with no letters involved", False),
        ("Passages that say the same thing twice", False),
        ("Words read as numbers", False),
        ("Word classes: do the words fall into groups, like nouns and verbs?", False),
        ("The ripple that is left: any faint pattern still there after peeling", False),
    ]
    y += 10
    for s, built in attacks:
        lines = wrap(s, TXT, X1 - X0 - 330)
        h = 30 + len(lines) * 31 + 14
        c.rect(X0 + 30, y, X1 - X0 - 60, h, fill=PANEL,
               stroke=CYAN if built else MAGENTA, sw=2, rx=12, dash=None if built else (8, 5))
        for k, ln in enumerate(lines):
            c.text(X0 + 60, y + 44 + k * 31, ln, TXT, False, WHITE)
        tag(c, X1 - 50, y + h / 2 - 20, built)
        y += h + 14
    y += 20
    c.rect(X0, top, X1 - X0, y - top, stroke=PANEL_EDGE, sw=2, rx=18)
    y += 14
    arrow_down(c, W / 2, y, y + 50, SOFT)
    y += 62

    # ---- 5. judge and loop
    top = y
    y = part_head(c, y, 5, "Judge, and go round again")
    bx, bw2 = X0 + 110, 980
    steps = [
        ("Keep only what beats every copy with no message, by the widest margin",
         "comparing with the copies runs today", True),
        ("Peel those again, and cut and attack once more", "the loop is being built", False),
        ("Stop when nothing beats the copies", "the loop is being built", False),
    ]
    tops = []
    for i, (s, note, built) in enumerate(steps):
        lines = wrap(s, 26, bw2 - 60, True)
        h = 40 + len(lines) * 34 + 36
        c.rect(bx, y, bw2, h, fill=PANEL, stroke=CYAN if built else MAGENTA, sw=3, rx=14,
               dash=None if built else (10, 6))
        for k, ln in enumerate(lines):
            c.text(bx + 30, y + 46 + k * 34, ln, 26, True, WHITE)
        c.text(bx + 30, y + 46 + len(lines) * 34 + 4, note, 21, False, SOFT)
        tops.append((y, h))
        y += h
        if i < len(steps) - 1:
            arrow_down(c, bx + bw2 / 2, y + 4, y + 48, SOFT)
            y += 52
    # loop arrow: from the second box back up to the first
    (y1, h1), (y2, h2) = tops[0], tops[1]
    lx = bx + bw2 + 60
    c.line(bx + bw2 + 4, y2 + h2 / 2, lx, y2 + h2 / 2, YELLOW, 4)
    c.line(lx, y2 + h2 / 2, lx, y1 + h1 / 2, YELLOW, 4)
    c.line(lx, y1 + h1 / 2, bx + bw2 + 24, y1 + h1 / 2, YELLOW, 4)
    c.poly([(bx + bw2 + 26, y1 + h1 / 2 - 12), (bx + bw2 + 26, y1 + h1 / 2 + 12), (bx + bw2 + 6, y1 + h1 / 2)],
           YELLOW)
    c.text(lx + 20, (y1 + h1 / 2 + y2 + h2 / 2) / 2 - 6, "go round", 22, True, WHITE)
    c.text(lx + 20, (y1 + h1 / 2 + y2 + h2 / 2) / 2 + 22, "again", 22, True, WHITE)
    y += 40
    c.text(X0 + 60, y + 10, "Every figure goes into one results table.", 26, True, WHITE)
    y += 50
    c.text(X0 + 60, y + 14, "The only answers it may give:", 24, False, SOFT)
    px = X0 + 420
    for word, col in [("lead", YELLOW), ("nothing", CYAN), ("cannot tell", MAGENTA)]:
        w = 56 + len(word) * 14
        c.rect(px, y - 18, w, 46, fill=PANEL, stroke=col, sw=3, rx=23)
        c.text(px + w / 2, y + 14, word, 24, True, WHITE, "middle")
        px += w + 24
    y += 40
    c.para(X0 + 60, y + 14, "A lead is not a reading. It only earns a planned test, written down before it is run.",
           22, X1 - X0 - 120, fill=SOFT)
    y += 60
    c.rect(X0, top, X1 - X0, y - top, stroke=PANEL_EDGE, sw=2, rx=18)
    y += 40

    # ---- 6. how it runs
    top = y
    y = part_head(c, y, 6, "How it runs: speed, processor and graphics card", True) + 24
    rows = [
        "Written in Rust (a fast programming language). It uses all 16 processor threads "
        "(a thread is one lane of work); each thread takes its next job from one shared queue.",
        "Key fitting: 6 to 7 million key moves a second on one processor thread (a move is one small "
        "change to a key). It is fast because it scores from tables of counts, not from the text itself.",
        "41,328 keys were fitted in the run over 41 languages.",
    ]
    for s in rows:
        y = bullet(c, X0 + 50, y, s, X1 - X0 - 130) + 18
    y += 10

    # speed-up bars for the whole grid of cuts
    c.text(X0 + 50, y + 10, "The whole grid of cuts", 26, True, WHITE)
    y = c.para(X0 + 50, y + 48, "First version: 9.2 minutes on 8 threads. The fast version keeps the first round "
               "and reuses it (163 megabytes for the book and 20 copies), so a repeat run is quicker still.",
               22, X1 - X0 - 100, fill=SOFT) + 30
    bars = [("First version", 1, CYAN, "the starting point"), ("Fast version, first run", 5.8, CYAN, "5.8 times faster"),
            ("Fast version, repeat run", 17, YELLOW, "17 times faster")]
    lab_w, full = 340, 760
    for label, v, col, txt in bars:
        c.text(X0 + 50, y + 26, label, 22, False, WHITE)
        L = full * v / 17
        c.rect(X0 + 50 + lab_w, y, max(L, 8), 34, fill=col, rx=4)
        c.text(X0 + 50 + lab_w + max(L, 8) + 14, y + 26, txt, 22, True, WHITE)
        y += 50
    y += 24

    # graphics card box
    gx, gw = X0 + 30, X1 - X0 - 60
    gtop = y
    c.text(gx + 30, y + 46, "The graphics card (RTX 5060, 8 gigabytes of memory)", 26, True, WHITE)
    y += 90
    c.text(gx + 30, y, "Keys scored from count tables, millions a second, on their own:", 22, False, SOFT)
    y += 24
    gb = [("Graphics card", 4.2, MAGENTA, "4.2 million"), ("One thread of plain Python", 0.24, CYAN, "0.24 million")]
    for label, v, col, txt in gb:
        c.text(gx + 30, y + 26, label, 22, False, WHITE)
        L = 700 * v / 4.2
        c.rect(gx + 330, y, max(L, 8), 34, fill=col, rx=4)
        c.text(gx + 330 + max(L, 8) + 14, y + 26, txt, 22, True, WHITE)
        y += 50
    c.text(gx + 330, y + 20, "18 times faster on the card", 22, True, YELLOW)
    y += 50
    y = c.para(gx + 30, y + 10, "But inside the Rust engine the card path managed 1.1 million keys a second, slower "
               "than one processor thread, so the engine uses the processor today. The card is tested, not yet used; "
               "it may pay off for the new attacks that work on big tables.", TXT, gw - 60, fill=WHITE) + 30
    c.rect(gx, gtop, gw, y - gtop, stroke=SOFT, sw=2, rx=14, dash=(10, 6))
    y += 30
    c.rect(X0, top, X1 - X0, y - top, stroke=CYAN, sw=3, rx=18)
    y += 40

    # footer
    c.rect(X0, y, X1 - X0, 80, fill="#1f1d10", stroke=YELLOW, sw=3, rx=18)
    c.text(W / 2, y + 50, "AI made this. No person has checked it.", 26, True, WHITE, "middle")
    y += 120
    save(c, int(y), "peel-attack-tool")


if __name__ == "__main__":
    build()
