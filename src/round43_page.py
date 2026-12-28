"""Round 43, a picture: page 88r with its jars, plants and labels boxed, and the words of its passages flagged by counting rules.
Exploration, no test.

    python -I src/round43_page.py        # writes results/round43/page88r.json: places and flags, never a word

    letter   the word stands three times or more in the passages of this page. Same letter, same word.
    all      the word stands in all three passages of the page, as "and" or a set instruction might.
    number   one of the 12 commonest words of all recipe passages, just before a word used once or twice there (the AMOUNT rule).
    label    the word is also a label on this page.
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import book  # noqa: E402
import round43_core as core  # noqa: E402
import runlog  # noqa: E402
from round43_run import READS  # noqa: E402

WHY = "Round 43, a picture of page 88r: where words come back and which common words stand before rare ones"


def main():
    with runlog.start(kind="exploration", reason=WHY, seed=None) as run:
        pages = book.read(purpose="exploration", why=WHY, **READS)
        rows = [(n, k, w) for n, k, w in core.passages(pages)]
        count = Counter(w for _, _, ws in rows for w in ws)
        usual = {w for w, _ in sorted(count.items(), key=lambda k: (-k[1], k[0]))[:12]}
        page = next(p for p in pages if p.name == "f88r")
        labels, body, part, raw = {}, [], -1, {(l.number, k + 1): w for l in page.lines for k, w in enumerate(l.words)}
        before = "L"
        for l in page.lines:
            ws = list(map(core.signs, l.words))
            if l.kind[0] == "L":
                labels.update({w: l.number for w in ws})
            else:
                part += before == "L"
                body += [(part, l.number, k + 1, w) for k, w in enumerate(ws)]
            before = l.kind[0]
        here, where = Counter(w for *_, w in body), {}
        for p, _, _, w in body:
            where.setdefault(w, set()).add(p)
        letter = {w: chr(65 + i) for i, (w, c) in enumerate(sorted(here.items(), key=lambda k: (-k[1], k[0]))) if c > 2}
        out = []
        for i, (p, line, k, w) in enumerate(body):
            follow = body[i + 1] if i + 1 < len(body) and body[i + 1][0] == p else None
            out.append(dict(passage=p + 1, line=line, place=k, size=len(raw[line, k]), letter=letter.get(w), all=len(where[w]) == 3, times=here[w],
                            number=bool(w in usual and follow and count[follow[3]] < 3), label=labels.get(w)))
        rule = [[n, k, len(ws), sum(a in usual and count[b] < 3 for a, b in zip(ws, ws[1:]))] for n, k, ws in rows]
        with run.result("results/round43/page88r.json").open("x", encoding="utf-8", newline="\n") as f:
            json.dump(dict(what="flags by place, never a word", words=out, rows=rule), f, separators=(",", ":"))
        run.reported_figures = 4
    print(Counter((o["line"]) for o in out)); print("letters", {letter[w]: (here[w], len(where[w])) for w in letter})
    print("in all three", sum(o["all"] for o in out), "number spots", [sum(o["number"] for o in out if o["passage"] == p) for p in (1, 2, 3)],
          "labels", [(o["line"], o["place"], o["label"]) for o in out if o["label"]])
    print("rows: page, plants, words, spots", rule)


if __name__ == "__main__":
    main()
