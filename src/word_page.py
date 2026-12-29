"""Build the page of the word model from the saved figures. It does not read the manuscript.

    python -I src/word_page.py       # weights/word_weights.csv, weights/model.json, weights/page.html -> weights/index.html

Colours, typeface and buttons are those of the big map (graph/parts).
"""
import base64
import csv
import json
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import word_weights as ww  # noqa: E402

HERE, PARTS = ww.ROOT / "weights", ww.ROOT / "graph/parts"
WIDE, HIGH = 760, 760


def places(links, rounds=900):
    """[word number, x, y] for every word with a link. Linked words are near each other. Same data, same picture."""
    ids = sorted({w for l in links for w in l[:2]}, key=lambda w: (str(w).count("+"), int(str(w).split("+")[0]), str(w)))
    at = {w: i for i, w in enumerate(ids)}
    a, b = np.array([[at[l[0]], at[l[1]]] for l in links if l[0] != l[1]]).T
    pos = np.random.default_rng(51).normal(size=(len(ids), 2)) * 150
    for step in range(rounds):
        gap = pos[:, None] - pos[None]
        d2 = (gap ** 2).sum(-1) + 25
        move = (gap * (4200 / d2 + (d2 < 62 ** 2) * .8)[..., None]).sum(1)
        pull = (pos[b] - pos[a]) * .09
        np.add.at(move, a, pull)
        np.add.at(move, b, -pull)
        move -= pos * .07
        size = np.sqrt((move ** 2).sum(1, keepdims=True)) + 1e-9
        pos += move / size * np.minimum(size, 25 * (1 - step / rounds) + .3)
    low, high = pos.min(0), pos.max(0)
    pos = 45 + (pos - low) / (high - low) * (np.array([WIDE, HIGH]) - 90)
    for _ in range(300):                                          # push apart any two shapes that stand too close
        gap = pos[:, None] - pos[None]
        d = np.sqrt((gap ** 2).sum(-1)) + 1e-9
        pos = np.clip(pos + (gap / d[..., None] * (np.clip(72 - d, 0, None) * (d > 1e-6))[..., None]).sum(1) * .2, 45, WIDE - 45)
    return [[w, round(float(x), 1), round(float(y), 1)] for w, (x, y) in zip(ids, pos)]


FANCY = ("stretched", "ornate", "doubled")
FLAIR = {
    "what": "Letters drawn with extra flair: a long bar, extra curls, a doubled loop. Most is known about the first letter of a paragraph, because only that was looked at on photographs. Nobody has looked at every word for flair.",
    "how it was made": "Two AI lookers, each alone, gave the shape of each first letter; they agreed 0.78 and 0.91 beyond luck. No person has checked it. Every paragraph is in flair.json. In 'words', drawn fancy counts only paragraphs where both lookers said stretched, ornate or doubled.",
    "third branch": "Most paragraphs begin with a tall sign that may be decoration. 'under an extra tall sign' counts how often a paragraph's first word becomes this word when that sign is taken off. Use it to test an idea with and without the flourish. Taking a sign off any word of that length gives a real word about as often (../OPENER.md), so it does not prove the sign is decoration.",
    "known trap": "The shape is tied to the letter: nearly every stretched one is typed 'p', and every agreed 't' and 'k' is plain. So shape cannot be tested apart from the letter with these marks (../FLAIR-PROOF.md).",
    "tried and dropped": "Finding flair from the size of the ink in the glyph map: most words it flagged were map boxes over two lines. Long tails at line ends: the two lookers' counts did not go together."}


def flair():
    """The flair part of the model, from weights/flair.json and weights/flair_ideas.json. Words are numbers."""
    F, ideas = (json.loads((HERE / f).read_text(encoding="utf-8")) for f in ("flair.json", "flair_ideas.json"))
    got, signs = defaultdict(lambda: [0, 0, 0, 0]), defaultdict(Counter)
    for _, _, word, sign, shape, rest in F["openers"]:
        if isinstance(word, int):
            got[word][0] += 1
            got[word][1] += shape in FANCY
        if isinstance(rest, int):
            got[rest][2] += 1
            got[rest][3] += shape in FANCY
            signs[rest][sign] += 1
    rare = Counter(x[1] for x in F["rare signs"] if isinstance(x[1], int))
    for w in rare:
        got[w]
    shapes = Counter(x[4] for x in F["openers"])
    return {**FLAIR, "paragraphs": {"all": len(F["openers"]), **dict(shapes.most_common())},
            "columns": ["word", "opens a paragraph", "of those drawn fancy", "opens a paragraph under an extra tall sign", "of those drawn fancy", "which signs", "uses with a rare sign"],
            "words": [[w, *got[w], " ".join(f"{s}{n}" for s, n in sorted(signs[w].items())), rare[w]] for w in sorted(got)],
            "what it could be": ideas}


