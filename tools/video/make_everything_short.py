"""Render work/video/voynich-short.mp4: a 9:16 short (1080x1920, 30 frames a second, no sound, under 54 seconds)
about everything the project tried (the infographic docs/everything-tried.png in the public repository), with the
core find shown on the real pages and what the code does next.

Uses the real page photographs (data/images, Beinecke Rare Book and Manuscript Library, Yale University) and the
word places that work/video/find_examples.py wrote to work/video/examples.json (positions only, no typed words).
Frames are made one at a time and piped to ffmpeg. Photographs are opened one at a time and downscaled early.

Run:  python work/video/make_short.py                 (whole video)
      python work/video/make_short.py --still 12 x.png (one frame)
"""
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

Image.MAX_IMAGE_PIXELS = None
ROOT = Path(__file__).resolve().parents[2]
IMAGES = ROOT / "data" / "images"
OUT = ROOT / "work" / "video" / "voynich-short.mp4"
EX = json.loads((ROOT / "work" / "video" / "examples.json").read_text(encoding="utf-8"))

W, H, FPS = 1080, 1920, 30
SAFE_TOP, SAFE_BOTTOM = 220, H - 380

CYAN = (34, 211, 238)
YELLOW = (250, 204, 21)
MAGENTA = (224, 64, 251)
WHITE = (255, 255, 255)
SOFT = (201, 209, 238)
BGC = (11, 14, 28)
CREDIT = "Images: Beinecke Rare Book and Manuscript Library, Yale University"



def set_low_priority():
    if sys.platform == "win32":
        try:
            import ctypes
            k = ctypes.windll.kernel32
            k.SetPriorityClass(k.GetCurrentProcess(), 0x00004000)  # below normal
        except Exception:
            pass


# ---------------------------------------------------------------- fonts and small helpers
_F = {}


def F(size, bold=False):
    key = (size, bold)
    if key not in _F:
        for n in (["arialbd.ttf", "DejaVuSans-Bold.ttf"] if bold else ["arial.ttf", "DejaVuSans.ttf"]):
            try:
                _F[key] = ImageFont.truetype(n, size)
                break
            except OSError:
                continue
        else:
            _F[key] = ImageFont.load_default()
    return _F[key]


def wrap(s, size, width, bold=False):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if F(size, bold).getlength(t) <= width or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def fade(t, t0, t1, f=0.35):
    if t < t0 or t > t1:
        return 0.0
    return min(1.0, (t - t0) / f, (t1 - t) / f)


def lerp(a, b, u):
    return a + (b - a) * u


def mixc(c, a, base):
    return tuple(int(base[i] + (c[i] - base[i]) * a) for i in range(3))


def photo(page):
    if page[:1] == "f" and page[1:2].isdigit():
        page = page[1:]
    return next(IMAGES.glob(f"*_{page}.jpg"))


def load(page, scale=1.0):
    """Open one photograph, downscale it, close the file."""
    pw, ph = _size(page)
    want = (max(1, int(pw * scale)), max(1, int(ph * scale)))
    with Image.open(photo(page)) as im:
        if scale < 1:
            im.draft("RGB", want)          # the JPEG decoder reads a smaller copy straight away
        return im.convert("RGB").resize(want, Image.LANCZOS)


_SIZES = {}


def _size(page):
    if page not in _SIZES:
        with Image.open(photo(page)) as im:
            _SIZES[page] = im.size
    return _SIZES[page]


# ---------------------------------------------------------------- drawing
def darken(a, box, k, color=(8, 10, 22)):
    """Blend a rectangle of the numpy frame towards a dark colour (k = how dark, 0..1)."""
    x0, y0, x1, y1 = [int(round(v)) for v in box]
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x1 <= x0 or y1 <= y0 or k <= 0:
        return
    reg = a[y0:y1, x0:x1].astype(np.float32)
    a[y0:y1, x0:x1] = (reg * (1 - k) + np.array(color, np.float32) * k).astype(np.uint8)


def text(d, xy, s, size, a, bold=False, color=WHITE, anchor="la", base=None):
    if a <= 0:
        return
    if base is None:
        d.text(xy, s, font=F(size, bold), fill=color + (int(255 * a),), anchor=anchor)
    else:
        d.text(xy, s, font=F(size, bold), fill=mixc(color, a, base), anchor=anchor)


def perimeter_path(box, p):
    """Points along a rectangle's edge, from the top-left, for the first fraction p of it."""
    x0, y0, x1, y1 = box
    pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]
    total = 2 * (x1 - x0) + 2 * (y1 - y0)
    left = total * clamp(p)
    out = [pts[0]]
    for a, b in zip(pts, pts[1:]):
        seg = math.dist(a, b)
        if left <= 0:
            break
        if left >= seg:
            out.append(b)
            left -= seg
        else:
            f = left / seg
            out.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f))
            left = 0
    return out


