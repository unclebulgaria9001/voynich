"""Draw docs/what-we-know.svg and docs/what-we-know.png from one layout.

The same list of shapes is written out twice: once as SVG, once as a PNG
drawn with Pillow. Facts come from README.md ("Where things stand,
1 January 2027") and OBJECTIVE.md. No manuscript words or signs are shown.

Run:  python tools/diagram/make_diagram.py
"""
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT_SVG = ROOT / "docs" / "what-we-know.svg"
OUT_PNG = ROOT / "docs" / "what-we-know.png"

W = 1600
BG = "#0b0e1c"
PANEL = "#141933"
PANEL_EDGE = "#2c3566"
CYAN = "#22d3ee"
YELLOW = "#facc15"
MAGENTA = "#e040fb"
WHITE = "#ffffff"
SOFT = "#c9d1ee"
DARK = "#0b0e1c"


def font(size, bold=False):
    names = ["arialbd.ttf", "DejaVuSans-Bold.ttf"] if bold else ["arial.ttf", "DejaVuSans.ttf"]
    for n in names:
        try:
            return ImageFont.truetype(n, size)
        except OSError:
            continue
    return ImageFont.load_default()


_FONTS = {}


def F(size, bold=False):
    key = (size, bold)
    if key not in _FONTS:
        _FONTS[key] = font(size, bold)
    return _FONTS[key]


def text_w(s, size, bold=False):
    return F(size, bold).getlength(s)


def wrap(s, size, width, bold=False):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if text_w(t, size, bold) <= width or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


