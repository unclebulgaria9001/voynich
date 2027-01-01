"""Render docs/what-we-know.mp4: a 54 second 3D video, "What we know, and what we try next".

Everything is drawn here with numpy and Pillow, using a simple perspective
projection. Frames are made one at a time and piped straight to ffmpeg, so
only one frame is ever held in memory. No manuscript words, signs or page
pictures are shown: blocks and shapes only.

Facts come from README.md ("Where things stand, 1 January 2027") and
OBJECTIVE.md.

Run:  python tools/video/make_video.py            (whole video)
      python tools/video/make_video.py --still 12 (one frame at 12 s, as PNG)
"""
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs" / "what-we-know.mp4"

W, H, FPS, SECONDS = 1280, 720, 30, 54
NFRAMES = FPS * SECONDS

CYAN = (34, 211, 238)
YELLOW = (250, 204, 21)
MAGENTA = (224, 64, 251)
WHITE = (255, 255, 255)
SOFT = (201, 209, 238)
BGC = (11, 14, 28)


def set_low_priority():
    if sys.platform == "win32":
        try:
            import ctypes
            k = ctypes.windll.kernel32
            k.SetPriorityClass(k.GetCurrentProcess(), 0x00004000)  # below normal
        except Exception:
            pass


# ---------------------------------------------------------------- fonts
_F = {}


def F(size, bold=False):
    key = (size, bold)
    if key not in _F:
        names = ["arialbd.ttf", "DejaVuSans-Bold.ttf"] if bold else ["arial.ttf", "DejaVuSans.ttf"]
        for n in names:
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


# ---------------------------------------------------------------- helpers
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def fade(t, t0, t1, f=0.35):
    """1 inside [t0, t1], fading in and out over f seconds."""
    if t < t0 or t > t1:
        return 0.0
    return min(1.0, (t - t0) / f, (t1 - t) / f)


def mix(c, a, base=BGC):
    return tuple(int(base[i] + (c[i] - base[i]) * a) for i in range(3))


def scale(c, k):
    return tuple(int(clamp(v * k, 0, 255)) for v in c)


# background: soft radial gradient, made once
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
_r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2)
BG = np.clip(np.stack([11 + 14 * (1 - _r), 14 + 16 * (1 - _r), 28 + 30 * (1 - _r)], -1), 0, 255).astype(np.uint8)
del _r


def glow(cx, cy, radius, color, strength):
    """Additive round glow, as a float array over a box only."""
    x0, x1 = int(max(0, cx - radius * 2.5)), int(min(W, cx + radius * 2.5))
    y0, y1 = int(max(0, cy - radius * 2.5)), int(min(H, cy + radius * 2.5))
    if x1 <= x0 or y1 <= y0:
        return None
    gy, gx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    d2 = ((gx - cx) ** 2 + (gy - cy) ** 2) / (radius * radius)
    g = np.exp(-d2 * 0.9) * strength
    return (x0, y0, x1, y1, g[..., None] * np.array(color, np.float32)[None, None, :])


def add_glows(img, glows):
    if not glows:
        return img
    a = np.asarray(img).astype(np.float32)
    for gl in glows:
        if gl is None:
            continue
        x0, y0, x1, y1, g = gl
        a[y0:y1, x0:x1] += g
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


# ---------------------------------------------------------------- 3D
CAM = 1100.0


def rot_y(p, a):
    c, s = math.cos(a), math.sin(a)
    x, y, z = p[..., 0], p[..., 1], p[..., 2]
    return np.stack([c * x + s * z, y, -s * x + c * z], -1)


def rot_x(p, a):
    c, s = math.cos(a), math.sin(a)
    x, y, z = p[..., 0], p[..., 1], p[..., 2]
    return np.stack([x, c * y - s * z, s * y + c * z], -1)


def project(p, cx, cy):
    k = CAM / (CAM + p[..., 2])
    return cx + p[..., 0] * k, cy + p[..., 1] * k, k


def fib_sphere(n):
    i = np.arange(n) + 0.5
    phi = np.arccos(1 - 2 * i / n)
    th = math.pi * (1 + 5 ** 0.5) * i
    return np.stack([np.cos(th) * np.sin(phi), np.cos(phi), np.sin(th) * np.sin(phi)], -1)


SHELL_R = [250, 215, 180, 145, 110]          # outer to inner
SHELL_PTS = [fib_sphere(int(700 * (r / 250) ** 2) + 80) for r in SHELL_R]
CORE_R = 68