def add_flair(text):
    """Put the flair part last in model.json, one row on one line."""
    L, new, end = json.loads(text), flair(), chr(10)
    if L.get("flair") == new:
        return text
    mark = "," + end + ' "flair": {'
    if "flair" in L:
        text = text[:text.rindex(mark)] + end + "}"
    show = lambda x: json.dumps(x, ensure_ascii=False)  # noqa: E731
    rows = [show(k) + ": " + ("[" + end + "   " + ("," + end + "   ").join(map(show, v)) + end + "  ]" if k in ("words", "what it could be") else show(v)) for k, v in new.items()]
    text = text.rstrip()[:-1].rstrip() + mark + end + "  " + ("," + end + "  ").join(rows) + end + " }" + end + "}" + end
    assert json.loads(text) == {**L, "flair": new}
    return text


def build():
    with (HERE / "word_weights.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    L = json.loads((HERE / "model.json").read_text(encoding="utf-8"))
    if L["guide"] != ww.GUIDE:                                    # the guide's words may change without reading the book again
        new = json.dumps(ww.GUIDE, ensure_ascii=False, indent=1).replace("\n", "\n ")
        text = (HERE / "model.json").read_text(encoding="utf-8")
        start, end = text.index('"guide": ') + 9, text.index('"marks": {')
        text = text[:start] + new + ",\n " + text[end:]
        assert json.loads(text) == {**L, "guide": ww.GUIDE}
        (HERE / "model.json").write_text(text, encoding="utf-8", newline="")
    old = (HERE / "model.json").read_text(encoding="utf-8")
    new = add_flair(old)
    if new != old:
        (HERE / "model.json").write_text(new, encoding="utf-8", newline="")
    L = json.loads(new)
    keys = [s for s, *_ in ww.SIDES]
    words = [[int(r["word number"]), int(r["uses"]), float(r["in 100 lines"]), r["part it leans to"]] + [float(r[k]) for k in keys] for r in rows]
    data = {"guide": {k: ww.GUIDE[k] for k in ("done with this model", "next")}, "sides": ww.SIDES, "words": words, "spread": [round(statistics.pstdev(w[4 + i] for w in words) or 1, 3) for i in range(len(keys))], "graphs": {k: {"links": [l for l in g["links"]], "places": places(g["links"]), "luck": g["links by luck"]} for k, g in L["graphs"].items()},
            "pairs": L["one_or_two"]["pairs"], "flair": {k: L["flair"][k] for k in ("words", "paragraphs", "what it could be")}, "leans": L["one_or_two"]["leans"],
            "wide": WIDE, "high": HIGH, "mapped": L["marks"]["MAPPED"], "total": L["counts"]["words"], "different": L["counts"]["different words"], "pages": L["counts"]["pages"]}
    fonts = "".join("@font-face{font-family:'Atkinson Hyperlegible';font-weight:%d;font-display:swap;src:url(data:font/woff2;base64,%s) format('woff2')}\n"
                    % (w, base64.b64encode((PARTS / f"atkinson-hyperlegible-latin-{n}.woff2").read_bytes()).decode()) for w, n in ((400, "386222"), (700, "a0b5f6")))
    html = (HERE / "page.html").read_text(encoding="utf-8")
    for key, value in {"FONTS": fonts, "STYLEGUIDE": (PARTS / "styleguide.css").read_text(encoding="utf-8"), "DATA": json.dumps(data, separators=(",", ":")).replace("<", "\\u003c")}.items():
        assert html.count("/*{{%s}}*/" % key) == 1, key
        html = html.replace("/*{{%s}}*/" % key, value)
    (HERE / "index.html").write_text(html, encoding="utf-8", newline="")
    return len(words), len(data["graphs"]["two"]["links"]), len(data["graphs"]["one"]["links"])


if __name__ == "__main__":
    print("%d words, %d links as typed, %d with the doubtful pairs joined" % build())
