"""Second look at the two largest A-against-B surprises in a_claims_run.py, a different way.

  1. Words ending in m sit at the line end far less in Currier A than in Currier B.
  2. Line-first words starting with two of y, d, s are commoner in Currier A.

Checked (a) page by page on the Zandbergen-Landini text (middle page value, pages with 5 or more cases), so a few
pages cannot drive it, and (b) on a second transliteration (Takahashi, IT2a-n.txt in the same loader), whole text.
Open pages only, paragraph lines only.

    python -I src/a_check_run.py
"""
import json
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import IT, ROOT, ZL, glyphs, load

FRONT = {"y", "d", "s"}


def lines_of(p):
    return [[tuple(glyphs(w)) for w in l.words if glyphs(w)] for l in p.lines if l.kind[:1] == "P" and l.words]


def count(pages):
    m_last = m_all = words = lastslots = 0
    ff = starts = 0
    per_m, per_f = [], []
    for p in pages:
        pm = pl = 0
        for line in lines_of(p):
            if not line:
                continue
            words += len(line)
            lastslots += 1
            for i, w in enumerate(line):
                if w[-1] == "m":
                    m_all += 1
                    pm += 1
                    if i == len(line) - 1:
                        m_last += 1
                        pl += 1
            if len(line) > 1:
                starts += 1
                w = line[0]
                ff += len(w) > 2 and w[0] in FRONT and w[1] in FRONT
        if pm >= 5:
            per_m.append(pl / pm)
    return {"pages": len(pages), "words": words,
            "m words that are last in the line (share)": round(m_last / max(1, m_all), 3),
            "times the share of all words that are last": round((m_last / max(1, m_all)) / (lastslots / words), 2),
            "middle page value of that share (pages with 5+ m words)": round(statistics.median(per_m), 3) if per_m else None,
            "pages with 5+ m words": len(per_m),
            "line-first word starts with two of y, d, s (per 1000 line starts)": round(1000 * ff / max(1, starts), 1)}


def main():
    out = {}
    for tag, path in (("Zandbergen-Landini", ZL), ("Takahashi", IT)):
        pages = load(path)
        for lang in ("A", "B"):
            out[f"{tag}, Currier {lang}"] = count([p for p in pages if p.language == lang])
    (ROOT / "results" / "a_check.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