class Canvas:
    def __init__(self):
        self.ops = []

    def rect(self, x, y, w, h, fill=None, stroke=None, sw=2, rx=0, dash=None):
        self.ops.append(("rect", x, y, w, h, fill, stroke, sw, rx, dash))

    def circle(self, cx, cy, r, fill=None, stroke=None, sw=2, dash=None):
        self.ops.append(("circle", cx, cy, r, fill, stroke, sw, dash))

    def line(self, x1, y1, x2, y2, stroke, sw=3, dash=None):
        self.ops.append(("line", x1, y1, x2, y2, stroke, sw, dash))

    def poly(self, pts, fill):
        self.ops.append(("poly", pts, fill))

    def text(self, x, y, s, size=24, bold=False, fill=WHITE, anchor="start"):
        # y is the baseline
        self.ops.append(("text", x, y, s, size, bold, fill, anchor))

    def para(self, x, y, s, size, width, bold=False, fill=WHITE, gap=1.3):
        lines = wrap(s, size, width, bold)
        for i, ln in enumerate(lines):
            self.text(x, y + i * size * gap, ln, size, bold, fill)
        return y + (len(lines) - 1) * size * gap

    # ---------- SVG ----------
    def svg(self, h):
        out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" '
               f'viewBox="0 0 {W} {h}" font-family="Arial, Helvetica, sans-serif">',
               '<title>What we know, and what we try next: the Voynich manuscript, 1 January 2027</title>',
               f'<rect width="{W}" height="{h}" fill="{BG}"/>']
        for op in self.ops:
            k = op[0]
            if k == "rect":
                _, x, y, w, hh, fill, stroke, sw, rx, dash = op
                a = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{hh:.1f}" rx="{rx}"'
                a += f' fill="{fill or "none"}"'
                if stroke:
                    a += f' stroke="{stroke}" stroke-width="{sw}"'
                    if dash:
                        a += f' stroke-dasharray="{dash[0]} {dash[1]}"'
                out.append(a + "/>")
            elif k == "circle":
                _, cx, cy, r, fill, stroke, sw, dash = op
                a = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill or "none"}"'
                if stroke:
                    a += f' stroke="{stroke}" stroke-width="{sw}"'
                    if dash:
                        a += f' stroke-dasharray="{dash[0]} {dash[1]}"'
                out.append(a + "/>")
            elif k == "line":
                _, x1, y1, x2, y2, stroke, sw, dash = op
                a = (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                     f'stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"')
                if dash:
                    a += f' stroke-dasharray="{dash[0]} {dash[1]}"'
                out.append(a + "/>")
            elif k == "poly":
                _, pts, fill = op
                p = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
                out.append(f'<polygon points="{p}" fill="{fill}"/>')
            elif k == "text":
                _, x, y, s, size, bold, fill, anchor = op
                wt = ' font-weight="bold"' if bold else ""
                out.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}"{wt} fill="{fill}" '
                           f'text-anchor="{anchor}">{escape(s)}</text>')
        out.append("</svg>")
        return "\n".join(out)

    # ---------- PNG ----------
    def png(self, h):
        im = Image.new("RGB", (W, h), BG)
        d = ImageDraw.Draw(im)

        def dashed(x1, y1, x2, y2, col, sw, dash):
            import math
            L = math.hypot(x2 - x1, y2 - y1)
            if L == 0:
                return
            ux, uy = (x2 - x1) / L, (y2 - y1) / L
            t = 0.0
            while t < L:
                e = min(t + dash[0], L)
                d.line([(x1 + ux * t, y1 + uy * t), (x1 + ux * e, y1 + uy * e)], fill=col, width=sw)
                t = e + dash[1]

        for op in self.ops:
            k = op[0]
            if k == "rect":
                _, x, y, w, hh, fill, stroke, sw, rx, dash = op
                box = [x, y, x + w, y + hh]
                if dash and stroke:
                    if fill:
                        d.rounded_rectangle(box, radius=rx, fill=fill)
                    for a, b, c, e in [(x, y, x + w, y), (x + w, y, x + w, y + hh),
                                       (x + w, y + hh, x, y + hh), (x, y + hh, x, y)]:
                        dashed(a, b, c, e, stroke, sw, dash)
                else:
                    d.rounded_rectangle(box, radius=rx, fill=fill, outline=stroke,
                                        width=sw if stroke else 0)
            elif k == "circle":
                _, cx, cy, r, fill, stroke, sw, dash = op
                box = [cx - r, cy - r, cx + r, cy + r]
                if dash and stroke:
                    if fill:
                        d.ellipse(box, fill=fill)
                    import math
                    n = max(12, int(2 * math.pi * r / (dash[0] + dash[1])))
                    for i in range(n):
                        a0 = 360 * i / n
                        a1 = a0 + 360 / n * dash[0] / (dash[0] + dash[1])
                        d.arc(box, a0, a1, fill=stroke, width=sw)
                else:
                    d.ellipse(box, fill=fill, outline=stroke, width=sw if stroke else 0)
            elif k == "line":
                _, x1, y1, x2, y2, stroke, sw, dash = op
                if dash:
                    dashed(x1, y1, x2, y2, stroke, sw, dash)
                else:
                    d.line([(x1, y1), (x2, y2)], fill=stroke, width=sw)
            elif k == "poly":
                _, pts, fill = op
                d.polygon(pts, fill=fill)
            elif k == "text":
                _, x, y, s, size, bold, fill, anchor = op
                a = {"start": "ls", "middle": "ms", "end": "rs"}[anchor]
                d.text((x, y), s, font=F(size, bold), fill=fill, anchor=a)
        return im


def arrow_right(c, x, y, col, size=14):
    c.poly([(x, y - size), (x + size * 1.3, y), (x, y + size)], col)


def section(c, y, num, title, height):
    c.rect(50, y, W - 100, height, fill=PANEL, stroke=PANEL_EDGE, sw=2, rx=18)
    c.circle(100, y + 48, 26, fill=CYAN)
    c.text(100, y + 58, str(num), 30, True, DARK, "middle")
    c.text(142, y + 60, title, 34, True, WHITE)


