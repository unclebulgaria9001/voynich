"""Round 37, a picture only: where in the body text the label words that come back stand. Exploration, no test.

    python -I src/round37_picture.py        # writes results/round37/places.json

It holds places and counts. No word of the book is printed or stored: a label word is only a number.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import book  # noqa: E402
import round37_core as core  # noqa: E402
import runlog  # noqa: E402
from round37_run import PAGES  # noqa: E402

ROOT = runlog.ROOT
WHY = "Round 37, a picture: where the label words that come back stand in the body text"


def main():
    with runlog.start(kind="exploration", reason=WHY, seed=core.SEED) as run:
        b = core.Book(book.read(purpose="exploration", why=WHY, pages=PAGES, copy="ZL3b", line_kinds="all", loose_text=False,
                                spaces="split", give="words"))
        cases = core.returns(b, np.random.default_rng([core.SEED, 0]), 200)[1]       # the 240 of the run, with their size
        first, own = {}, {}
        for i, w, kind, _, _ in b.labels:
            first.setdefault(w, kind)
            own.setdefault(w, set()).add(i)
        at = {}                                              # word -> its places: page, line, place in line, was it on a labelled page
        pages = []
        for i, (p, body) in enumerate(zip(b.pages, b.body)):
            pages.append([p.name, b.part[i], [len(ws) for _, ws, _ in body]])
            for r, (_, ws, _) in enumerate(body):
                for k, w in enumerate(ws):
                    at.setdefault(w, []).append([i, r, k])
        score = {w: round(float(z), 2) for z, w, _ in cases}
        words = [dict(kind=core.KINDS.get(first[w], "other"), size=z, label_pages=sorted(own[w]), uses=at[w])
                 for w, z in sorted(score.items(), key=lambda x: -x[1])]
        rng = np.random.default_rng([core.SEED, 99])         # one ordinary word for each small-plant word, used about as often, mostly in the same part
        usual = [w for w, us in at.items() if w not in own and len(w) > 1]
        twin = []
        for x in words:
            if x["kind"] != "small plant":
                continue
            n = {}
            for u in x["uses"]:
                n[pages[u[0]][1]] = n.get(pages[u[0]][1], 0) + 1
            main_part = max(n, key=n.get)                    # where the label word is used most
            near = {w: abs(len(at[w]) - len(x["uses"])) for w in usual if sum(pages[u[0]][1] == main_part for u in at[w]) * 2 > len(at[w])}
            like = [w for w, d in near.items() if d == min(near.values())]
            twin.append(at[like[rng.integers(len(like))]])
        out = dict(what="Places of label words in the body text. No word is given.", pages=pages, words=words, twins=twin,
                   label_words=len(own), label_words_in_body=sum(w in at for w in own))
        with run.result("results/round37/places.json").open("x", encoding="utf-8", newline="\n") as f:
            json.dump(out, f, separators=(",", ":"))
        run.reported_figures = 2
    plant = [x for x in words if x["kind"] == "small plant"]
    print(len(words), len(plant), np.mean([x["size"] for x in plant]), out["label_words"], out["label_words_in_body"])
    for x in plant:
        n = {}
        for u in x["uses"]:
            n[pages[u[0]][0]] = n.get(pages[u[0]][0], 0) + 1
        print(x["size"], len(x["uses"]), [pages[i][0] for i in x["label_pages"]], sorted(n.items(), key=lambda q: -q[1])[:5])


if __name__ == "__main__":
    main()
