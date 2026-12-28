"""Draws page 88r with boxes, flags and lines from results/round43/page88r.json. No manuscript text is read.

    python -I src/round43_draw.py <Yale's photo of page 88r> <out.png>

Word positions: Ryan Allen, Voynich glyph map, https://ryanallen.com/voynich (CC BY 4.0), with boxes of the Voynichese project
(Apache 2.0), read through src/book.py without any word. Photo: Beinecke MS 408, Yale University. Jars, plants and labels were boxed by eye.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

from PIL import Image, ImageDraw, ImageFont  # noqa: E402

import book  # noqa: E402
import runlog  # noqa: E402

WHY = "Round 43, a picture of page 88r: where its words stand on the photograph"
ROOT = Path(__file__).resolve().parent.parent
CYAN, YELLOW, PINK, WHITE, INK = "#00b7d8", "#ffd400", "#e5309b", "#ffffff", "#0b1118"
G = 3735 / 1400                                            # the boxes below were read off a 1400 high view
JARS = [((95, 100, 190, 478), (225, 128, 312, 157)), ((103, 488, 216, 872), (196, 499, 260, 526)), ((103, 882, 212, 1270), (200, 897, 306, 940))]
PLANTS = [[((266, 176, 345, 300), (346, 147, 396, 169)), ((360, 70, 422, 298), (422, 155, 481, 176)), ((424, 92, 538, 298), (510, 161, 570, 183)),
           ((563, 78, 636, 306), (643, 155, 693, 179)), ((656, 90, 782, 335), (773, 145, 833, 172))],
          [((196, 456, 345, 690), (313, 527, 358, 548)), ((345, 508, 456, 662), (394, 489, 436, 511)), ((458, 470, 588, 660), (502, 473, 549, 496)),
           ((566, 452, 796, 688), (612, 535, 679, 558)), ((798, 448, 944, 700), (884, 477, 943, 501))],
          [((248, 820, 545, 980), (280, 890, 360, 916)), ((558, 822, 940, 985), (742, 834, 804, 859))]]


def font(n, bold=True):
    for f in ("AtkinsonHyperlegible-Bold.ttf" if bold else "AtkinsonHyperlegible-Regular.ttf", "seguisb.ttf" if bold else "segoeui.ttf"):
        try:
            return ImageFont.truetype(f, n)
        except OSError:
            pass
    return ImageFont.load_default(n)


def boxes(words):
    """{(line, place): box}, from the door. Where the map joins words that the typed copy splits, the box is shared out by length."""
    size, out = {(int(w["line"]), w["place"]): w["size"] for w in words}, {}
    with runlog.start(kind="exploration", reason=WHY, seed=None):
        places = book.ink(purpose="exploration", why=WHY, pages=["f88r"], copy="ZL3b", line_kinds="all", loose_text=False, trust="all")
    for p in places:
        line, ks = p.word.split(".")[1:] if p.word else ("", "w0")
        ks = [int(k) for k in ks[1:].split("-")]
        ks = range(ks[0], ks[-1] + 1)
        if not line or (int(line), ks[0]) not in size:
            continue
        x0, y0, x1, y1 = p.ink_box or p.box
        x0, y0, x1, y1 = x0 - 7, y0 - 6, x1 + 7, y1 + 6
        total = sum(size[int(line), k] for k in ks)
        for k in ks:
            x = x0 + (x1 - x0) * size[int(line), k] / total
            out[int(line), k] = (x0, y0, x, y1)
            x0 = x
    return out


def main():
    data = json.loads((ROOT / "results/round43/page88r.json").read_text(encoding="utf-8"))
    words, photo = data["words"], Image.open(sys.argv[1]).convert("RGB")
    at = boxes(words)
    missing = [w for w in words if (int(w["line"]), w["place"]) not in at]
    print("words with no place on the photograph:", len(missing), "flagged:", sum(bool(w["letter"] or w["number"] or w["label"]) for w in missing))
    words = [w for w in words if w not in missing]
    W, H, side, top = photo.width - 160, 3560, 1010, 250
    im = Image.new("RGB", (W + side, H + top - 60), INK)
    im.paste(photo.crop((40, 60, 40 + W, 60 + H)), (0, top))
    d = ImageDraw.Draw(im, "RGBA")
    f = lambda b: (b[0] - 40, b[1] - 60 + top, b[2] - 40, b[3] - 60 + top)  # noqa: E731
    g = lambda b: f([v * G for v in b])  # noqa: E731

    def tag(x, y, text, fill, size=40, ink=INK):
        t = font(size)
        a = d.textbbox((0, 0), text, font=t)
        w, h = a[2] - a[0] + 18, a[3] - a[1] + 14
        x = min(max(x, 0), W - w)
        d.rounded_rectangle((x, y, x + w, y + h), 8, fill=fill, outline=INK, width=3)
        d.text((x + 9 - a[0], y + 7 - a[1]), text, font=t, fill=ink)
        return w, h

    def dashed(b, colour):
        x0, y0, x1, y1 = b
        for x in range(int(x0), int(x1), 36):
            for y in (y0, y1):
                d.line((x, y, min(x + 20, x1), y), fill=INK, width=10)
                d.line((x, y, min(x + 20, x1), y), fill=colour, width=6)
        for y in range(int(y0), int(y1), 36):
            for x in (x0, x1):
                d.line((x, y, x, min(y + 20, y1)), fill=INK, width=10)
                d.line((x, y, x, min(y + 20, y1)), fill=colour, width=6)

    def line(a, b, colour, width=8):
        d.line((*a, *b), fill=INK, width=width + 6)
        d.line((*a, *b), fill=colour, width=width)

    def nearest(a, b):
        """A line from the edge of box a to the middle of box b."""
        x, y = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
        return (min(max(x, a[0]), a[2]), min(max(y, a[1]), a[3])), (x, y)

    label_at = {}
    number = {0: 1, 1: 12, 2: 23}
    for r, ((jar, name), plants) in enumerate(zip(JARS, PLANTS)):
        d.rectangle(g(jar), outline=INK, width=16)
        d.rectangle(g(jar), outline=PINK, width=10)
        line(*nearest(g(name), g(jar)), PINK)
        d.rectangle(g(name), outline=PINK, width=7)
        tag(g(jar)[0], g(jar)[1] - 62, f"JAR {r + 1}", PINK, 46, WHITE)
        for i, (plant, name) in enumerate(plants):
            dashed(g(plant), CYAN)
            line(*nearest(g(name), g(plant)), CYAN)
            d.rectangle(g(name), outline=CYAN, width=7)
            tag(g(plant)[0] + 6, g(plant)[3] - 62, f"{r + 1}.{i + 1}", CYAN, 44)
            label_at[number[r] + 1 + i] = g(name)
    for w in words:                                        # the flags
        b = f(at[int(w["line"]), w["place"]])
        x0, y0, x1, y1 = b
        if w["number"]:
            d.rectangle(b, fill=(255, 212, 0, 95), outline=YELLOW, width=4)
            tag(x0 - 6, y1 - 8, "N?", YELLOW, 21)
        if w["letter"]:
            if w["all"]:
                d.rectangle(b, outline=INK, width=8)
                d.rectangle(b, outline=WHITE, width=5)
            else:
                d.line((x0, y1, x1, y1), fill=INK, width=6)
            tag(x1 - 20, y0 - 20, w["letter"], WHITE if w["all"] else INK, 23, INK if w["all"] else WHITE)
        elif w["all"]:
            d.rectangle(b, outline=WHITE, width=7)
        if w["label"]:
            a = label_at[int(w["label"])]
            line(((a[0] + a[2]) / 2, a[3]), ((x0 + x1) / 2, y0), YELLOW, 8)
            d.rectangle(b, outline=YELLOW, width=9)
            tag((a[0] + a[2]) / 2 + 150, (a[3] + y0) / 2 - 20, "this label is also in the text", YELLOW, 32)

    d.text((40, 34), "Page 88r: is each row a recipe?", font=font(104), fill=WHITE)
    d.text((44, 160), "Voynich manuscript. Letters and N? are counting marks. No word has a known meaning.", font=font(48, False), fill="#c9d4de")
    x = W + 50

    def para(y, text, size=42, fill=WHITE, bold=False, wide=side - 90):
        t, row = font(size, bold), ""
        for w in text.split():
            if d.textlength(row + " " + w, font=t) > wide:
                d.text((x, y), row, font=t, fill=fill)
                y, row = y + int(size * 1.3), w
            else:
                row = (row + " " + w).strip()
        d.text((x, y), row, font=t, fill=fill)
        return y + int(size * 1.3)

    for r, y in enumerate((300, 1290, 2230)):
        mine = [w for w in words if w["passage"] == r + 1]
        y = para(y, f"Row {r + 1}", 72, bold=True) + 8
        named = sum(1 for w in mine if w["label"])
        plants, labels = len(PLANTS[r]), (5, 5, 3)[r]
        said = f"{plants} plants, 1 jar, {len(mine)} words of text" if plants == labels else f"{plants} plants, {labels} label words, 1 jar, {len(mine)} words of text"
        y = para(y, said) + 16
        for big, text, colour in ((sum(w["number"] for w in mine), "N? places: a very common word just before a rare one, as in \"3 roots\"", YELLOW),
                                  (sum(w["all"] for w in mine), "white boxes: a word that is in all three passages, as \"and\" would be", WHITE),
                                  (named, "of its labels in its own text", CYAN)):
            d.text((x, y), str(big), font=font(84), fill=colour)
            keep, x = x, x + 130
            y = max(para(y + 8, text, 38, "#dfe7ee", wide=side - 220), y + 100) + 18
            x = keep
    y = para(3120, "Key", 56, bold=True) + 4
    letters = {}
    for w in words:
        if w["letter"]:
            letters[w["letter"]] = (w["times"], len({v["passage"] for v in words if v["letter"] == w["letter"]}))
    y = para(y, "Same letter = same word: " + ", ".join(f"{k} {n} times" for k, (n, _) in sorted(letters.items())), 36)
    y = para(y, "White letter tag = in all three passages. Dark tag = in one or two.", 36)
    para(y + 14, "Photo: Beinecke MS 408, Yale. Word positions: Ryan Allen, Voynich glyph map (CC BY 4.0). Drawings and labels boxed by eye.", 28, "#9fb0bf")
    im.save(sys.argv[2])
    for r, (y0, y1) in enumerate(((410, 1410), (1390, 2400), (2370, 3270))):
        im.crop((180, y0, W, y1)).save(sys.argv[2].replace(".png", f"_row{r + 1}.png"))
    im.resize((im.width * 1500 // im.height, 1500), Image.LANCZOS).save(sys.argv[2].replace(".png", "_small.png"))


if __name__ == "__main__":
    main()
