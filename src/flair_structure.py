"""FLAIR-PLAN.md, structure only: which typed paragraphs the job F photographs cover, how long each is, which sheet,
section, style and scribe it is in, and which typed sign opens it. No candidate statistic is computed here.

    python -I src/flair_structure.py
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT, glyphs, load

OUT = ROOT / "results" / "flair_plan_structure.json"
LISTS = [ROOT / "results" / "flair" / f"f{i}_files.txt" for i in (1, 2, 3, 4)]
CLASS = {"p": "p", "cph": "p", "f": "f", "cfh": "f", "t": "t", "cth": "t", "k": "k", "ckh": "k"}


def listed_pages():
    out = {}
    for i, path in enumerate(LISTS, 1):
        for row in path.read_text(encoding="utf-8").split():
            m = re.search(r"/\d+_([^/]+)\.jpg$", row)
            if m:
                out.setdefault("f" + m.group(1), []).append(f"f{i}")
    return out


def main():
    listed = listed_pages()
    pages = {p.name: p for p in load()}
    paras, skipped = [], []
    for name, who in listed.items():
        p = pages.get(name)
        if p is None:
            skipped.append(name)
            continue
        cur = None
        n = 0
        for l in p.lines:
            if l.kind[:1] != "P" or not l.words:
                continue
            if l.starts_paragraph or cur is None:
                n += 1
                first = glyphs(l.words[0])[0]
                cur = {"page": name, "leaf": p.leaf, "sheet": f"q{p.quire}b{p.bifolio}",
                       "stratum": f"{p.section}/{p.language}/{p.hand}", "style": p.language, "n": n,
                       "lookers": who, "letter": CLASS.get(first, "other"), "lines": 0, "words": 0,
                       "body_words": 0}
                paras.append(cur)
                cur["lines"] += 1
                cur["words"] += len(l.words)
                continue
            cur["lines"] += 1
            cur["words"] += len(l.words)
            cur["body_words"] += len(l.words)      # every line after the first
    out = {"what": "structure only for FLAIR-PLAN.md; no candidate statistic", "pages listed": len(listed),
           "listed but not a typed open page": skipped, "paragraphs": paras}
    OUT.write_text(json.dumps(out), encoding="utf-8")
    print("pages listed", len(listed), "not typed/open", len(skipped), skipped[:20])
    print("paragraphs", len(paras), "pages with paragraphs", len({q["page"] for q in paras}))
    for min_body in (0, 10, 15, 20):
        keep = [q for q in paras if q["body_words"] >= min_body and q["style"] in "AB" and q["style"]]
        print("body >=", min_body, len(keep), Counter(q["stratum"] for q in keep).most_common(12))
    keep = [q for q in paras if q["body_words"] >= 15 and q["style"] in ("A", "B")]
    print("letters", Counter(q["letter"] for q in keep))
    print("first on page", sum(q["n"] == 1 for q in keep))
    cells = Counter((q["sheet"], q["stratum"], q["letter"]) for q in keep)
    print("cells sheet x letter:", len(cells), "paras in cells of 2+:", sum(v for v in cells.values() if v > 1))
    cells = Counter((q["sheet"], q["stratum"], q["letter"], q["n"] == 1) for q in keep)
    print("cells sheet x letter x first:", len(cells), "paras in cells of 2+:", sum(v for v in cells.values() if v > 1))
    cells = Counter((q["page"], q["letter"]) for q in keep)
    print("cells page x letter:", len(cells), "paras in cells of 2+:", sum(v for v in cells.values() if v > 1))
    import statistics
    print("median body words", statistics.median(q["body_words"] for q in keep))


if __name__ == "__main__":
    main()