def draw_core(img, cx, cy, r, bright):
    """A shaded sphere (light from the top left), drawn with numpy."""
    x0, x1 = int(cx - r - 2), int(cx + r + 2)
    y0, y1 = int(cy - r - 2), int(cy + r + 2)
    x0c, y0c, x1c, y1c = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x1c <= x0c or y1c <= y0c:
        return img
    gy, gx = np.mgrid[y0c:y1c, x0c:x1c].astype(np.float32)
    nx, ny = (gx - cx) / r, (gy - cy) / r
    d2 = nx * nx + ny * ny
    inside = d2 <= 1
    nz = np.sqrt(np.clip(1 - d2, 0, 1))
    L = np.array([-0.45, -0.55, 0.70])
    lam = np.clip(nx * L[0] + ny * L[1] + nz * L[2], 0, 1)
    spec = lam ** 30
    shade = 0.25 + 0.75 * lam
    col = np.array(MAGENTA, np.float32)
    rgb = col[None, None, :] * shade[..., None] * bright + 255 * spec[..., None] * 0.6 * bright
    a = np.asarray(img).copy()
    region = a[y0c:y1c, x0c:x1c].astype(np.float32)
    edge = np.clip((1 - np.sqrt(d2)) * r, 0, 1)[..., None]  # soft edge
    region = region * (1 - edge) + rgb * edge
    a[y0c:y1c, x0c:x1c] = np.clip(region, 0, 255).astype(np.uint8)
    return Image.fromarray(a)


def draw_shell(d, pts, r, cx, cy, ang, tilt, color, alpha, lift=0.0, grow=1.0):
    p = pts * (r * grow)
    p = rot_x(rot_y(p, ang), tilt)
    p[..., 1] -= lift
    sx, sy, k = project(p, cx, cy)
    z = p[..., 2]
    order = np.argsort(-z)  # far first
    zn = (z - (-r)) / (2 * r + 1e-6)
    for i in order:
        depth = 1.0 - 0.75 * clamp(zn[i])
        c = mix(color, alpha * depth)
        s = 1.2 + 1.8 * k[i] * (1.0 - 0.5 * clamp(zn[i]))
        d.ellipse([sx[i] - s, sy[i] - s, sx[i] + s, sy[i] + s], fill=c)


def box_faces(center, size, ry, rx, cx, cy):
    """Return visible faces of a box as (polygon points, shade) far to near."""
    hx, hy, hz = size[0] / 2, size[1] / 2, size[2] / 2
    corners = np.array([[sx * hx, sy * hy, sz * hz] for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)],
                       np.float32)
    p = rot_x(rot_y(corners, ry), rx) + np.array(center, np.float32)
    X, Y, _ = project(p, cx, cy)
    faces = [((0, 1, 3, 2), (-1, 0, 0)), ((4, 6, 7, 5), (1, 0, 0)),
             ((0, 4, 5, 1), (0, -1, 0)), ((2, 3, 7, 6), (0, 1, 0)),
             ((0, 2, 6, 4), (0, 0, -1)), ((1, 5, 7, 3), (0, 0, 1))]
    light = np.array([-0.4, -0.7, -0.6])
    light /= np.linalg.norm(light)
    out = []
    for idx, n in faces:
        n = rot_x(rot_y(np.array(n, np.float32), ry), rx)
        fc = p[list(idx)].mean(0)
        view = fc - np.array([0, 0, -CAM])
        if np.dot(n, view) >= 0:
            continue
        shade = 0.35 + 0.65 * max(0.0, float(np.dot(n, light)))
        out.append(([(float(X[i]), float(Y[i])) for i in idx], shade, float(fc[2])))
    out.sort(key=lambda f: -f[2])
    return out


def draw_box(d, center, size, ry, rx, color, alpha, cx=W / 2, cy=H / 2, outline=True):
    for pts, shade, _ in box_faces(center, size, ry, rx, cx, cy):
        d.polygon(pts, fill=mix(scale(color, shade * 0.75), alpha),
                  outline=mix(color, alpha) if outline else None)


# ---------------------------------------------------------------- text
def text(d, xy, s, size, a, bold=False, color=WHITE, anchor="la"):
    if a <= 0:
        return
    d.text(xy, s, font=F(size, bold), fill=mix(color, a), anchor=anchor)


def panel(img, box, a, edge=None):
    if a <= 0:
        return img
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.rounded_rectangle(box, radius=18, fill=(8, 10, 22, int(215 * a)),
                         outline=(edge + (int(255 * a),)) if edge else None, width=3)
    return Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")


def caption(img, lines, a, y=600, size=36, color=WHITE):
    """A band of centred lines near the bottom, on a dark panel."""
    if a <= 0:
        return img
    widths = [F(size, i == 0).getlength(s) for i, s in enumerate(lines)]
    wmax = max(widths)
    h = int(len(lines) * size * 1.3 + 24)
    box = [W / 2 - wmax / 2 - 30, y, W / 2 + wmax / 2 + 30, y + h]
    img = panel(img, box, a)
    d = ImageDraw.Draw(img)
    for i, s in enumerate(lines):
        text(d, (W / 2, y + 14 + i * size * 1.3), s, size, a, bold=(i == 0),
             color=color if i == 0 else WHITE, anchor="ma")
    return img


