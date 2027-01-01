"""Render work/video/voynich-short.mp4: a 9:16 short (1080x1920, 30 frames a second, no sound, under 54 seconds)
about one finding: the end of one word steers the start of the next.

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
SECONDS = 53.8
NFRAMES = int(round(FPS * SECONDS))
SAFE_TOP, SAFE_BOTTOM = 220, H - 380

CYAN = (34, 211, 238)
YELLOW = (250, 204, 21)
MAGENTA = (224, 64, 251)
WHITE = (255, 255, 255)
SOFT = (201, 209, 238)
BGC = (11, 14, 28)
CREDIT = "Images: Beinecke Rare Book and Manuscript Library, Yale University"

# timeline (seconds)
C1, C2, C3, C4, C4B, C4C, C5, C6, C7, C8 = 0.0, 5.0, 11.0, 20.0, 26.6, 30.4, 33.8, 39.8, 45.8, 50.8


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


# ---------------------------------------------------------------- the hero page (cards 1 to 3)
HERO_PAGE = "f11v"


def pick(key, first_words):
    out = []
    for w in first_words:
        r = next(r for r in EX[key] if r["words"][0] == w)
        out.append(r)
    return out


YQ = pick("yq", ["f11v.4.w4", "f75v.41.w4", "f79v.20.w9", "f82r.29.w9", "f77r.22.w9", "f77v.14.w5", "f79r.15.w2",
                 "f84v.7.w4"])
RA = pick("ra", ["f76r.8.w10", "f76v.6.w6", "f9r.7.w9", "f58r.9.w4", "f104r.39.w7", "f108v.26.w10"])
HERO_PAIR = YQ[0]


def sign_boxes(r, grow=1.3, padx=6, pady=9):
    """Estimated box of the first word's last sign and the second word's first sign, in photograph pixels."""
    (a, b), (na, nb) = r["boxes"], r["signs"]
    swa, swb = (a[2] - a[0]) / na, (b[2] - b[0]) / nb
    last = (a[2] - swa * grow - padx, a[1] - pady, a[2] + padx, a[3] + pady)
    first = (b[0] - padx, b[1] - pady, b[0] + swb * grow + padx, b[3] + pady)
    return last, first


class Pyramid:
    def __init__(self, img):
        self.levels = [img]
        while self.levels[-1].width > 900:
            im = self.levels[-1]
            self.levels.append(im.resize((im.width // 2, im.height // 2), Image.LANCZOS))

    def view(self, cx, cy, w):
        """The 9:16 window of width w (in full-size pixels) centred on (cx, cy), as a W x H image."""
        h = w * H / W
        per = w / W                      # full-size pixels per screen pixel
        lv = 0
        while lv + 1 < len(self.levels) and per / (2 ** (lv + 1)) >= 1.0:
            lv += 1
        s = 2 ** lv
        im = self.levels[lv]
        box = ((cx - w / 2) / s, (cy - h / 2) / s, (cx + w / 2) / s, (cy + h / 2) / s)
        return im.transform((W, H), Image.EXTENT, box, resample=Image.BICUBIC, fillcolor=BGC)


def hero_cam(t):
    """Camera on the hero page: (centre x, centre y, width) in full-size pixels."""
    pw, ph = _size(HERO_PAGE)
    (a, b) = HERO_PAIR["boxes"]
    px, py = (a[0] + b[2]) / 2, (min(a[1], b[1]) + max(a[3], b[3])) / 2
    start = (pw * 0.52, ph * 0.5, ph * W / H * 0.995)
    one = (pw * 0.55, ph * 0.5, start[2] * 0.86)
    two0 = (1330, 2230, 1180)
    two1 = (1350, 2240, 1060)
    three0 = (px, py + 30, 580)
    three1 = (px, py + 30, 545)
    if t < C2:
        u = ease(t / (C2 - C1))
        return tuple(lerp(s, e, u) for s, e in zip(start, one))
    if t < C3:
        u1 = ease((t - C2) / 1.6)
        u2 = (t - C2) / (C3 - C2)
        mid = tuple(lerp(s, e, u1) for s, e in zip(one, two0))
        return tuple(lerp(m, lerp(two0[i], two1[i], u2), u1) for i, m in enumerate(mid))
    u1 = ease((t - C3) / 1.6)
    u2 = (t - C3) / (C4 - C3)
    mid = tuple(lerp(s, e, u1) for s, e in zip(two1, three0))
    return tuple(lerp(m, lerp(three0[i], three1[i], u2), u1) for i, m in enumerate(mid))


def to_screen(cam, x, y):
    cx, cy, w = cam
    k = W / w
    return (x - cx) * k + W / 2, (y - cy) * k + H / 2


def scene_hero(t):
    cam = hero_cam(t)
    img = HERO_PYR.view(*cam)
    a = np.asarray(img).copy()
    d = None
    if t >= C3:
        # dim all but the line
        (wa, wb) = HERO_PAIR["boxes"]
        _, sy0 = to_screen(cam, 0, min(wa[1], wb[1]) - 22)
        _, sy1 = to_screen(cam, 0, max(wa[3], wb[3]) + 22)
        k = 0.5 * ease((t - C3 - 1.2) / 0.8)
        darken(a, (0, 0, W, sy0), k)
        darken(a, (0, sy1, W, H), k)
    if C2 + 1.8 <= t < C3:
        # a cyan measuring line sweeping down over the writing
        u = ((t - C2 - 1.8) / 3.0) % 1.0
        _, ya = to_screen(cam, 0, 1960)
        _, yb = to_screen(cam, 0, 2480)
        y = int(lerp(ya, yb, u))
        al = fade(t, C2 + 1.8, C3 - 0.2, 0.4)
        if 0 <= y < H - 4:
            band = a[y:y + 4].astype(np.float32)
            a[y:y + 4] = (band * (1 - 0.8 * al) + np.array(CYAN, np.float32) * 0.8 * al).astype(np.uint8)
    img = Image.fromarray(a)
    d = ImageDraw.Draw(img, "RGBA")
    if t < C2:
        al = fade(t, 0.3, C2 - 0.05, 0.5)
        text_panel(img, [("A book from the 1400s that nobody can read.", 64, True, WHITE)], 1180, al)
        d = ImageDraw.Draw(img, "RGBA")
        text_panel(img, [(CREDIT, 40, False, SOFT)], 1400, al, width=960, pad=18)
    elif t < C3:
        al = fade(t, C2 + 0.2, C3 - 0.05)
        text_panel(img, [("We did not read it.", 66, True, WHITE), ("We measured it.", 66, True, CYAN)], 1230, al)
    else:
        al = fade(t, C3, C4, 0.3)
        (wa, wb) = HERO_PAIR["boxes"]
        for j, b in enumerate((wa, wb)):
            p = ease((t - C3 - 1.4 - 0.3 * j) / 0.7)
            x0, y0 = to_screen(cam, b[0] - 8, b[1] - 12)
            x1, y1 = to_screen(cam, b[2] + 8, b[3] + 12)
            outline(d, (x0, y0, x1, y1), p, CYAN, 4, al)
        last, first = sign_boxes(HERO_PAIR)
        sl = to_screen(cam, last[0], last[1]) + to_screen(cam, last[2], last[3])
        sf = to_screen(cam, first[0], first[1]) + to_screen(cam, first[2], first[3])
        pl = ease((t - C3 - 2.6) / 0.6)
        pf = ease((t - C3 - 3.0) / 0.6)
        outline(d, sl, pl, YELLOW, 6, al)
        outline(d, sf, pf, MAGENTA, 6, al)
        pa = ease((t - C3 - 3.6) / 0.6)
        arrow(d, ((sl[0] + sl[2]) / 2, sl[1] - 8), ((sf[0] + sf[2]) / 2, sf[1] - 8), 95, WHITE, al, pa)
        la = al * ease((t - C3 - 2.8) / 0.5)
        # labels, each with a short leader line, so colour is never the only sign
        lx, ly = (sl[0] + sl[2]) / 2, sl[3]
        fx, fy = (sf[0] + sf[2]) / 2, sf[3]
        arr = np.asarray(img).copy()
        for cx_ in (lx - 150, fx + 150):
            darken(arr, (cx_ - 135, ly + 116, cx_ + 135, ly + 230), 0.75 * la)
        img.paste(Image.fromarray(arr))
        d = ImageDraw.Draw(img, "RGBA")
        d.line([(lx, ly + 4), (lx - 150, ly + 120)], fill=YELLOW + (int(255 * la),), width=4)
        text(d, (lx - 150, ly + 126), "last sign", 44, la, True, YELLOW, "ma")
        text(d, (lx - 150, ly + 176), "of a word", 40, la, False, WHITE, "ma")
        d.line([(fx, fy + 4), (fx + 150, fy + 120)], fill=MAGENTA + (int(255 * la),), width=4)
        text(d, (fx + 150, fy + 126), "first sign", 44, la, True, MAGENTA, "ma")
        text(d, (fx + 150, fy + 176), "of the next", 40, la, False, WHITE, "ma")
        ta = fade(t, C3 + 3.4, C4, 0.4)
        text_panel(img, [("The end of one word steers the start of the next.", 64, True, WHITE)], 1290, ta)
    return img


# ---------------------------------------------------------------- example crops (card 4)
CELL_W, CELL_H = 470, 180


def make_crop(r, cell=(CELL_W, CELL_H), which="pair"):
    """Cut one example from the full-size photograph; return (image, outline boxes in crop pixels)."""
    (a, b) = r["boxes"]
    last, first = sign_boxes(r)
    if which == "pair":
        x0, y0 = min(a[0], b[0]) - 28, min(a[1], b[1]) - 30
        x1, y1 = max(a[2], b[2]) + 28, max(a[3], b[3]) + 30
    elif which == "last":
        x0, y0, x1, y1 = last[0] - 150, last[1] - 50, last[2] + 25, last[3] + 50
    else:
        x0, y0, x1, y1 = first[0] - 25, first[1] - 50, first[2] + 150, first[3] + 50
    cw, ch = cell
    # widen to the cell's shape, around the centre
    bw, bh = x1 - x0, y1 - y0
    if bw / bh < cw / ch:
        nw = bh * cw / ch
        x0, x1 = (x0 + x1) / 2 - nw / 2, (x0 + x1) / 2 + nw / 2
    else:
        nh = bw * ch / cw
        y0, y1 = (y0 + y1) / 2 - nh / 2, (y0 + y1) / 2 + nh / 2
    with Image.open(photo(r["image"])) as im:
        crop = im.crop((int(x0), int(y0), int(x1), int(y1))).convert("RGB")
    k = cw / crop.width
    crop = crop.resize((cw, int(round(crop.height * k))), Image.LANCZOS)

    def tr(bx):
        return ((bx[0] - int(x0)) * k, (bx[1] - int(y0)) * k, (bx[2] - int(x0)) * k, (bx[3] - int(y0)) * k)
    return crop, tr(last), tr(first)


def build_grid(rows, top):
    crops = []
    for i, r in enumerate(rows):
        c, bl, bf = make_crop(r)
        col, row = i % 2, i // 2
        x = 40 + col * (CELL_W + 60)
        y = top + row * (CELL_H + 20)
        crops.append((c, bl, bf, x, y, r["page"]))
    return crops


def draw_grid(img, crops, t0, t, a):
    d = ImageDraw.Draw(img, "RGBA")
    for i, (c, bl, bf, x, y, page) in enumerate(crops):
        u = ease((t - t0 - 0.12 * i) / 0.55)
        if u <= 0:
            continue
        xs = x + (1 - u) * (W + 40 - x)
        img.paste(c, (int(xs), y))
        d = ImageDraw.Draw(img, "RGBA")
        d.rectangle([xs - 1, y - 1, xs + c.width, y + c.height], outline=(60, 66, 100, int(255 * a)), width=2)
        pl = ease((t - t0 - 0.12 * i - 0.6) / 0.5)
        pf = ease((t - t0 - 0.12 * i - 0.85) / 0.5)
        outline(d, (xs + bl[0], y + bl[1], xs + bl[2], y + bl[3]), pl, YELLOW, 5, a)
        outline(d, (xs + bf[0], y + bf[1], xs + bf[2], y + bf[3]), pf, MAGENTA, 5, a)
    return d


def legend(d, y, a, end_sign, start_sign):
    for j, (col, s) in enumerate(((YELLOW, f"ends with the sign typed {end_sign}"),
                                  (MAGENTA, f"next starts with the sign typed {start_sign}"))):
        yy = y + j * 62
        outline(d, (70, yy, 110, yy + 48), 1, col, 5, a)
        text(d, (134, yy + 24), s, 42, a, False, WHITE, "lm")


def scene_examples(t):
    img = Image.new("RGB", (W, H), BGC)
    if t < C4B:
        a = fade(t, C4, C4B, 0.3)
        text_panel(img, [("This pair: 3,085 times.", 62, True, YELLOW), ("Chance: 1,781.", 62, True, WHITE)],
                   236, a)
        d = draw_grid(img, GRID_YQ, C4 + 0.2, t, a)
        gb = GRID_YQ[-1][4] + CELL_H + 30
        legend(d, gb, a * ease((t - C4 - 1.2) / 0.5), "y", "q")
        text(d, (W / 2, gb + 140), "Each picture: two neighbouring words, cut from the page", 40,
             a * ease((t - C4 - 1.2) / 0.5), False, SOFT, "ma")
    elif t < C4C:
        a = fade(t, C4B, C4C, 0.3)
        text_panel(img, [("This pair: 3 times", 62, True, YELLOW), ("as often as chance.", 62, True, WHITE)],
                   236, a)
        d = draw_grid(img, GRID_RA, C4B + 0.15, t, a)
        legend(d, GRID_RA[-1][4] + CELL_H + 30, a * ease((t - C4B - 0.6) / 0.5), "r", "a")
    else:
        a = fade(t, C4C, C5, 0.3)
        text_panel(img, [("Almost never together:", 62, True, WHITE), ("98 times. Chance: 655.", 62, True, MAGENTA)],
                   236, a)
        d = ImageDraw.Draw(img, "RGBA")
        (cy_img, cyl, _), (ca_img, _, caf) = AVOID
        u = ease((t - C4C - 0.1) / 0.6)
        lx = int(60 - (1 - u) * 500)
        rx = int(W - 60 - ca_img.width + (1 - u) * 500)
        top = 720
        img.paste(cy_img, (lx, top))
        img.paste(ca_img, (rx, top))
        d = ImageDraw.Draw(img, "RGBA")
        p = ease((t - C4C - 0.6) / 0.6)
        outline(d, (lx + cyl[0], top + cyl[1], lx + cyl[2], top + cyl[3]), p, YELLOW, 6, a)
        outline(d, (rx + caf[0], top + caf[1], rx + caf[2], top + caf[3]), p, MAGENTA, 6, a)
        text(d, (lx + cy_img.width / 2, top - 20), "a word ends", 42, a, True, YELLOW, "md")
        text(d, (rx + ca_img.width / 2, top - 20), "the next starts", 42, a, True, MAGENTA, "md")
        text(d, (lx + cy_img.width / 2, top + cy_img.height + 16), "sign typed y", 40, a, False, WHITE, "ma")
        text(d, (rx + ca_img.width / 2, top + ca_img.height + 16), "sign typed a", 40, a, False, WHITE, "ma")
        # a dashed link between them: avoided
        pl = ease((t - C4C - 1.1) / 0.6)
        ym = top + cy_img.height / 2
        x0, x1 = lx + cy_img.width + 14, rx - 14
        n = 10
        for i in range(0, n, 2):
            if i / n > pl:
                break
            d.line([(lerp(x0, x1, i / n), ym), (lerp(x0, x1, (i + 1) / n), ym)],
                   fill=WHITE + (int(255 * a),), width=7)
        text(d, ((x0 + x1) / 2, ym - 30), "rare", 42, a * pl, True, WHITE, "md")
        text(d, (W / 2, 1330), "Each shape is cut from a real word on the page", 40, a, False, SOFT, "ma")
    return img


# ---------------------------------------------------------------- pages in a row (card 5)
STRIP_PAGES = ["f75r", "f77r", "f79r", "f82r", "f84v"]
STRIP_H = H


def build_strip():
    scale_imgs, xs, marks = [], [], []
    x = 0
    for p in STRIP_PAGES:
        pw, ph = _size(p)
        k = STRIP_H / ph
        im = load(p, k)
        scale_imgs.append(im)
        xs.append(x)
        for r in EX["yq"]:
            if r["page"] == p:
                last, first = sign_boxes(r)
                marks.append((x + last[0] * k, last[1] * k, x + last[2] * k, last[3] * k,
                              x + first[0] * k, first[1] * k, x + first[2] * k, first[3] * k))
        x += im.width + 40
    strip = Image.new("RGB", (x - 40, STRIP_H), BGC)
    for im, sx in zip(scale_imgs, xs):
        strip.paste(im, (sx, 0))
    return strip, marks


def scene_strip(t):
    u = (t - C5) / (C6 - C5)
    x = lerp(150, STRIP.width - W - 150, ease(u * 0.9 + 0.05))
    img = STRIP.crop((int(x), 0, int(x) + W, H))
    d = ImageDraw.Draw(img, "RGBA")
    shown = int(len(STRIP_MARKS) * clamp(u * 1.6))
    for m in STRIP_MARKS[:shown]:
        if m[2] < x - 20 or m[4] > x + W + 20:
            continue
        d.rectangle([m[0] - x, m[1], m[2] - x, m[3]], outline=YELLOW + (230,), width=3)
        d.rectangle([m[4] - x, m[5], m[6] - x, m[7]], outline=MAGENTA + (230,), width=3)
    a = fade(t, C5 + 0.15, C6, 0.35)
    bottom = text_panel(img, [("All over the book:", 60, True, WHITE), ("26,548 word joins counted.", 60, True, CYAN),
                              ("12 times stronger than chance.", 60, True, YELLOW),
                              ("Small boxes: the first pair, on these pages", 40, False, SOFT)], 1000, a)
    return img


# ---------------------------------------------------------------- text cards over a dim page (cards 6 to 8)
def drift(bg, t, t0, t1, dim):
    u = (t - t0) / (t1 - t0)
    y = lerp(0, bg.height - H, u)
    x = lerp(0, bg.width - W, 0.5 + 0.3 * math.sin(u * 2))
    img = bg.crop((int(x), int(y), int(x) + W, int(y) + H))
    a = np.asarray(img).copy()
    darken(a, (0, 0, W, H), dim)
    return Image.fromarray(a)


def scene_known(t):
    img = drift(BG6, t, C6, C7, 0.55)
    a1 = fade(t, C6 + 0.1, C7, 0.35)
    bottom = text_panel(img, [("Not new.", 62, True, YELLOW),
                              ("First seen by Currier, 1976.", 54, True, WHITE),
                              ("Measured by Smith and Ponzi, 2019.", 54, True, WHITE)], 300, a1, width=1024, pad=26)
    a2 = fade(t, C6 + 2.9, C7, 0.35)
    text_panel(img, [("What we add:", 62, True, CYAN),
                     ("it is what is left after every other pattern is peeled away.", 56, True, WHITE)],
               bottom + 40, a2, edge=CYAN)
    return img


def scene_open(t):
    img = drift(BG7, t, C7, C8, 0.5)
    a = fade(t, C7 + 0.1, C8, 0.35)
    text_panel(img, [("Is it meaning,", 66, True, MAGENTA), ("or a writing habit?", 66, True, YELLOW),
                     ("Nobody knows yet.", 62, True, WHITE)], 700, a)
    return img


def scene_end(t):
    img = drift(BG7, t, C8 - 5, C8 + 3, 0.78)
    a = fade(t, C8, C8 + 60, 0.3)
    bottom = text_panel(img, [("Not read.", 68, True, YELLOW), ("No word has a meaning.", 58, True, WHITE),
                              ("AI did this work; no person has checked it.", 56, True, WHITE),
                              ("(AI: artificial intelligence)", 40, False, SOFT)], 330, a, edge=YELLOW)
    text_panel(img, [(CREDIT, 40, False, SOFT)], bottom + 60, a, pad=20)
    return img


# ---------------------------------------------------------------- frame
def progress(img, t):
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, int(W * t / SECONDS), 7], fill=CYAN)


def frame(t):
    if t < C4:
        img = scene_hero(t)
    elif t < C5:
        img = scene_examples(t)
    elif t < C6:
        img = scene_strip(t)
    elif t < C7:
        img = scene_known(t)
    elif t < C8:
        img = scene_open(t)
    else:
        img = scene_end(t)
    img = img.convert("RGB")
    progress(img, t)
    return img


def setup():
    global HERO_PYR, GRID_YQ, GRID_RA, AVOID, STRIP, STRIP_MARKS, BG6, BG7
    with Image.open(photo(HERO_PAGE)) as im:
        HERO_PYR = Pyramid(im.convert("RGB"))
    GRID_YQ = build_grid(YQ, 492)
    GRID_RA = build_grid(RA, 492)
    big = (380, 470)
    yimg, yl, _ = make_crop(YQ[3], big, "last")
    aimg, _, af = make_crop(RA[0], big, "first")
    AVOID = ((yimg, yl, None), (aimg, None, af))
    STRIP, STRIP_MARKS = build_strip()
    BG6 = load("f77r", 0.56)
    BG7 = load("f79r", 0.56)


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