def outline(d, box, p, color, width=5, alpha=1.0, dashed=False):
    """A rectangle that draws itself as p goes from 0 to 1."""
    if p <= 0 or alpha <= 0:
        return
    col = color + (int(255 * alpha),)
    pts = perimeter_path(box, p)
    if not dashed:
        d.line(pts, fill=col, width=width, joint="curve")
        return
    for a, b in zip(pts, pts[1:]):
        seg = math.dist(a, b)
        n = max(1, int(seg // 16))
        for i in range(0, n, 2):
            f0, f1 = i / n, min(1, (i + 1) / n)
            d.line([(a[0] + (b[0] - a[0]) * f0, a[1] + (b[1] - a[1]) * f0),
                    (a[0] + (b[0] - a[0]) * f1, a[1] + (b[1] - a[1]) * f1)], fill=col, width=width)


def arrow(d, p0, p1, lift, color, alpha, p=1.0, width=6):
    """A curved arrow over the top from p0 to p1, drawn to fraction p."""
    if alpha <= 0 or p <= 0:
        return
    col = color + (int(255 * alpha),)
    n = 30
    pts = []
    for i in range(n + 1):
        s = i / n
        if s > p:
            break
        x = lerp(p0[0], p1[0], s)
        y = lerp(p0[1], p1[1], s) - lift * math.sin(math.pi * s)
        pts.append((x, y))
    if len(pts) < 2:
        return
    d.line(pts, fill=col, width=width, joint="curve")
    if p >= 0.98:
        (tx, ty), (px, py) = pts[-1], pts[-3]
        ang = math.atan2(ty - py, tx - px)
        d.polygon([(tx + 8 * math.cos(ang), ty + 8 * math.sin(ang)),
                   (tx - 24 * math.cos(ang) + 14 * math.sin(ang), ty - 24 * math.sin(ang) - 14 * math.cos(ang)),
                   (tx - 24 * math.cos(ang) - 14 * math.sin(ang), ty - 24 * math.sin(ang) + 14 * math.cos(ang))],
                  fill=col)


def text_panel(img, items, y, a, width=980, edge=None, pad=34, gap=14):
    """A dark panel with centred lines. items: (text, size, bold, colour). Returns the panel's bottom."""
    if a <= 0:
        return y
    rows = []
    for s, size, bold, col in items:
        for ln in wrap(s, size, width - 2 * pad, bold):
            rows.append((ln, size, bold, col))
    h = sum(int(r[1] * 1.22) for r in rows) + gap * (len(items) - 1) + 2 * pad
    x0, x1 = (W - width) / 2, (W + width) / 2
    arr = np.asarray(img).copy()
    darken(arr, (x0, y, x1, y + h), 0.82 * a)
    img.paste(Image.fromarray(arr))
    d = ImageDraw.Draw(img, "RGBA")
    if edge:
        d.rounded_rectangle([x0, y, x1, y + h], radius=16, outline=edge + (int(255 * a),), width=3)
    yy = y + pad
    last = None
    for ln, size, bold, col in rows:
        if last is not None and (size, bold, col) != last:
            yy += gap
        text(d, (W / 2, yy), ln, size, a, bold, col, "ma")
        yy += int(size * 1.22)
        last = (size, bold, col)
    return y + h


# ---------------------------------------------------------------- examples and sign boxes
def pick(key, first_words):
    return [next(r for r in EX[key] if r["words"][0] == w) for w in first_words]


YQ = pick("yq", ["f11v.4.w4", "f75v.41.w4", "f79v.20.w9", "f82r.29.w9", "f77r.22.w9", "f77v.14.w5", "f79r.15.w2",
                 "f84v.7.w4"])
RA = pick("ra", ["f76r.8.w10", "f76v.6.w6", "f9r.7.w9", "f58r.9.w4"])
HERO_PAGE = "f11v"
HERO_PAIR = YQ[0]
CUT_LINE = next(l for l in EX["lines"] if l["line"] == "f76r.38")


def sign_boxes(r, grow=1.3, padx=6, pady=9):
    """Estimated box of the first word's last sign and the second word's first sign, in photograph pixels."""
    (a, b), (na, nb) = r["boxes"], r["signs"]
    swa, swb = (a[2] - a[0]) / na, (b[2] - b[0]) / nb
    last = (a[2] - swa * grow - padx, a[1] - pady, a[2] + padx, a[3] + pady)
    first = (b[0] - padx, b[1] - pady, b[0] + swb * grow + padx, b[3] + pady)
    return last, first


# ---------------------------------------------------------------- marks (a shape and a word for each result)
MARK_COLOUR = {"ruled out": YELLOW, "no key": YELLOW, "nothing": CYAN, "unlikely": CYAN, "no trace": WHITE,
               "open": MAGENTA}


def mark(d, kind, cx, cy, s, a):
    col = MARK_COLOUR[kind] + (int(255 * a),)
    if kind in ("ruled out", "no key"):
        d.line([(cx - s, cy - s), (cx + s, cy + s)], fill=col, width=7)
        d.line([(cx - s, cy + s), (cx + s, cy - s)], fill=col, width=7)
    elif kind == "nothing":
        d.ellipse([cx - s, cy - s, cx + s, cy + s], outline=col, width=6)
    elif kind == "unlikely":
        d.polygon([(cx - s, cy - s * 0.8), (cx + s, cy - s * 0.8), (cx, cy + s)], fill=col)
    elif kind == "no trace":
        for i in range(0, 12, 2):
            d.arc([cx - s, cy - s, cx + s, cy + s], i * 30, i * 30 + 20, fill=col, width=5)
    else:
        outline(d, (cx - s, cy - s, cx + s, cy + s), 1, MAGENTA, 4, a, dashed=True)
        text(d, (cx, cy + 2), "?", int(s * 1.5), a, True, MAGENTA, "mm")


def chips(img, rows, t0, t, a, top, step=84, stagger=0.2):
    """rows: (result word, label). Each chip flies in from the right: dark box, mark, label, result word."""
    for i, (kind, label) in enumerate(rows):
        u = ease((t - t0 - stagger * i) / 0.35)
        if u <= 0:
            continue
        x = 50 + (1 - u) * 1000
        y = top + i * step
        arr = np.asarray(img).copy()
        darken(arr, (x, y, x + 980, y + step - 10), 0.85 * a)
        img.paste(Image.fromarray(arr))
        d = ImageDraw.Draw(img, "RGBA")
        mark(d, kind, x + 46, y + (step - 10) / 2, 22, a)
        text(d, (x + 92, y + (step - 10) / 2), label, 42, a, True, WHITE, "lm")
        text(d, (x + 955, y + (step - 10) / 2), kind, 40, a, True, MARK_COLOUR[kind], "rm")


# ---------------------------------------------------------------- timeline (seconds)
T1, T2, T3, T4, T5, T6, T7, T7B, T7C, T8, T9, T10, END = (0.0, 3.0, 8.0, 14.0, 20.0, 26.0, 31.0, 34.0, 37.0,
                                                           40.0, 48.0, 51.9, 53.9)
SECONDS = END
NFRAMES = int(round(FPS * SECONDS))


def drift(bg, t, t0, t1, dim):
    """A slow pan down a page, darkened so the text on top reads, but the page still shows."""
    u = clamp((t - t0) / max(0.1, t1 - t0))
    y = lerp(0, bg.height - H, u)
    x = lerp(0, bg.width - W, 0.5 + 0.3 * math.sin(u * 2))
    img = bg.crop((int(x), int(y), int(x) + W, int(y) + H))
    arr = np.asarray(img).copy()
    darken(arr, (0, 0, W, H), dim)
    return Image.fromarray(arr)


def headline(img, s, a, y=250, color=YELLOW, size=62):
    return text_panel(img, [(s, size, True, color)], y, a, pad=26)


# ---------------------------------------------------------------- the hero page (card 1 and card 7a)
class Pyramid:
    def __init__(self, img):
        self.levels = [img]
        while self.levels[-1].width > 900:
            im = self.levels[-1]
            self.levels.append(im.resize((im.width // 2, im.height // 2), Image.LANCZOS))

    def view(self, cx, cy, w):
        h = w * H / W
        per = w / W
        lv = 0
        while lv + 1 < len(self.levels) and per / (2 ** (lv + 1)) >= 1.0:
            lv += 1
        s = 2 ** lv
        box = ((cx - w / 2) / s, (cy - h / 2) / s, (cx + w / 2) / s, (cy + h / 2) / s)
        return self.levels[lv].transform((W, H), Image.EXTENT, box, resample=Image.BICUBIC, fillcolor=BGC)


def to_screen(cam, x, y):
    cx, cy, w = cam
    k = W / w
    return (x - cx) * k + W / 2, (y - cy) * k + H / 2


def scene_open(t):
    pw, ph = _size(HERO_PAGE)
    u = ease(t / T2)
    cam = (pw * 0.52, ph * 0.5, lerp(ph * W / H * 0.995, ph * W / H * 0.85, u))
    img = HERO_PYR.view(*cam)
    a = fade(t, 0.0, T2 + 1, 0.3)
    b = text_panel(img, [("A book nobody can read.", 64, True, WHITE),
                         ("Here is everything we tried.", 58, True, CYAN)], 1040, a)
    text_panel(img, [(CREDIT, 40, False, SOFT)], b + 24, a, pad=18)
    return img


def scene_line(t):
    """Card 7a: the real line, two words boxed, the last and first sign outlined."""
    tt = t - T7
    (a_, b_) = HERO_PAIR["boxes"]
    px, py = (a_[0] + b_[2]) / 2, (min(a_[1], b_[1]) + max(a_[3], b_[3])) / 2
    w = lerp(900, 580, ease(tt / 0.7)) - 30 * tt / 3
    cam = (px, py + 30, w)
    img = HERO_PYR.view(*cam)
    arr = np.asarray(img).copy()
    _, sy0 = to_screen(cam, 0, min(a_[1], b_[1]) - 22)
    _, sy1 = to_screen(cam, 0, max(a_[3], b_[3]) + 22)
    darken(arr, (0, 0, W, sy0), 0.55)
    darken(arr, (0, sy1, W, H), 0.55)
    img = Image.fromarray(arr)
    d = ImageDraw.Draw(img, "RGBA")
    al = fade(t, T7, T7B, 0.15)
    for j, b in enumerate((a_, b_)):
        x0, y0 = to_screen(cam, b[0] - 8, b[1] - 12)
        x1, y1 = to_screen(cam, b[2] + 8, b[3] + 12)
        outline(d, (x0, y0, x1, y1), ease((tt - 0.3 - 0.15 * j) / 0.4), CYAN, 4, al)
    last, first = sign_boxes(HERO_PAIR)
    sl = to_screen(cam, last[0], last[1]) + to_screen(cam, last[2], last[3])
    sf = to_screen(cam, first[0], first[1]) + to_screen(cam, first[2], first[3])
    outline(d, sl, ease((tt - 0.7) / 0.35), YELLOW, 6, al)
    outline(d, sf, ease((tt - 0.9) / 0.35), MAGENTA, 6, al)
    arrow(d, ((sl[0] + sl[2]) / 2, sl[1] - 8), ((sf[0] + sf[2]) / 2, sf[1] - 8), 95, WHITE, al,
          ease((tt - 1.1) / 0.4))
    la = al * ease((tt - 0.8) / 0.3)
    lx, ly = (sl[0] + sl[2]) / 2, sl[3]
    fx = (sf[0] + sf[2]) / 2
    arr = np.asarray(img).copy()
    for cx_ in (lx - 150, fx + 150):
        darken(arr, (cx_ - 135, ly + 116, cx_ + 135, ly + 230), 0.75 * la)
    img.paste(Image.fromarray(arr))
    d = ImageDraw.Draw(img, "RGBA")
    d.line([(lx, ly + 4), (lx - 150, ly + 120)], fill=YELLOW + (int(255 * la),), width=4)
    text(d, (lx - 150, ly + 126), "last sign", 44, la, True, YELLOW, "ma")
    text(d, (lx - 150, ly + 176), "of a word", 40, la, False, WHITE, "ma")
    d.line([(fx, ly + 4), (fx + 150, ly + 120)], fill=MAGENTA + (int(255 * la),), width=4)
    text(d, (fx + 150, ly + 126), "first sign", 44, la, True, MAGENTA, "ma")
    text(d, (fx + 150, ly + 176), "of the next", 40, la, False, WHITE, "ma")
    headline(img, "The core find", al, color=YELLOW)
    text_panel(img, [("The end of one word steers the start of the next.", 60, True, WHITE)], 1290, al)
    return img


# ---------------------------------------------------------------- card 2: the numbers
def scene_numbers(t):
    img = drift(BGS["f75r"], t, T2, T3, 0.72)
    a = fade(t, T2, T3, 0.25)
    d = ImageDraw.Draw(img, "RGBA")
    rows = [(434, "tries", CYAN, ""), (5726, "tests on the book", YELLOW, "at least "), (226, "pages", MAGENTA, "")]
    for i, (n, lab, col, pre) in enumerate(rows):
        u = ease((t - T2 - 0.15 - 0.3 * i) / 1.2)
        if u <= 0:
            continue
        y = 380 + i * 360
        arr = np.asarray(img).copy()
        darken(arr, (90, y, 990, y + 300), 0.8 * a)
        img.paste(Image.fromarray(arr))
        d = ImageDraw.Draw(img, "RGBA")
        outline(d, (90, y, 990, y + 300), 1, col, 3, a)
        text(d, (W / 2, y + 30), pre + f"{int(round(n * u)):,}", 130, a, True, col, "ma")
        text(d, (W / 2, y + 190), lab, 56, a, True, WHITE, "ma")
    return img


# ---------------------------------------------------------------- card 3 and 4: chips
HIDING = [("ruled out", "Every other word, columns"), ("nothing", "First signs of the lines"),
          ("nothing", "Labels used like names"), ("unlikely", "One code word a word"),
          ("no trace", "Half message, half filler"), ("open", "A quarter is message"),
          ("open", "A word for each letter"), ("open", "Loose word codes"), ("open", "Only the rare words"),
          ("open", "Sign order, spaces ignored"), ("open", "Small choices, gap widths"),
          ("open", "A key in the word order")]
CIPHERS = [("no key", "Fixed table to Latin"), ("nothing", "One sign for each letter"), ("nothing", "Wheels"),
           ("unlikely", "Code books"), ("unlikely", "Shortened Latin"), ("nothing", "A known language"),
           ("unlikely", "A letter as a run of signs"), ("ruled out", "Words re-ordered by a rule"),
           ("no trace", "Message in half the words"), ("nothing", "Sign lists as keys")]


def tally(rows):
    order = ["ruled out", "no key", "nothing", "unlikely", "no trace", "open"]
    n = {k: sum(1 for r in rows if r[0] == k) for k in order}
    return ", ".join(f"{n[k]} {k}" for k in order if n[k])


def scene_hiding(t):
    img = drift(BGS["f77r"], t, T3, T4, 0.72)
    a = fade(t, T3, T4, 0.25)
    headline(img, "Where could a message hide?", a)
    chips(img, HIDING, T3 + 0.15, t, a, 420, 84, 0.2)
    text_panel(img, [(tally(HIDING), 40, True, WHITE)], 1440, a * ease((t - T3 - 2.6) / 0.3), width=1050, pad=10)
    return img


def scene_ciphers(t):
    img = drift(BGS["f79r"], t, T4, T5, 0.72)
    a = fade(t, T4, T5, 0.25)
    headline(img, "Ciphers and keys we tried", a)
    chips(img, CIPHERS, T4 + 0.15, t, a, 420, 86, 0.22)
    text_panel(img, [("No key found.", 64, True, YELLOW)], 1310, a * ease((t - T4 - 2.5) / 0.3))
    return img


# ---------------------------------------------------------------- card 5: the onion
ONION = [(39.6, "At the start"), (23.3, "Which signs are common"), (11.5, "Each sign leans on two before"),
         (10.8, "Style, section, page"), (10.65, "Line starts and ends"), (10.63, "Copying a nearby word")]


def scene_onion(t):
    img = drift(BGS["f82r"], t, T5, T6, 0.74)
    a = fade(t, T5, T6, 0.25)
    tt = t - T5
    headline(img, "Peel the patterns, layer by layer", a, size=58)
    d = ImageDraw.Draw(img, "RGBA")
    cx, cy = W / 2, 560
    for i in range(6):
        r = 190 - i * 24
        lift = ease((tt - 0.5 - 0.5 * i) / 0.5)
        if lift >= 1:
            continue
        col = YELLOW if lift > 0 else CYAN
        al = a * (1 - lift)
        yy = cy - lift * 260
        d.ellipse([cx - r, yy - r * 0.55, cx + r, yy + r * 0.55], outline=col + (int(255 * al),), width=5)
    core = 60
    d.ellipse([cx - core, cy - core * 0.6, cx + core, cy + core * 0.6], fill=MAGENTA + (int(200 * a),))
    text(d, (cx, cy), "core", 40, a, True, BGC, "mm")
    text(d, (W / 2, 790), "bits of surprise a word", 40, a, False, SOFT, "ma")
    for i, (v, lab) in enumerate(ONION):
        u = ease((tt - 0.25 - 0.5 * i) / 0.3)
        if u <= 0:
            continue
        y = 860 + i * 74
        bw = 430 * v / 39.6 * u
        d.rectangle([90, y, 90 + bw, y + 52], fill=CYAN + (int(230 * a),))
        text(d, (90 + bw + 14, y + 26), f"{v:g}", 44, a, True, WHITE, "lm")
        text(d, (990, y + 26), lab, 40, a, False, WHITE, "rm")
    ca = a * ease((tt - 3.4) / 0.3)
    text_panel(img, [("The core: about 10.6, unexplained", 56, True, MAGENTA)], 1330, ca, edge=MAGENTA, pad=24)
    return img


# ---------------------------------------------------------------- card 6: how the text is built
def scene_built(t):
    img = drift(BGS["f103r"], t, T6, T7, 0.72)
    a = fade(t, T6, T7, 0.25)
    headline(img, "How the text is built", a)
    for i, (s, col) in enumerate((("About 25 signs carry it", CYAN), ("The spaces are real", YELLOW),
                                  ("A word list adds nothing", MAGENTA))):
        u = ease((t - T6 - 0.3 - 0.35 * i) / 0.35)
        y = 560 + i * 250
        text_panel(img, [(s, 60, True, WHITE)], y, a * u, edge=col)
    return img


# ---------------------------------------------------------------- card 7b, 7c: the grid and the avoided pair
CELL_W, CELL_H = 470, 180


def crop_pair(r):
    (a, b) = r["boxes"]
    last, first = sign_boxes(r)
    x0, y0 = min(a[0], b[0]) - 28, min(a[1], b[1]) - 30
    x1, y1 = max(a[2], b[2]) + 28, max(a[3], b[3]) + 30
    bw, bh = x1 - x0, y1 - y0
    if bw / bh < CELL_W / CELL_H:
        nw = bh * CELL_W / CELL_H
        x0, x1 = (x0 + x1) / 2 - nw / 2, (x0 + x1) / 2 + nw / 2
    else:
        nh = bw * CELL_H / CELL_W
        y0, y1 = (y0 + y1) / 2 - nh / 2, (y0 + y1) / 2 + nh / 2
    with Image.open(photo(r["image"])) as im:
        crop = im.crop((int(x0), int(y0), int(x1), int(y1))).convert("RGB")
    k = CELL_W / crop.width
    crop = crop.resize((CELL_W, int(round(crop.height * k))), Image.LANCZOS)

    def tr(bx):
        return ((bx[0] - int(x0)) * k, (bx[1] - int(y0)) * k, (bx[2] - int(x0)) * k, (bx[3] - int(y0)) * k)
    return crop, tr(last), tr(first)


def crop_sign(r, which, enlarge=1.4, left=150, right=25, pad=45):
    """One sign cut from its word at full size, enlarged at most `enlarge` times, with its outline box."""
    last, first = sign_boxes(r)
    if which == "last":
        box = last
        x0, x1 = box[0] - left, box[2] + right
    else:
        box = first
        x0, x1 = box[0] - right, box[2] + left
    y0, y1 = box[1] - pad, box[3] + pad
    with Image.open(photo(r["image"])) as im:
        crop = im.crop((int(x0), int(y0), int(x1), int(y1))).convert("RGB")
    crop = crop.resize((int(crop.width * enlarge), int(crop.height * enlarge)), Image.LANCZOS)
    k = enlarge
    return crop, ((box[0] - int(x0)) * k, (box[1] - int(y0)) * k, (box[2] - int(x0)) * k, (box[3] - int(y0)) * k)


def scene_grid(t):
    img = drift(BGS["f84v"], t, T7B, T7C, 0.8)
    a = fade(t, T7B, T7C, 0.12)
    headline(img, "3,085 times. Chance: 1,781.", a)
    d = ImageDraw.Draw(img, "RGBA")
    for i, (c, bl, bf, x, y) in enumerate(GRID):
        u = ease((t - T7B + 0.25 - 0.05 * i) / 0.35)      # the first crops are already on their way in
        if u <= 0:
            continue
        xs = x + (1 - u) * (W + 40 - x)
        img.paste(c, (int(xs), y))
        d = ImageDraw.Draw(img, "RGBA")
        outline(d, (xs + bl[0], y + bl[1], xs + bl[2], y + bl[3]), ease((t - T7B - 0.3 - 0.05 * i) / 0.35),
                YELLOW, 5, a)
        outline(d, (xs + bf[0], y + bf[1], xs + bf[2], y + bf[3]), ease((t - T7B - 0.45 - 0.05 * i) / 0.35),
                MAGENTA, 5, a)
    gb = GRID[-1][4] + CELL_H + 30
    for j, (col, s) in enumerate(((YELLOW, "ends with the sign typed y"), (MAGENTA, "next starts with the sign typed q"))):
        yy = gb + j * 62
        outline(d, (70, yy, 110, yy + 48), 1, col, 5, a)
        text(d, (134, yy + 24), s, 42, a, False, WHITE, "lm")
    return img


def scene_avoid(t):
    img = drift(BGS["f84v"], t, T7B, T8, 0.8)
    a = fade(t, T7C, T8, 0.12)
    headline(img, "Rare: 98 times. Chance: 655.", a, color=MAGENTA, size=60)
    (yi, yb), (ai, ab) = AVOID
    u = ease((t - T7C) / 0.4)
    top = 560
    lx = int(60 - (1 - u) * 500)
    rx = int(W - 60 - ai.width + (1 - u) * 500)
    img.paste(yi, (lx, top))
    img.paste(ai, (rx, top))
    d = ImageDraw.Draw(img, "RGBA")
    outline(d, (lx + yb[0], top + yb[1], lx + yb[2], top + yb[3]), ease((t - T7C - 0.3) / 0.4), YELLOW, 6, a)
    outline(d, (rx + ab[0], top + ab[1], rx + ab[2], top + ab[3]), ease((t - T7C - 0.3) / 0.4), MAGENTA, 6, a)
    text(d, (lx + yi.width / 2, top + yi.height + 14), "ends: sign typed y", 40, a, True, YELLOW, "ma")
    text(d, (rx + ai.width / 2, top + ai.height + 14), "starts: sign typed a", 40, a, True, MAGENTA, "ma")
    ym = top + yi.height / 2
    x0, x1 = lx + yi.width + 14, rx - 14
    pl = ease((t - T7C - 0.5) / 0.4)
    for i in range(0, 8, 2):
        if i / 8 <= pl:
            d.line([(lerp(x0, x1, i / 8), ym), (lerp(x0, x1, (i + 1) / 8), ym)], fill=WHITE + (int(255 * a),), width=7)
    text(d, ((x0 + x1) / 2, ym - 26), "rare", 42, a * pl, True, WHITE, "md")
    text_panel(img, [("First seen by Currier, 1976.", 54, True, CYAN), ("Measured by Smith and Ponzi, 2019.", 54, True, CYAN)],
               1180, a, width=1024, pad=22)
    return img


# ---------------------------------------------------------------- card 8: what our code does next
def sub(img, s, a):
    return text_panel(img, [(s, 56, True, CYAN)], 400, a, pad=20)


def diag_cut(img, t, t0, a):
    tt = t - t0
    sub(img, "Cut the writing every way", a)
    l = CUT_LINE
    x0 = min(b[0] for b in l["boxes"]) - 20
    words = l["boxes"]
    names = ["at the spaces", "every two signs", "after one chosen sign", "at the tall signs"]
    cuts = [[(words[i][2] + words[i + 1][0]) / 2 for i in range(len(words) - 1)], [], [], []]
    for j, (b, n) in enumerate(zip(words, l["signs"])):
        sw = (b[2] - b[0]) / n
        cuts[1] += [b[0] + sw * k for k in range(2, n, 2)] + ([b[2] + 6] if j < len(words) - 1 else [])
    for j, k in l["chosen"]:
        b, n = words[j], l["signs"][j]
        cuts[2].append(b[0] + (b[2] - b[0]) / n * (k + 1))
    for j, k in l["tall"]:
        b, n = words[j], l["signs"][j]
        cuts[3].append(b[0] + (b[2] - b[0]) / n * k)
    d = ImageDraw.Draw(img, "RGBA")
    for r in range(4):
        y = 540 + r * 190
        img.paste(LINE_IMG, (int((W - LINE_IMG.width) / 2), y))
        d = ImageDraw.Draw(img, "RGBA")
        ox = (W - LINE_IMG.width) / 2 - x0 * LINE_K
        p = clamp((tt - 0.15 - 0.3 * r) / 0.35)
        right = ox + (x0 + p * (LINE_IMG.width / LINE_K + 10)) * LINE_K
        for cx_ in cuts[r]:
            sx = ox + cx_ * LINE_K
            if sx <= right:
                d.line([(sx, y - 6), (sx, y + LINE_IMG.height + 6)], fill=YELLOW + (int(255 * a),), width=4)
        text(d, (W / 2, y + LINE_IMG.height + 8), names[r], 40, a, False, WHITE, "ma")
    n = int(187000 * ease((tt - 0.1) / 1.3))
    text(d, (W / 2, 1320), f"about {n:,} ways", 60, a, True, YELLOW, "ma")


def diag_peel(img, t, t0, a):
    tt = t - t0
    sub(img, "Peel the patterns, keep the best cuts", a)
    d = ImageDraw.Draw(img, "RGBA")
    before = [0.95, 0.8, 0.66, 0.5, 0.38]
    after = [0.55, 0.9, 0.42, 0.75, 0.6]
    u = ease((tt - 0.8) / 0.6)
    vals = [lerp(b, c, u) for b, c in zip(before, after)]
    order = sorted(range(5), key=lambda i: -vals[i])
    names = ["cut A", "cut B", "cut C", "cut D", "cut E"]
    # a layer lifts off the stack
    lift = ease((tt - 0.2) / 0.6)
    la = a * (1 - lift)
    if la > 0:
        y = 580 - lift * 200
        outline(d, (120, y, 960, y + 60), 1, MAGENTA, 5, la, dashed=True)
        text(d, (W / 2, y + 30), "a layer of pattern", 40, la, True, MAGENTA, "mm")
    for rank, i in enumerate(order):
        y = 700 + rank * 110
        bw = 760 * vals[i]
        d.rectangle([200, y, 200 + bw, y + 80], fill=CYAN + (int(220 * a),))
        text(d, (180, y + 40), names[i], 40, a, True, WHITE, "rm")
    text_panel(img, [("re-pick after every layer", 50, True, YELLOW)], 1290, a, pad=18)


def diag_keys(img, t, t0, a):
    tt = t - t0
    sub(img, "Try keys", a)
    d = ImageDraw.Draw(img, "RGBA")
    for i, (c, _) in enumerate(KEY_SIGNS):
        if c.height > 130:
            c = c.resize((int(c.width * 130 / c.height), 130), Image.LANCZOS)
        y = 520 + i * 160
        img.paste(c, (200 - c.width // 2, y))
        d = ImageDraw.Draw(img, "RGBA")
        arrow(d, (200 + c.width / 2 + 16, y + c.height / 2), (420, y + c.height / 2), 0, WHITE, a, 1, 4)
        outline(d, (440, y + 5, 540, y + c.height - 5), 1, WHITE, 4, a, dashed=True)
        flick = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(tt * 18 + i * 1.7))
        text(d, (490, y + c.height / 2), "?", 56, a * flick, True, MAGENTA, "mm")
    # the chip: 16 threads, 14 lit
    cx0, cy0, cs = 650, 560, 70
    for k in range(16):
        gx, gy = k % 4, k // 4
        box = (cx0 + gx * (cs + 10), cy0 + gy * (cs + 10), cx0 + gx * (cs + 10) + cs, cy0 + gy * (cs + 10) + cs)
        if k < 14:
            pulse = 0.6 + 0.4 * math.sin(tt * 9 + k)
            d.rectangle(box, fill=CYAN + (int(230 * a * pulse),))
        else:
            outline(d, box, 1, SOFT, 3, a, dashed=True)
    text(d, (cx0 + 2 * (cs + 10) - 5, cy0 + 4 * (cs + 10) + 10), "14 of 16", 40, a, True, WHITE, "ma")
    text(d, (cx0 + 2 * (cs + 10) - 5, cy0 + 4 * (cs + 10) + 58), "processor threads", 40, a, True, WHITE, "ma")
    text_panel(img, [("6 to 7 million key changes a second", 52, True, YELLOW)], 1190, a, pad=18)
    text(d, (W / 2, 1320), "No sign is given a letter", 40, a, False, SOFT, "ma")


def diag_beat(img, t, t0, a):
    tt = t - t0
    sub(img, "Beat 20 copies with no message", a)
    d = ImageDraw.Draw(img, "RGBA")
    base = 1170
    rng = [0.42, 0.55, 0.38, 0.5, 0.6, 0.45, 0.52, 0.4, 0.58, 0.47, 0.36, 0.53, 0.49, 0.44, 0.57, 0.41, 0.5,
           0.46, 0.54, 0.39]
    u = ease((tt - 0.1) / 0.6)
    for i, v in enumerate(rng):
        x = 110 + i * 34
        h = 520 * v * u
        d.rectangle([x, base - h, x + 22, base], fill=SOFT + (int(120 * a),))
    top_copies = base - 520 * max(rng) * u
    outline(d, (100, top_copies, 790, top_copies + 1), 1, WHITE, 3, a, dashed=True)
    text(d, (445, base + 14), "20 copies with no message", 40, a, False, WHITE, "ma")
    # the book: a dashed marker and a question mark, because the test has not been run yet
    hb = 540 * ease((tt - 0.4) / 0.6)
    outline(d, (860, base - hb, 940, base), 1, YELLOW, 6, a, dashed=True)
    text(d, (900, base - hb - 14), "?", 60, a * clamp(hb / 520), True, YELLOW, "md")
    text(d, (900, base + 14), "the book", 40, a, True, YELLOW, "ma")
    text_panel(img, [("Only if the book stands clear do we believe it.", 54, True, WHITE)], 1250, a, pad=20)


def scene_next(t):
    img = drift(BGS["f108r"], t, T8, T9, 0.8)
    a = fade(t, T8, T9, 0.2)
    headline(img, "What our code does next", a, y=240, size=60)
    k = min(3, int((t - T8) // 2))
    t0 = T8 + 2 * k
    sa = fade(t, t0, t0 + 2, 0.12) * a
    [diag_cut, diag_peel, diag_keys, diag_beat][k](img, t, t0, sa)
    return img


# ---------------------------------------------------------------- cards 9 and 10
def scene_still(t):
    img = drift(BGS["f79r"], t, T9, T10, 0.72)
    a = fade(t, T9, T10, 0.25)
    b = text_panel(img, [("Still open:", 60, True, MAGENTA), ("is it meaning, or a writing habit?", 60, True, WHITE)],
                   420, a, edge=MAGENTA)
    text_panel(img, [("Next:", 60, True, CYAN), ("a card with holes.", 58, True, WHITE),
                     ("A key in word order.", 58, True, WHITE)], b + 60, a * ease((t - T9 - 0.4) / 0.3), edge=CYAN)
    return img


def scene_end(t):
    img = drift(BGS["f77r"], t, T10 - 4, END, 0.8)
    a = fade(t, T10, END + 5, 0.15)
    b = text_panel(img, [("Not read.", 68, True, YELLOW), ("No word has a meaning.", 58, True, WHITE),
                         ("AI did this work; no person has checked it.", 56, True, WHITE),
                         ("(AI: artificial intelligence)", 40, False, SOFT)], 330, a, edge=YELLOW)
    text_panel(img, [(CREDIT, 40, False, SOFT)], b + 50, a, pad=20)
    return img


# ---------------------------------------------------------------- frame
def progress(img, t):
    ImageDraw.Draw(img).rectangle([0, 0, int(W * t / SECONDS), 7], fill=CYAN)


def frame(t):
    for t_end, fn in ((T2, scene_open), (T3, scene_numbers), (T4, scene_hiding), (T5, scene_ciphers),
                      (T6, scene_onion), (T7, scene_built), (T7B, scene_line), (T7C, scene_grid), (T8, scene_avoid),
                      (T9, scene_next), (T10, scene_still)):
        if t < t_end:
            img = fn(t)
            break
    else:
        img = scene_end(t)
    img = img.convert("RGB")
    progress(img, t)
    return img


def setup():
    global HERO_PYR, GRID, AVOID, BGS, LINE_IMG, LINE_K, KEY_SIGNS
    with Image.open(photo(HERO_PAGE)) as im:
        HERO_PYR = Pyramid(im.convert("RGB"))
    GRID = []
    for i, r in enumerate(YQ):
        c, bl, bf = crop_pair(r)
        GRID.append((c, bl, bf, 40 + (i % 2) * (CELL_W + 60), 470 + (i // 2) * (CELL_H + 20)))
    AVOID = (crop_sign(YQ[3], "last"), crop_sign(RA[0], "first"))
    KEY_SIGNS = [crop_sign(YQ[0], "last", 1.5, 10, 10, 6), crop_sign(YQ[0], "first", 1.5, 10, 10, 6),
                 crop_sign(RA[0], "last", 1.5, 10, 10, 6), crop_sign(RA[1], "first", 1.5, 10, 10, 6)]
    BGS = {p: load(p, 0.56) for p in ("f75r", "f77r", "f79r", "f82r", "f84v", "f103r", "f108r")}
    l = CUT_LINE
    x0, y0 = min(b[0] for b in l["boxes"]) - 20, min(b[1] for b in l["boxes"]) - 20
    x1, y1 = max(b[2] for b in l["boxes"]) + 20, max(b[3] for b in l["boxes"]) + 20
    with Image.open(photo(l["image"])) as im:
        LINE_IMG = im.crop((x0, y0, x1, y1)).convert("RGB")
    LINE_K = 1.0


def main():
    set_low_priority()
    setup()
    if "--still" in sys.argv:
        i = sys.argv.index("--still")
        frame(float(sys.argv[i + 1])).save(sys.argv[i + 2])
        return
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "23",
           "-maxrate", "4500k", "-bufsize", "9000k", "-pix_fmt", "yuv420p", "-threads", "2",
           "-movflags", "+faststart", "-frames:v", str(NFRAMES), str(OUT)]
    flags = getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0)
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, creationflags=flags)
    for n in range(NFRAMES):
        proc.stdin.write(frame(n / FPS).tobytes())
        if n % 150 == 0:
            print(f"frame {n}/{NFRAMES}", flush=True)
    proc.stdin.close()
    proc.wait()
    print("done", OUT.name)


if __name__ == "__main__":
    main()
