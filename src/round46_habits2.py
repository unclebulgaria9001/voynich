"""Round 46, second method: the published habits it is tuned to. Made-up books only; opens no text itself.

    python -X utf8 -I src/round46_habits2.py fresh 21001 21020 work/par/r46/second/habits_fresh.jsonl

The 57 habits of src/round46_habits.py, with the pairs and strips of Rounds 51 and 52 and twelve more from CURRIER-A.md, section 2.
The allowed gaps below were written before the second method was tuned.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import a_claims_run as ac  # noqa: E402
import fakebooks_read as fr  # noqa: E402
import round46_habits as hb  # noqa: E402
import round46_make2 as mk  # noqa: E402
import round52_strips as st  # noqa: E402

R51, R52, CA = "ROUND51-REVIEW.md, section 1", "ROUND52-RESULT.md", "CURRIER-A.md, section 2"
MAP = {"pairs of common words, thinner half": (3360, R51, 500, "free"),          # 3,488 and 3,235: the middle of the two typed copies
       "halves alike, as Round 51": (.152, R52, .035, "free"),
       "halves alike, inside pages": (.085, R52, .025, "free"),
       "halves alike, no twins": (.082, R52, .025, "free"),
       "halves alike, place": (.080, R52, .025, "free"),
       "halves alike, two signs": (.075, R52, .025, "free"),
       "halves alike, no look-alikes": (.068, R52, .025, "free")}
CLAIMS = {"neighbours one sign apart (per 1000 pairs)": ((51, 40), 10),
          "a word comes back later in its line, not next to itself (per 1000 words)": ((28.7, 33.0), 6),
          "  of those, one of the ten commonest words (share)": ((.571, .491), .12),
          "words of 1 to 3 signs (share)": ((.36, .24), .05),
          "share of a line's words also in the line above": ((.056, .065), .015),
          "share of words used once": ((.23, .15), .03)}
MORE = {f"{k.replace('  of those', 'doubled words').strip()}, {s}": (v[i], CA, tol, "free") for k, (v, tol) in CLAIMS.items() for i, s in enumerate("AB")}
TARGETS = {**hb.TARGETS, **MAP, **MORE}


def halves(book):
    rows = mk.rows(book)
    style = {p["name"]: p["language"] or "A" for p in json.loads(mk.LAYOUT.read_text(encoding="utf-8"))["pages"]}
    pages = {}
    for p, _l, ws in rows:
        pages.setdefault(p, []).append(ws)
    return [(style[p], ls) for p, ls in pages.items()]


def habits(book, full=True, light=True):
    out = hb.habits(book, full=full, light=light)
    g = st.score(halves(book), (1500,))
    out["pairs of common words, thinner half"] = g["pairs"]
    for k, v in g["alike"].get("1500", {}).items():
        out[f"halves alike, {k}"] = v
    pages = fr.as_pages(book)
    for p in pages:
        p.language = p.language or "A"
    _, open_ = fr.split(pages)
    for s in "AB":
        ps = [ls for p, ls in hb.paras(open_) if p.language == s and ls]
        m = ac.measures([[[tuple(hb.glyphs(w)) for w in l.words] for l in ls] for ls in ps],
                        [[(l.starts_paragraph, len(l.words)) for l in ls] for ls in ps])
        for k in CLAIMS:
            out[f"{k.replace('  of those', 'doubled words').strip()}, {s}"] = round(float(m[k]), 4)
    return out


def miss(got):
    """habit -> ((middle of the books - published) / allowed gap) squared, at most 9."""
    out = {}
    for name, (want, _w, tol, kind) in TARGETS.items():
        x = [g[name] for g in got if g.get(name) is not None]
        if kind == "page shape":
            continue
        if x:
            out[name] = round(min(9.0, ((float(np.median(x)) - want) / tol) ** 2), 3)
        elif "halves alike" in name:
            out[name] = 9.0
    return out


def show(got):
    keep, hb.TARGETS = hb.TARGETS, TARGETS
    try:
        return hb.show(got)
    finally:
        hb.TARGETS = keep


if __name__ == "__main__":
    a, b, path = int(sys.argv[2]), int(sys.argv[3]), Path(sys.argv[4])
    done = {json.loads(r)["book"] for r in path.read_text(encoding="utf-8").splitlines()} if path.exists() else set()
    for s in range(a, b + 1):
        if s not in done:
            with path.open("a", encoding="utf-8", newline="\n") as f:
                f.write(json.dumps({"book": s, **habits(mk.write(s), light=False)}) + "\n")
            print(s, flush=True)
