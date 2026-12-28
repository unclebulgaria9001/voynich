"""SCRIBES: made-up check files with a known, planted number of one-word paragraph endings.

    python -I src/scribes_fake.py results/scribes/fake

Writes, in that folder (which must be empty or new):
  fake_alto_<name>/fake_NNN.xml   ALTO pages in the eScriptorium / SegmOnto shape used by the real sources
                                  (MainZone, DefaultLine, DropCapitalLine, HeadingLine, DropCapitalZone, plus
                                  margin notes, running titles and lines between the lines that must be ignored)
  fake_tei_<name>.xml             TEI with <p> paragraphs and <lb/> line ends (plus <head> and <note> to ignore)
  truth.json                      per fake scribe: paragraphs of 3+ lines and how many end on one word

How a fake scribe writes: words of random length are poured into lines of about 40 letters (some lines
narrower, as beside a drawing); each paragraph keeps a drawn number of lines and its text runs out anywhere on
the last line (the free pour). Then a planted habit: with chance q, a paragraph that would end on one word
instead gets one more word on its last line. q = 0 is a free scribe, q = 1 a scribe who always avoids.
"""
import json
import random
import sys
from pathlib import Path

LETTERS = "abcdefghilmnopqrstuvxyz"


def word(rng):
    n = max(1, min(12, int(rng.lognormvariate(1.45, 0.45))))
    return "".join(rng.choice(LETTERS) for _ in range(n))


def lw(ws):
    return sum(len(w) for w in ws) + max(len(ws) - 1, 0)


def make_paragraph(rng, q):
    n = rng.choice([3, 3, 4, 4, 5, 6, 7, 9, 12])
    caps = [rng.choice([40, 40, 40, 38, 42, 30]) for _ in range(n)]
    lines, cur, i = [], [], 0
    while i < n - 1:
        w = word(rng)
        if cur and lw(cur) + 1 + len(w) > caps[i]:
            lines.append(cur)
            cur, i = [w], i + 1
        else:
            cur.append(w)
    target = rng.random() * caps[-1]
    while lw(cur) < target:
        w = word(rng)
        if lw(cur) + 1 + len(w) > caps[-1]:
            break
        cur.append(w)
    if len(cur) == 1 and rng.random() < q:
        cur.append(word(rng)[:3])          # the habit: never leave a word alone
    lines.append(cur)
    return lines


# ---------------------------------------------------------------- ALTO writer

HEAD = """<?xml version="1.0" encoding="UTF-8"?>
<alto xmlns="http://www.loc.gov/standards/alto/ns-v4#"><Tags>
<OtherTag ID="BT1" LABEL="MainZone"/><OtherTag ID="BT2" LABEL="DropCapitalZone"/>
<OtherTag ID="BT3" LABEL="MarginTextZone"/><OtherTag ID="BT4" LABEL="RunningTitleZone"/>
<OtherTag ID="LT1" LABEL="DefaultLine"/><OtherTag ID="LT2" LABEL="DropCapitalLine"/>
<OtherTag ID="LT3" LABEL="HeadingLine"/><OtherTag ID="LT4" LABEL="InterlinearLine"/>
</Tags><Layout><Page><PrintSpace>
"""


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace('"', "&quot;")


def tl(tag, x, y, text, w=None):
    w = w if w is not None else 20 * len(text)
    return (f'<TextLine TAGREFS="{tag}" HPOS="{x}" VPOS="{y}" WIDTH="{w}" HEIGHT="60">'
            f'<String CONTENT="{esc(text)}"/></TextLine>\n')


