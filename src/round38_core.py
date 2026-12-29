"""Round 38: the frozen message finder (Round 36) on a book that comes in two typed copies. Nothing here reads a page.

    ready(pages)     pages from the door -> what the finder takes: paragraph lines only, without the 4 sealed leaves and without
                     words that hold an unreadable sign
    look(pages)      the finder's own answer for one copy. Its programs and limits are the frozen ones
    together(a, b)   one verdict from the two copies
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import round36_finder as fd  # noqa: E402
import round36_finder_habits as habits  # noqa: E402

SEALED = ("f8", "f48", "f49", "f51")
LIMITS = json.loads((fd.OUT / "limits.json").read_text(encoding="utf-8"))
FROZEN = json.loads((fd.OUT / "frozen.json").read_text(encoding="utf-8"))["files"]


def ready(pages):
    shape, book, quires = [], [], {}
    for p in pages:
        if p.leaf in SEALED:
            continue
        lines, body = [], []
        for l in p.lines:
            words = [w for w in l.words if w and "?" not in w]
            if l.kind[0] == "P" and words:
                lines.append((l.number, len(words), bool(l.starts_paragraph), bool(l.ends_paragraph)))
                body.append(words)
        if lines:
            q = quires.setdefault(p.quire, len(quires))
            shape.append({"name": p.name, "sheet": f"{q}.{p.bifolio}", "section": p.section, "language": p.language or "A", "lines": lines})
            book.append(body)
    return shape, book


def look(pages, name="a copy"):
    if fd.prints() != FROZEN:
        raise SystemExit("the finder is not the frozen one")
    shape, book = ready(pages)
    got = fd.result(fd.all_scores(shape, book) | {"book": name, "habits": habits.habits(shape, book)}, LIMITS)
    return got | {"words": sum(len(x) for p in book for x in p), "pages": len(book)}


def together(a, b):
    """One verdict from the two copies.

    lead      both copies say "message", and at least one of them from the running text. If both rest on hidden channels, it must
              be the same channel, and neither copy may be unlike the training books (all five false alarms on outside books of
              Round 36 came from hidden channels in such books)
    nothing   neither copy says "message", and the middle of the two scores is under the finder's own limit for "no message"
    """
    ways = [g["score from"] for g in (a, b)]
    if a["answer"] == b["answer"] == "message":
        if "running text" in ways or (a["best channel"] == b["best channel"] and not any(g["outside what I was trained on"] for g in (a, b))):
            return "lead"
    elif "message" not in (a["answer"], b["answer"]) and (a["score"] + b["score"]) / 2 < LIMITS["no message below"]:
        return "nothing"
    return "cannot tell"
