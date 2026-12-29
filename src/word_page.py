"""Build the page of the word model from the saved figures. It does not read the manuscript.

    python -I src/word_page.py       # weights/word_weights.csv, weights/model.json, weights/page.html -> weights/index.html

Colours, typeface and buttons are those of the big map (graph/parts).
"""
import base64
import csv
import json
import statistics
import sys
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
    keys = [s for s, *_ in ww.SIDES]
    words = [[int(r["word number"]), int(r["uses"]), float(r["in 100 lines"]), r["part it leans to"]] + [float(r[k]) for k in keys] for r in rows]
    data = {"guide": {k: ww.GUIDE[k] for k in ("done with this model", "next")}, "sides": ww.SIDES, "words": words, "spread": [round(statistics.pstdev(w[4 + i] for w in words) or 1, 3) for i in range(len(keys))], "graphs": {k: {"links": [l for l in g["links"]], "places": places(g["links"]), "luck": g["links by luck"]} for k, g in L["graphs"].items()},
            "pairs": L["one_or_two"]["pairs"], "leans": L["one_or_two"]["leans"],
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