def build():
    c = Canvas()
    y = 80
    c.text(W / 2, y, "What we know, and what we try next", 52, True, WHITE, "middle")
    y += 48
    c.text(W / 2, y, "The Voynich manuscript, 1 January 2027. Read from top to bottom.", 26, False, SOFT, "middle")
    y += 30

    # ---------- 1. the onion ----------
    y += 20
    top = y
    h1 = 640
    section(c, top, 1, "The onion: peel off one layer of pattern at a time", h1)
    c.para(142, top + 100,
           "The numbers are bits of surprise (how hard the next word is to guess), for each word. "
           "The lower the number, the more of the text is explained.", 24, W - 240, fill=SOFT)

    # onion picture
    ocx, ocy = 300, top + 400
    radii = [190, 165, 140, 115, 90, 65]
    for i, r in enumerate(radii):
        c.circle(ocx, ocy, r, fill="#18204a" if i % 2 == 0 else "#1d275a", stroke=CYAN, sw=3)
    c.circle(ocx, ocy, 42, fill=MAGENTA, stroke=WHITE, sw=3, dash=(8, 6))
    c.text(ocx, ocy + 9, "core", 26, True, DARK, "middle")
    c.text(ocx, ocy - 205, "outer skins: simple patterns", 22, False, SOFT, "middle")
    c.text(ocx, ocy + 224, "middle: what nobody has explained", 22, False, SOFT, "middle")

    # bar chart
    rows = [
        ("At the start, nothing taken away", 39.6, "39.6"),
        ("Which signs are common", 23.3, "23.3"),
        ("Each sign leans on the two before it", 11.5, "11.5"),
        ("Style, section and page habits", 10.8, "10.8"),
        ("Line starts and ends", 10.65, "10.65"),
        ("Copying a nearby word", 10.63, "10.63"),
        ("The core nobody has explained", 10.6, "about 10.6"),
    ]
    lx, bx, bw = 540, 1010, 420
    ry = top + 190
    c.text(lx, ry, "After taking away", 24, True, WHITE)
    c.text(bx, ry, "Bits of surprise left, for each word", 24, True, WHITE)
    ry += 22
    for i, (lab, v, vs) in enumerate(rows):
        rowy = ry + i * 54
        core = i == len(rows) - 1
        c.text(lx, rowy + 34, lab, 24, core, WHITE)
        L = bw * v / 40.0
        if core:
            c.rect(bx, rowy + 10, L, 32, fill=MAGENTA, stroke=WHITE, sw=2, dash=(8, 5))
        else:
            c.rect(bx, rowy + 10, L, 32, fill=CYAN, rx=4)
        c.text(bx + L + 12, rowy + 35, vs, 24, True, WHITE)
        if i > 0:
            c.line(lx - 24, rowy + 26, lx - 10, rowy + 26, SOFT, 2)
    ny = ry + 7 * 54 + 22
    c.para(lx, ny,
           "The first two layers take 28 of the 39.6 bits. The next three together take under one bit.",
           24, W - lx - 90, fill=YELLOW)
    y = top + h1 + 24

    # ---------- 2. what the core holds ----------
    top = y
    h2 = 960
    section(c, top, 2, "What the core holds: the order of words inside a line", h2)
    widths = [90, 60, 130, 70, 110, 80, 100]
    bxs = 142
    by = top + 110

    def block_row(yy, order, linked):
        x = bxs
        pos = []
        for j in order:
            w = widths[j]
            c.rect(x, yy, w, 44, fill="#1d275a", stroke=CYAN, sw=3, rx=6)
            pos.append((x, w))
            x += w + 34
        for (x1, w1), (x2, _) in zip(pos, pos[1:]):
            if linked:
                c.line(x1 + w1 + 4, yy + 22, x2 - 14, yy + 22, YELLOW, 4)
                arrow_right(c, x2 - 16, yy + 22, YELLOW, 9)
            else:
                c.line(x1 + w1 + 6, yy + 22, x2 - 6, yy + 22, SOFT, 2, dash=(4, 6))
        return x

    endx = block_row(by, range(7), True)
    c.text(endx + 10, by + 20, "In order: the pattern is there,", 24, True, WHITE)
    c.text(endx + 10, by + 48, "about a quarter of a bit a word", 24, False, WHITE)
    by2 = by + 100
    endx = block_row(by2, [4, 1, 6, 0, 3, 5, 2], False)
    c.text(endx + 10, by2 + 20, "Shuffled inside the line:", 24, True, WHITE)
    c.text(endx + 10, by2 + 48, "the pattern is gone", 24, False, WHITE)
    c.para(142, by2 + 110,
           "Each block is one word. That quarter of a bit is a similar amount to plain Latin, "
           "so it could be meaning, or only a habit.", 24, W - 260, fill=SOFT)
    c.para(142, by2 + 160,
           "Its shape: the end of one word steers how the next word begins (its first two signs). "
           "In Latin it is the other way round: word endings agree. So it looks more like a writing rule "
           "than grammar.", 24, W - 260, fill=YELLOW)
    # the book's own counts across word breaks
    ty0 = by2 + 240
    c.text(142, ty0, "Real counts from the book's running text: 226 pages, 26,548 places where one word "
           "follows another in a line.", 22, False, SOFT)
    c.text(142, ty0 + 28, "Typed letters stand in for the book's signs (the standard typed alphabet, called EVA); "
           "they are not sounds.", 22, False, SOFT)
    cols = [160, 420, 720, 880, 1070]
    heads = ["Word ends with", "Next word starts with", "Seen", "By chance", "How often"]
    table = [
        ("y", "q", "3,085", "1,781", "1.7 times as often", True),
        ("r", "a", "751", "232", "3.2 times as often", True),
        ("s", "a", "254", "48", "5 times as often", True),
        ("y", "a", "98", "655", "one seventh as often (avoided)", False),
        ("r", "q", "208", "631", "one third as often (avoided)", False),
    ]
    hy = ty0 + 76
    c.rect(142, hy - 30, W - 284, 42, fill="#1d275a", rx=6)
    for x, hd in zip(cols, heads):
        c.text(x, hy, hd, 22, True, WHITE)
    for i, row in enumerate(table):
        ry2 = hy + 44 + i * 40
        fav = row[5]
        # a shape as well as a colour: up arrow for favoured, a dashed line for avoided
        if fav:
            c.poly([(1030, ry2 - 2), (1040, ry2 - 20), (1050, ry2 - 2)], YELLOW)
        else:
            c.line(1028, ry2 - 10, 1052, ry2 - 10, MAGENTA, 4, dash=(5, 4))
        for x, v in zip(cols, row[:5]):
            c.text(x, ry2, v, 22, x == cols[4], WHITE)
        c.line(142, ry2 + 14, W - 142, ry2 + 14, PANEL_EDGE, 1)
    ly = hy + 44 + 5 * 40 + 24
    ly = c.para(142, ly, "The whole table is 12 times stronger than when the words of each line are shuffled "
                "(8,162 against 680), and it holds in both writing styles.", 22, W - 284, bold=True, fill=YELLOW)
    c.para(142, ly + 40,
           "Not new: first seen by Currier, 1976; measured by Smith and Ponzi, 2019 (\"Glyph combinations "
           "across word breaks in the Voynich manuscript\", Cryptologia). What this project adds: it is spread "
           "evenly over the whole book, and it is what is left after every other layer is peeled.",
           22, W - 284, fill=CYAN)
    y = top + h2 + 24

    # ---------- 3. ruled out ----------
    top = y
    h3 = 560
    section(c, top, 3, "Ruled out, unlikely, or no trace", h3)
    items = [
        ("One fixed table to Latin letters", "Round 65, planned first, run once: no key"),
        ("Wheels", "Made-up books built this way do not give the book's figures"),
        ("Code books", "Made-up books built this way do not give the book's figures"),
        ("One sign for each letter", "Made-up books built this way do not give the book's figures"),
        ("Shortened Latin", "Its words hold 20 times more memory than the book's"),
        ("A match to a language", "No nearer to any language than noise made from its own signs"),
        ("Half is content, half is filler", "No trace: the odd word order is spread evenly everywhere"),
        ("Words moved by a simple rule", "No: all 147 re-orderings tried made the signs flow worse"),
    ]
    tw, th = 680, 90
    for i, (a, b) in enumerate(items):
        col, row = i % 2, i // 2
        tx = 110 + col * (tw + 40)
        ty = top + 100 + row * (th + 20)
        c.rect(tx, ty, tw, th, fill="#10142a", stroke=SOFT, sw=2, dash=(10, 7))
        # a cross shape, drawn, so the meaning is not in colour alone
        cx, cy = tx + 42, ty + th / 2
        c.line(cx - 16, cy - 16, cx + 16, cy + 16, YELLOW, 6)
        c.line(cx - 16, cy + 16, cx + 16, cy - 16, YELLOW, 6)
        c.text(tx + 80, ty + 38, a, 26, True, WHITE)
        c.text(tx + 80, ty + 70, b, 20, False, SOFT)
    y = top + h3 + 24

    # ---------- 4. two explanations ----------
    top = y
    h4 = 380
    section(c, top, 4, "Two explanations still standing", h4)
    bw2, bh2 = 600, 190
    lx2, rx2, byy = 120, W - 120 - bw2, top + 100
    c.rect(lx2, byy, bw2, bh2, fill="#1f1d10", stroke=YELLOW, sw=4, rx=4)
    c.text(lx2 + 30, byy + 50, "A writer's habit", 32, True, WHITE)
    c.para(lx2 + 30, byy + 92, "Each word leans on the word just written.", 24, bw2 - 60, fill=WHITE)
    c.rect(lx2 + 30, byy + 130, 190, 40, stroke=YELLOW, sw=2, rx=20)
    c.text(lx2 + 125, byy + 158, "No message", 24, True, WHITE, "middle")
    c.rect(rx2, byy, bw2, bh2, fill="#22102a", stroke=MAGENTA, sw=4, rx=30, dash=None)
    c.text(rx2 + 30, byy + 50, "Meaning", 32, True, WHITE)
    c.para(rx2 + 30, byy + 92, "The word order carries what the writer meant.", 24, bw2 - 60, fill=WHITE)
    c.rect(rx2 + 30, byy + 130, 190, 40, stroke=MAGENTA, sw=2, rx=20)
    c.text(rx2 + 125, byy + 158, "A message", 24, True, WHITE, "middle")
    c.circle(W / 2, byy + bh2 / 2, 50, fill=PANEL, stroke=WHITE, sw=3)
    c.text(W / 2, byy + bh2 / 2 + 12, "or", 34, True, WHITE, "middle")
    c.para(120, byy + bh2 + 50,
           "If a writer with no message gives the same figures, the figures say nothing about a message.",
           24, W - 240, fill=SOFT)
    y = top + h4 + 24

    # ---------- 5. running now, and what we try next ----------
    top = y
    steps = [
        ("Running now: the engine tries about 136,000 ways of cutting, peels the layers, then tries keys, "
         "on the book and on 20 copies with no message", CYAN),
        ("Keys: 14 of 16 processor threads, 6 to 7 million key changes a second each. "
         "Graphics card tested, kept in reserve.", CYAN),
        ("Found on known answers: the Borg cipher, runs of signs, re-ordered words. "
         "Not yet found: hidden half, templates", YELLOW),
        ("Next: a template (a card with holes), one for all pages or a few with a key choosing", MAGENTA),
        ("Next: a key in word order", MAGENTA),
    ]
    blocks = [wrap(s, 26, W - 300) for s, _ in steps]
    h5 = 110 + sum(len(b) * 36 + 28 for b in blocks) + 60
    section(c, top, 5, "Running now, and what we try next", h5)
    sy = top + 110
    for (s, col), lines in zip(steps, blocks):
        c.poly([(110, sy), (140, sy + 22), (110, sy + 44)], col)
        for k, ln in enumerate(lines):
            c.text(160, sy + 31 + k * 36, ln, 26, False, WHITE)
        sy += len(lines) * 36 + 28
    c.circle(125, sy + 14, 7, fill=SOFT)
    c.text(160, sy + 22, "A list of which label belongs to which drawing", 22, False, SOFT)
    y = top + h5 + 30

    # ---------- footer ----------
    c.rect(50, y, W - 100, 120, fill="#1f1d10", stroke=YELLOW, sw=3, rx=18)
    c.text(W / 2, y + 52, "Not read. No word has a meaning. AI did this work; no person has checked it.",
           30, True, WHITE, "middle")
    c.text(W / 2, y + 94, "AI means artificial intelligence. A Round is one numbered test run, planned and written down.",
           22, False, SOFT, "middle")
    y += 120 + 40
    return c, int(y)


def main():
    c, h = build()
    OUT_SVG.write_text(c.svg(h), encoding="utf-8")
    c.png(h).save(OUT_PNG, optimize=True)
    print(OUT_SVG.name, OUT_PNG.name, W, "x", h)


if __name__ == "__main__":
    main()