def write_alto(folder, paras, rng):
    """Pages of up to 26 rows. Paragraph starts cycle through three signals: a stand-alone drop-capital line,
    a drop-capital zone beside the first line, and a heading line (sometimes on the last row of the paragraph
    before, as a rubric filling that row). Three orphan lines open the first page (no start seen: not counted)."""
    folder.mkdir(parents=True)
    rows = [("orphan", ["orphan", "text", "here"])] * 3
    for k, P in enumerate(paras):
        sig = ("drop", "zone", "head")[k % 3]
        rows.append(("start-" + sig, P[0]))
        rows += [("text", l) for l in P[1:]]
    pages, cur = [], []
    for r in rows:
        cur.append(r)
        if len(cur) >= 26:
            pages.append(cur)
            cur = []
    if cur:
        pages.append(cur)
    # a final start so the last paragraph's end is seen
    pages[-1].append(("start-drop", ["finis", "est"]))
    for pn, rows in enumerate(pages):
        main, zones, y, last_y = [], [], 400, None
        for kind, ws in rows:
            text = " ".join(ws)
            if kind == "start-drop":
                main.append(tl("LT2", 150, y + 40, ws[0][0].upper(), 60))
                main.append(tl("LT1", 200, y, text))
            elif kind == "start-zone":
                zones.append(f'<TextBlock TAGREFS="BT2" HPOS="150" VPOS="{y}" WIDTH="200" HEIGHT="150"/>\n')
                main.append(tl("LT1", 380, y, text))
            elif kind == "start-head":
                if last_y is not None and rng.random() < 0.3:
                    main.append(tl("LT3", 1000, last_y, "Capitulum"))       # rubric on the row above
                else:
                    main.append(tl("LT3", 200, y, "Capitulum de rebus"))
                    y += 80
                main.append(tl("LT1", 200, y, text))
            else:
                main.append(tl("LT1", 200, y, text))
                if rng.random() < 0.05:
                    main.append(tl("LT4", 300, y - 30, "supra"))            # between the lines: ignored
            last_y = y
            y += 80
        xml = (HEAD + '<TextBlock TAGREFS="BT4" HPOS="500" VPOS="100" WIDTH="300" HEIGHT="60">'
               + tl("LT1", 500, 100, "RUNNING TITLE") + "</TextBlock>\n"
               + '<TextBlock TAGREFS="BT1" HPOS="150" VPOS="380" WIDTH="1000" HEIGHT="2200">\n'
               + "".join(main) + "</TextBlock>\n" + "".join(zones)
               + '<TextBlock TAGREFS="BT3" HPOS="1300" VPOS="400" WIDTH="200" HEIGHT="200">'
               + tl("LT1", 1300, 400, "nota bene") + "</TextBlock>\n"
               + "</PrintSpace></Page></Layout></alto>\n")
        (folder / f"fake_{pn + 1:03d}.xml").write_text(xml, encoding="utf-8")


def write_tei(path, paras):
    out = ['<TEI xmlns="http://www.tei-c.org/ns/1.0"><text><body><div>', "<head>Liber fictus</head>"]
    for k, P in enumerate(paras):
        note = '<note place="margin">nota</note>' if k % 7 == 0 else ""
        out.append("<p>" + note + "".join("<lb/>" + " ".join(l) + "\n" for l in P) + "</p>")
    out.append("</div></body></text></TEI>")
    path.write_text("\n".join(out), encoding="utf-8")


def main(folder):
    folder = Path(folder)
    if folder.exists() and any(folder.iterdir()):
        sys.exit(f"refusing: {folder} is not empty")
    folder.mkdir(parents=True, exist_ok=True)
    plan = [("fake_alto_free", 0.0, 150), ("fake_alto_avoid_all", 1.0, 150),
            ("fake_tei_free", 0.0, 150), ("fake_tei_avoid_half", 0.5, 150),
            ("fake_tei_free_small", 0.0, 70)]
    truth = {}
    for i, (name, q, n) in enumerate(plan):
        rng = random.Random(1000 + i)
        paras = [make_paragraph(rng, q) for _ in range(n)]
        truth[name] = {"planted_avoid_chance": q, "paragraphs_3plus": len(paras),
                       "one_word_endings": sum(len(P[-1]) == 1 for P in paras),
                       "lines": sum(len(P) for P in paras)}
        if name.startswith("fake_alto"):
            write_alto(folder / name, paras, rng)
        else:
            write_tei(folder / f"{name}.xml", paras)
    (folder / "truth.json").write_text(json.dumps(truth, indent=1), encoding="utf-8")
    print(json.dumps(truth, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
