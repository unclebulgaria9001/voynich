"""How much do the two typed copies disagree, sign by sign? Numbers only, no words.

Exploration, through the door. Why: the key search's judge must allow for wrongly read signs, and the allowance has to
be set from how noisy the typed text is, before the real run. This prints rates only: no word of the manuscript is
written anywhere.

    python -X utf8 src/noise_copies.py
"""
import difflib
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import book
import runlog

WHY = "Noise between the two typed copies, per sign, to set the key search's allowance for wrong signs before the run"
OUT = Path(__file__).resolve().parents[1] / "work/noise/copies.json"


def signs(line, spaces):
    """One string for a line: words joined by a space under the reading asked for."""
    return " ".join(line.words)


def rates(a_pages, b_pages):
    b = {(l.page, l.number): l for p in b_pages for l in p.lines}
    tot = defaultdict(lambda: [0, 0, 0, 0, 0])   # key -> [lines, lines differing, signs, sign edits, word-count differs]
    for p in a_pages:
        for l in p.lines:
            m = b.get((l.page, l.number))
            if m is None:
                continue
            sa, sb = signs(l, None), signs(m, None)
            sm = difflib.SequenceMatcher(None, sa, sb, autojunk=False)
            edits = sum(max(i2 - i1, j2 - j1) for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != "equal")
            for key in ("all", f"style {p.language or '-'}", f"kind {l.kind[0]}", f"section {p.section}",
                        f"hand {p.hand or '-'}"):
                t = tot[key]
                t[0] += 1
                t[1] += sa != sb
                t[2] += len(sa.replace(" ", ""))
                t[3] += edits
                t[4] += len(l.words) != len(m.words)
    return {k: {"lines": v[0], "lines differing": v[1], "share of lines differing": round(v[1] / v[0], 4),
                "signs": v[2], "sign edits": v[3], "edits per 100 signs": round(100 * v[3] / max(v[2], 1), 3),
                "lines whose word count differs": v[4]} for k, v in sorted(tot.items())}


def main():
    out = {}
    with runlog.start(kind="exploration", reason=WHY, seed=None):
        for spaces in ("split", "join"):
            a = book.read(purpose="exploration", why=WHY, pages="open", copy="ZL3b", line_kinds="all",
                          loose_text=False, spaces=spaces, give="words")
            c = book.read(purpose="exploration", why=WHY, pages="open", copy="IT2a", line_kinds="all",
                          loose_text=False, spaces=spaces, give="words")
            out[f"spaces {spaces}"] = rates(a, c)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    for s, r in out.items():
        print(f"== {s}")
        for k, v in r.items():
            print(f"  {k:28s} lines {v['lines']:5d}  differing {v['share of lines differing']:.3f}  "
                  f"edits per 100 signs {v['edits per 100 signs']:.2f}  word-count differs {v['lines whose word count differs']}")


if __name__ == "__main__":
    main()