# ---------------------------------------------------------------- scenes
# timeline, in seconds
T_TITLE = (0.0, 3.0)
T_START = 3.0          # start card 3-6
T_PEEL0 = 6.0          # then five peels of 3.0 s: 6-21
PEEL_LEN = 3.0
T_CORE = (21.0, 22.0)   # a short zoom into the core; its words sit on the last peel card
T_BLOCKS = (22.0, 28.0)
T_SHUFFLE = 25.0
T_STEER = (28.0, 35.0)
T_RULED = (35.0, 39.0)
T_TWO = (39.0, 42.0)
T_ENGINE = (42.0, 45.0)
T_HW = (45.0, 48.0)
T_NEXT = (48.0, 51.0)
T_END = (51.0, 54.0)

LAYERS = [
    ("Which signs are common", "23.3"),
    ("Each sign leans on the two before it", "11.5"),
    ("Style, section and page habits", "10.8"),
    ("Line starts and ends", "10.65"),
    ("Copying a nearby word", "10.63"),
]

OCX, OCY = 430, 330


def scene_onion(t):
    img = Image.fromarray(BG.copy())
    d = ImageDraw.Draw(img)
    ang = t * 0.35
    tilt = -0.35
    glows = []
    core_r = CORE_R
    core_bright = 0.75
    core_x = OCX
    if t >= T_CORE[0]:
        u = ease((t - T_CORE[0]) / 0.5)
        core_r = CORE_R + 50 * u
        core_x = OCX + (W / 2 - OCX) * u
        core_bright = 0.75 + 0.25 * (0.5 + 0.5 * math.sin((t - T_CORE[0]) * 4))
        glows.append(glow(core_x, OCY, core_r * 1.2, MAGENTA, 0.55 * u + 0.15))
        # zoom into the core just before the blocks scene
        z = ease((t - (T_CORE[1] - 0.5)) / 0.5)
        core_r += 700 * z
    else:
        glows.append(glow(OCX, OCY, CORE_R * 1.2, MAGENTA, 0.12))

    # shells: shell i lifts off during peel window i+1 (window 0 is the start card)
    for i, (pts, r) in enumerate(zip(SHELL_PTS, SHELL_R)):
        w0 = T_PEEL0 + PEEL_LEN * i
        u = (t - w0) / PEEL_LEN
        if u >= 0.85:
            continue
        lift, grow, alpha, color = 0.0, 1.0, 0.9, CYAN
        if u >= 0:
            color = YELLOW
            m = ease((u - 0.1) / 0.7)
            lift = 420 * m
            grow = 1 + 0.35 * m
            alpha = 0.95 * (1 - m)
        draw_shell(d, pts, r, OCX, OCY, ang * (1 + 0.1 * i), tilt, color, alpha, lift, grow)

    img = draw_core(img, core_x, OCY, core_r, core_bright)
    img = add_glows(img, glows)
    d = ImageDraw.Draw(img)

    # ----- text
    if t < T_TITLE[1]:
        a = fade(t, -1, T_TITLE[1])
        img = panel(img, [760, 190, 1240, 505], a)
        d = ImageDraw.Draw(img)
        for j, s in enumerate(wrap("What we know, and what we try next", 48, 420, True)):
            text(d, (790, 220 + j * 60), s, 48, a, True)
        text(d, (790, 410), "The Voynich manuscript,", 30, a, color=SOFT)
        text(d, (790, 450), "1 January 2027", 30, a, color=SOFT)
    elif t < T_PEEL0:
        a = fade(t, T_START, T_PEEL0)
        img = panel(img, [760, 130, 1240, 520], a)
        d = ImageDraw.Draw(img)
        text(d, (790, 160), "The onion", 44, a, True, YELLOW)
        text(d, (790, 222), "At the start:", 32, a)
        text(d, (790, 262), "39.6", 90, a, True, CYAN)
        text(d, (790, 362), "bits of surprise a word", 30, a, True)
        for j, s in enumerate(wrap("(how hard the next word is to guess)", 30, 420)):
            text(d, (790, 404 + j * 38), s, 30, a, color=SOFT)
    elif t < T_CORE[0]:
        k = min(4, int((t - T_PEEL0) // PEEL_LEN))  # 0..4
        w0 = T_PEEL0 + PEEL_LEN * k
        a = fade(t, w0, w0 + PEEL_LEN, 0.25)
        if True:
            name, left = LAYERS[k]
            img = panel(img, [760, 150, 1240, 520], a)
            d = ImageDraw.Draw(img)
            text(d, (790, 178), "Peel off:", 32, a, color=SOFT)
            lines = wrap(name, 38, 420, True)
            for j, s in enumerate(lines):
                text(d, (790, 222 + j * 46), s, 38, a, True, YELLOW)
            yb = 222 + len(lines) * 46 + 20
            text(d, (790, yb), "Left:", 32, a)
            text(d, (790, yb + 38), left, 84, a, True, CYAN)
            text(d, (1000 if len(left) <= 4 else 1040, yb + 80), "bits", 32, a)
            if k == 4:
                text(d, (790, yb + 140), "What is left is the core:", 28, a, True, MAGENTA)
                text(d, (790, yb + 176), "nobody has explained it", 28, a, False, WHITE)
    return img


# blocks: four lines of words
RNG = np.random.default_rng(7)
LINES = []
for li in range(4):
    n = 6 if li % 2 else 7
    widths = list(RNG.integers(50, 120, n))
    perm = list(RNG.permutation(n))
    if perm == list(range(n)):
        perm = perm[::-1]
    LINES.append((widths, perm))


def slot_x(widths, order, gap=26):
    total = sum(widths) + gap * (len(widths) - 1)
    x = -total / 2
    pos = {}
    for j in order:
        pos[j] = x + widths[j] / 2
        x += widths[j] + gap
    return pos


def scene_blocks(t):
    img = Image.fromarray(BG.copy())
    u_in = ease((t - T_BLOCKS[0]) / 0.8)
    shuffle = ease((t - T_SHUFFLE) / 1.6)
    glow_amt = (0.55 - 0.45 * shuffle) * u_in
    img = add_glows(img, [glow(W / 2, 300, 380, MAGENTA, glow_amt)])
    d = ImageDraw.Draw(img)
    ry = -0.30 + 0.12 * math.sin((t - T_BLOCKS[0]) * 0.6)
    rx = -0.45
    cy0 = 270
    items = []
    for li, (widths, perm) in enumerate(LINES):
        a_pos = slot_x(widths, range(len(widths)))
        b_pos = slot_x(widths, perm)
        yrow = (li - 1.5) * 85
        for j, w in enumerate(widths):
            x = a_pos[j] + (b_pos[j] - a_pos[j]) * shuffle
            hop = math.sin(math.pi * shuffle) * 50 * (1 if j % 2 else -1)
            items.append((j, li, (x, yrow, hop), w))

    def depth(it):
        p = rot_x(rot_y(np.array(it[2], np.float32), ry), rx)
        return -p[2]
    for it in sorted(items, key=depth):
        j, li, c, w = it
        cr = rot_x(rot_y(np.array(c, np.float32), ry), rx)  # the whole scene turns together
        draw_box(d, tuple(cr), (w, 30, 40), ry, rx, CYAN, u_in, W / 2, cy0)
    # links on top of the blocks, only while in order
    link_a = u_in * (1 - ease((t - T_SHUFFLE) / 0.5))
    if link_a > 0:
        for li, (widths, _) in enumerate(LINES):
            pos = slot_x(widths, range(len(widths)))
            yrow = (li - 1.5) * 85
            for j in range(len(widths) - 1):
                p = np.array([[pos[j] + widths[j] / 2 - 6, yrow - 15, 0],
                              [pos[j + 1] - widths[j + 1] / 2 + 6, yrow - 15, 0]], np.float32)
                p = rot_x(rot_y(p, ry), rx)
                X, Y, _ = project(p, W / 2, cy0)
                d.line([(X[0], Y[0]), (X[1], Y[1])], fill=mix(YELLOW, link_a), width=5)
                d.polygon([(X[1] + 4, Y[1]), (X[1] - 10, Y[1] - 7), (X[1] - 10, Y[1] + 7)],
                          fill=mix(YELLOW, link_a))

    if t < T_SHUFFLE:
        a = fade(t, T_BLOCKS[0] + 0.3, T_SHUFFLE)
        img = caption(img, ["Inside the core: word order", "Each block is a word. In a line, the order matters:",
                            "about a quarter of a bit a word"], a, y=520, size=34, color=MAGENTA)
        d = ImageDraw.Draw(img)
        text(d, (40, 40), "In order", 36, a, True, YELLOW)
    else:
        a = fade(t, T_SHUFFLE, T_BLOCKS[1])
        img = caption(img, ["Shuffle the words in each line", "and the pattern is gone"], a, y=560, size=38,
                      color=CYAN)
        d = ImageDraw.Draw(img)
        text(d, (40, 40), "Shuffled", 36, a, True, CYAN)
    return img


RULED = [
    "One fixed table to Latin letters",
    "Wheels",
    "Code books",
    "One sign for each letter",
    "Shortened Latin",
    "A match to a language",
    "Half is content, half is filler: no trace",
    "Words moved by a simple rule: no",
]


def scene_ruled(t):
    img = Image.fromarray(BG.copy())
    d = ImageDraw.Draw(img)
    a = fade(t, T_RULED[0], T_RULED[1])
    text(d, (W / 2, 36), "Ruled out, or no trace", 46, a, True, YELLOW, "ma")
    fall0 = T_RULED[0] + 3.0
    tw, th = 900, 54
    for i, s in enumerate(RULED):
        y = 112 + i * 66
        u = t - (fall0 + (len(RULED) - 1 - i) * 0.04)  # bottom tile first, so none falls across another
        cx, cy = W / 2, y + th / 2
        if u <= 0:
            d.rectangle([cx - tw / 2 + 6, cy - th / 2 + 6, cx + tw / 2 + 6, cy + th / 2 + 6],
                        fill=mix((30, 34, 70), a))
            d.rectangle([cx - tw / 2, cy - th / 2, cx + tw / 2, cy + th / 2], fill=mix((20, 24, 50), a))
            # dashed edge
            for x in range(int(cx - tw / 2), int(cx + tw / 2), 18):
                d.line([(x, cy - th / 2), (x + 10, cy - th / 2)], fill=mix(SOFT, a), width=2)
                d.line([(x, cy + th / 2), (x + 10, cy + th / 2)], fill=mix(SOFT, a), width=2)
            qx = cx - tw / 2 + 38
            d.line([(qx - 14, cy - 14), (qx + 14, cy + 14)], fill=mix(YELLOW, a), width=6)
            d.line([(qx - 14, cy + 14), (qx + 14, cy - 14)], fill=mix(YELLOW, a), width=6)
            text(d, (cx - tw / 2 + 80, cy), s, 30, a, True, WHITE, "lm")
        else:
            rot = u * 2.6
            drop = 900 * u * u
            alpha = clamp(1 - u / 0.7) * a
            if alpha > 0:
                draw_box(d, (cx - W / 2, cy - H / 2 + drop, 0), (tw, th, 14), 0.15 * u * (1 if i % 2 else -1),
                         rot, (120, 130, 190), alpha, W / 2, H / 2)
    return img


def scene_two(t):
    img = Image.fromarray(BG.copy())
    a = fade(t, T_TWO[0], T_TWO[1])
    u = ease((t - T_TWO[0]) / 1.0)
    orbit = 0.25 * math.sin((t - T_TWO[0]) * 0.5)
    img = add_glows(img, [glow(330, 420, 160, YELLOW, 0.25 * u), glow(950, 420, 160, MAGENTA, 0.25 * u)])
    d = ImageDraw.Draw(img)
    # two stacks of blocks turned towards each other
    for side, col, face in ((-1, YELLOW, 0.45), (1, MAGENTA, -0.45)):
        for k in range(3):
            c = (side * 310 * u, 150 - k * 52, 0)
            draw_box(d, c, (150 - k * 20, 46, 110), face + orbit, 0.25, col, a, W / 2, H / 2)
    img = panel(img, [40, 110, 600, 330], a, YELLOW)
    img = panel(img, [680, 110, 1240, 330], a, MAGENTA)
    d = ImageDraw.Draw(img)
    text(d, (W / 2, 30), "Two explanations still standing", 44, a, True, WHITE, "ma")
    text(d, (70, 135), "A writing habit", 40, a, True, YELLOW)
    text(d, (70, 195), "Each word leans on the", 32, a)
    text(d, (70, 235), "word just written", 32, a)
    text(d, (70, 278), "No message", 32, a, True)
    text(d, (710, 135), "Meaning", 40, a, True, MAGENTA)
    text(d, (710, 195), "The word order carries", 32, a)
    text(d, (710, 235), "what the writer meant", 32, a)
    text(d, (710, 278), "A message", 32, a, True)
    d.ellipse([W / 2 - 38, 182, W / 2 + 38, 258], outline=mix(WHITE, a), width=3, fill=mix((8, 10, 22), a))
    text(d, (W / 2, 220), "or", 36, a, True, WHITE, "mm")
    return img


def _turned(c, ry, rx):
    return tuple(rot_x(rot_y(np.array(c, np.float32), ry), rx))


def _screen(c, ry, rx, cx, cy):
    p = rot_x(rot_y(np.array([c], np.float32), ry), rx)
    X, Y, _ = project(p, cx, cy)
    return float(X[0]), float(Y[0])


STEER_W1 = [70, 55, 60, 75]
STEER_W2 = [65, 60, 70, 55]


def _word_parts(widths, x_centre, gap=8):
    total = sum(widths) + gap * (len(widths) - 1)
    x = x_centre - total / 2
    out = []
    for w in widths:
        out.append((x + w / 2, w))
        x += w + gap
    return out


PAIRS = [
    ("y", "q", "y then q: 1.7 times as often", True),
    ("r", "a", "r then a: 3.2 times as often", True),
    ("y", "a", "y then a: only one seventh as often", False),
]
PAIR_T = [0.0, 1.8, 3.6]


def scene_steer(t):
    """B, with the book's real counts: the end of one word steers how the next word begins."""
    img = Image.fromarray(BG.copy())
    a = fade(t, T_STEER[0], T_STEER[1])
    tt = t - T_STEER[0]
    k = 2 if tt >= PAIR_T[2] else (1 if tt >= PAIR_T[1] else 0)
    end_l, start_l, _, fav = PAIRS[k]
    u = ease(tt / 0.6)
    ry = -0.22 + 0.08 * math.sin(tt * 0.7)
    rx = -0.38
    cx, cy = W / 2, 275
    p1 = _word_parts(STEER_W1, -190)
    p2 = _word_parts(STEER_W2, 190)
    pulse = 0.5 + 0.5 * math.sin(tt * 5)
    ex, ey = _screen((p1[-1][0], 0, 0), ry, rx, cx, cy)
    sx_, sy_ = _screen((p2[0][0], 0, 0), ry, rx, cx, cy)
    img = add_glows(img, [glow(ex, ey, 60, YELLOW, (0.2 + 0.25 * pulse) * u),
                          glow(sx_, sy_, 60, MAGENTA, (0.2 + 0.25 * pulse) * u)])
    d = ImageDraw.Draw(img)
    text(d, (W / 2, 24), "The end of one word steers the start of the next", 40, a, True, YELLOW, "ma")
    boxes = []
    for j, (x, w) in enumerate(p1):
        boxes.append(((x, 0, 0), w, YELLOW if j == len(p1) - 1 else CYAN))
    for j, (x, w) in enumerate(p2):
        boxes.append(((x, 0, 0), w, MAGENTA if j == 0 else CYAN))
    boxes.sort(key=lambda b: -_turned(b[0], ry, rx)[2])
    for c, w, col in boxes:
        draw_box(d, _turned(c, ry, rx), (w, 60, 60), ry, rx, col, a * u, cx, cy)
    # typed letters on the two tiles that meet across the word break
    for (x, _), lab in ((p1[-1], end_l), (p2[0], start_l)):
        X, Y = _screen((x, 0, -30), ry, rx, cx, cy)
        text(d, (X, Y), lab, 44, a, True, WHITE, "mm")
    # the link: solid arrow for a favoured pair, dashed line for an avoided one
    x0, x1 = p1[-1][0], p2[0][0]
    pts = [(x0 + (x1 - x0) * (s / 24), -45 - 85 * math.sin(math.pi * s / 24), 0) for s in range(25)]
    P = rot_x(rot_y(np.array(pts, np.float32), ry), rx)
    X, Y, _ = project(P, cx, cy)
    line = [(float(X[i]), float(Y[i])) for i in range(25)]
    if fav:
        d.line(line, fill=mix(YELLOW, a), width=6)
        tx, ty = line[-1]
        px, py = line[-3]
        ang = math.atan2(ty - py, tx - px)
        d.polygon([(tx + 6 * math.cos(ang), ty + 6 * math.sin(ang)),
                   (tx - 20 * math.cos(ang) + 11 * math.sin(ang), ty - 20 * math.sin(ang) - 11 * math.cos(ang)),
                   (tx - 20 * math.cos(ang) - 11 * math.sin(ang), ty - 20 * math.sin(ang) + 11 * math.cos(ang))],
                  fill=mix(YELLOW, a))
    else:
        for i in range(0, 24, 2):
            d.line([line[i], line[i + 1]], fill=mix(MAGENTA, a), width=6)
    mx, my = line[12]
    text(d, (mx, my - 14), "favoured" if fav else "avoided", 30, a, True, WHITE, "md")
    # the three pairs, as a list that grows; the one shown is bright
    for i in range(k + 1):
        ai = a * clamp((tt - PAIR_T[i]) / 0.3)
        text(d, (W / 2, 378 + i * 44), PAIRS[i][2], 32, ai, i == k, WHITE if i == k else SOFT, "ma")
    text(d, (W / 2, 518), "Real counts from the book. Letters stand in for the book's signs.", 24, a,
         color=SOFT, anchor="ma")
    ca = fade(t, T_STEER[0] + 3.5, T_STEER[1])
    img = caption(img, ["First seen by Currier, 1976.", "Measured by Smith and Ponzi, 2019."], ca, y=566,
                  size=32, color=CYAN)
    return img


def scene_engine(t):
    """D: one text strip cut many ways; the book beside 20 copies with no message."""
    img = Image.fromarray(BG.copy())
    a = fade(t, T_ENGINE[0], T_ENGINE[1])
    u = ease((t - T_ENGINE[0]) / 0.6)
    d = ImageDraw.Draw(img)
    ry, rx = 0.30 + 0.06 * math.sin((t - T_ENGINE[0]) * 0.8), -0.42
    # left: the same strip, cut in different places; the cuts change as the engine tries more
    lcx, lcy = 330, 300
    step = int((t - T_ENGINE[0]) / 0.3)
    length = 420
    boxes = []
    for r in range(6):
        rng = np.random.default_rng(1000 + r * 97 + step * 13)
        ncut = int(rng.integers(3, 7))
        cuts = sorted(set(int(v) for v in rng.integers(30, length - 30, ncut)))
        edges = [0] + cuts + [length]
        yrow = (r - 2.5) * 52
        for k in range(len(edges) - 1):
            w = edges[k + 1] - edges[k] - 8
            if w < 10:
                continue
            xc = -length / 2 + (edges[k] + edges[k + 1]) / 2
            boxes.append(((xc, yrow, 0), w))
    boxes.sort(key=lambda b: -_turned(b[0], ry, rx)[2])
    for c, w in boxes:
        draw_box(d, _turned(c, ry, rx), (w, 26, 30), ry, rx, CYAN, a * u, lcx, lcy)
    n = int(136000 * ease((t - T_ENGINE[0]) / 1.5))
    text(d, (lcx, 40), f"about {n:,}", 60, a, True, CYAN, "ma")
    text(d, (lcx, 112), "ways of cutting", 32, a, True, WHITE, "ma")
    # right: the book's row, then 20 fainter copies with no message
    rcx, rcy = 920, 300
    widths = [70, 50, 90, 60, 80]
    gap = 10
    total = sum(widths) + gap * (len(widths) - 1)

    def row(yrow, col, alpha, hgt):
        x = -total / 2
        items = []
        for w in widths:
            items.append(((x + w / 2, yrow, 0), w))
            x += w + gap
        items.sort(key=lambda b: -_turned(b[0], ry * 0.5, rx)[2])
        for c, w in items:
            draw_box(d, _turned(c, ry * 0.5, rx), (w, hgt, 24), ry * 0.5, rx, col, alpha, rcx, rcy)

    for k in range(19, -1, -1):
        row(-95 + k * 12, CYAN, 0.30 * a * u, 6)
    row(-160, YELLOW, a * u, 32)
    text(d, (rcx, 60), "The book", 36, a, True, YELLOW, "ma")
    text(d, (rcx, 430), "20 copies with no message", 28, a, True, WHITE, "ma")
    img = caption(img, ["The book must beat 20 copies with no message",
                        "made from the book's own sign tables"], a, y=548, size=36, color=YELLOW)
    return img


CORES = [(i % 4, i // 4) for i in range(16)]


def scene_hw(t):
    """The machine used to try keys: 14 of 16 processor threads lit; the graphics card held back."""
    img = Image.fromarray(BG.copy())
    a = fade(t, T_HW[0], T_HW[1])
    u = ease((t - T_HW[0]) / 0.6)
    ry, rx = 0.45 + 0.15 * math.sin((t - T_HW[0]) * 0.6), -0.55
    ccx, ccy = 400, 330
    glows = []
    for i, (gx, gy) in enumerate(CORES):
        if i < 14:
            c = (-105 + gx * 70, -105 + gy * 70, -24)
            X, Y = _screen(c, ry, rx, ccx, ccy)
            pulse = 0.5 + 0.5 * math.sin((t - T_HW[0]) * 6 + i * 0.7)
            glows.append(glow(X, Y, 24, CYAN, (0.10 + 0.20 * pulse) * a * u))
    d = ImageDraw.Draw(img)
    draw_box(d, (0, 0, 0), (310, 310, 30), ry, rx, (120, 130, 190), a * u, ccx, ccy)
    items = []
    for i, (gx, gy) in enumerate(CORES):
        c = (-105 + gx * 70, -105 + gy * 70, -24)
        items.append((i, c))
    items.sort(key=lambda it: -_turned(it[1], ry, rx)[2])
    for i, c in items:
        on = i < 14
        pulse = 0.5 + 0.5 * math.sin((t - T_HW[0]) * 6 + i * 0.7)
        col = CYAN if on else (70, 76, 110)
        draw_box(d, _turned(c, ry, rx), (52, 52, 18), ry, rx, col,
                 a * u * (0.75 + 0.25 * pulse if on else 0.6), ccx, ccy)
    img = add_glows(img, glows)
    d = ImageDraw.Draw(img)
    text(d, (ccx, 40), "16 processor threads, 14 in use", 38, a, True, WHITE, "ma")
    text(d, (ccx, 560), "6 to 7 million", 54, a, True, CYAN, "ma")
    text(d, (ccx, 624), "key changes a second, each thread", 30, a, True, WHITE, "ma")
    # the graphics card: a smaller, unlit block with a dashed edge
    gx0, gy0, gx1, gy1 = 820, 250, 1180, 420
    d.rectangle([gx0, gy0, gx1, gy1], fill=mix((20, 24, 50), a))
    for x in range(gx0, gx1, 20):
        d.line([(x, gy0), (x + 10, gy0)], fill=mix(SOFT, a), width=3)
        d.line([(x, gy1), (x + 10, gy1)], fill=mix(SOFT, a), width=3)
    for y in range(gy0, gy1, 20):
        d.line([(gx0, y), (gx0, y + 10)], fill=mix(SOFT, a), width=3)
        d.line([(gx1, y), (gx1, y + 10)], fill=mix(SOFT, a), width=3)
    for k in range(3):
        d.ellipse([870 + k * 100, 305, 930 + k * 100, 365], outline=mix(SOFT, a * 0.7), width=3)
    text(d, (1000, 450), "Graphics card:", 32, a, True, WHITE, "ma")
    text(d, (1000, 492), "tested, kept in reserve", 32, a, False, WHITE, "ma")
    for j, s in enumerate(wrap("About 1 million a second in this search: slower than the processor", 24, 380)):
        text(d, (1000, 548 + j * 32), s, 24, a, color=SOFT, anchor="ma")
    return img


NEXT = [
    "Running now: every cut, every layer, then keys",
    "Next: a card with holes (a template), one or several",
    "Next: a key in word order",
]


def scene_next(t):
    img = Image.fromarray(BG.copy())
    d = ImageDraw.Draw(img)
    a = fade(t, T_NEXT[0], T_NEXT[1])
    text(d, (W / 2, 50), "Running now, and next", 48, a, True, YELLOW, "ma")
    y = 190
    for i, s in enumerate(NEXT):
        ai = a * clamp((t - T_NEXT[0] - 0.25 * i) / 0.3)
        spin = (t - T_NEXT[0]) * (1.6 if i == 0 else 0.5) + i
        draw_box(d, (110 - W / 2, y + 22 - H / 2, 0), (38, 38, 38), spin, 0.5, CYAN if i == 0 else MAGENTA,
                 ai, W / 2, H / 2)
        lines = wrap(s, 38, 1000, i == 0)
        for j, ln in enumerate(lines):
            text(d, (170, y + j * 48), ln, 38, ai, i == 0)
        y += len(lines) * 48 + 70
    text(d, (W / 2, 620), "The run started on 1 January 2027.", 28, a, color=SOFT, anchor="ma")
    return img


def scene_end(t):
    img = Image.fromarray(BG.copy())
    a = fade(t, T_END[0], T_END[1] + 1)
    img = panel(img, [140, 170, 1140, 550], a, YELLOW)
    d = ImageDraw.Draw(img)
    text(d, (W / 2, 215), "Not read.", 56, a, True, YELLOW, "ma")
    text(d, (W / 2, 300), "No word has a meaning.", 48, a, True, WHITE, "ma")
    text(d, (W / 2, 390), "AI did this work;", 40, a, False, WHITE, "ma")
    text(d, (W / 2, 445), "no person has checked it.", 40, a, False, WHITE, "ma")
    text(d, (W / 2, 610), "AI means artificial intelligence", 28, a, color=SOFT, anchor="ma")
    return img


def frame(t):
    if t < T_BLOCKS[0]:
        return scene_onion(t)
    if t < T_STEER[0]:
        return scene_blocks(t)
    if t < T_RULED[0]:
        return scene_steer(t)
    if t < T_TWO[0]:
        return scene_ruled(t)
    if t < T_ENGINE[0]:
        return scene_two(t)
    if t < T_HW[0]:
        return scene_engine(t)
    if t < T_NEXT[0]:
        return scene_hw(t)
    if t < T_END[0]:
        return scene_next(t)
    return scene_end(t)


def main():
    set_low_priority()
    if "--still" in sys.argv:
        t = float(sys.argv[sys.argv.index("--still") + 1])
        out = Path(sys.argv[sys.argv.index("--still") + 2]) if len(sys.argv) > sys.argv.index("--still") + 2 \
            else Path(f"still_{t:g}.png")
        frame(t).save(out)
        print(out)
        return
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "25",
           "-pix_fmt", "yuv420p", "-threads", "2", "-movflags", "+faststart", "-frames:v", str(NFRAMES),
           str(OUT)]
    flags = getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0)
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, creationflags=flags)
    for n in range(NFRAMES):
        img = frame(n / FPS)
        proc.stdin.write(img.tobytes())
        if n % 150 == 0:
            print(f"frame {n}/{NFRAMES}", flush=True)
    proc.stdin.close()
    proc.wait()
    print("done", OUT.name)


if __name__ == "__main__":
    main()
