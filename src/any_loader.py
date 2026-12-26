"""Read ANY text (not only the Voynich transliteration) into the same Page / Line shape that loader.py gives.

    from any_loader import load, set_aside
    set_aside("my_text.txt", share=0.2, seed=1)       # once, BEFORE anything is looked at
    pages = load("my_text.txt")                       # open pages only (held-back part left out)
    pages = load("my_text.txt", which="explore")      # first half of the open pages
    pages = load("my_text.txt", which="check", reason="claims for test X written down on 2027-01-03")

    python -I src/any_loader.py setaside <file> [--share 0.2] [--seed 1] [--lines-per-page 30]
    python -I src/any_loader.py describe <file> [--signs chars|sep:-|list:<file>]

The input file (plain UTF-8):

- One written line per text line. Words are split on spaces.
- A blank line, or a marker line starting with "#page", starts a new page. A marker may carry labels:
      #page f12r section=herbal scribe=2 style=A picture=plant
  "section", "scribe" (or "hand") and "style" (or "language") fill Page.section, Page.hand and Page.language.
  Anything else is kept in Page.labels. If the file has no page breaks at all, use --lines-per-page.
- A line "#para" marks the next text line as the first line of a paragraph. Lines starting "##" are comments.
- A line starting "@label " is a picture label, not running text (Line.kind "L0"; running text is "P0").

Signs (the units counted inside a word):

- "chars" (default): one character is one sign.
- "sep:<c>": signs are separated by <c> inside a word, e.g. "sep:-" for transcriptions like KU-RO or 012-045.
- "list:<file>": a file with one sign per line (e.g. "ch", "sh", "cth"); the longest match wins, other
  characters are one sign each.

Every word is also given in an ENCODED form, one private-use character per sign (Page.lines[i].words), so that the
frozen measures in measures.py, which count characters, count signs. The original spelling is in Line.raw_words,
and the sign table is in pages.signs (sign -> code character).

The held-back part: set_aside() picks whole pages (or whole groups of pages, if the marker gives a "leaf=" or
"sheet=" label) at random with a fixed seed, and writes data/any/<name>.split.json with three lists: heldback,
explore and check. load() leaves the held-back pages out unless which="heldback" and a written reason is given;
every such request, and every "check" request, is appended to logs/any_access.log.
"""
import argparse
import datetime
import json
import random
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import Line, Page, ROOT  # noqa: E402  (same shapes as the Voynich loader)

SPLIT_DIR = ROOT / "data" / "any"
ACCESS_LOG = ROOT / "logs" / "any_access.log"
CODE0 = 0xE000                      # first private-use character for encoded signs


class Pages(list):
    """A list of Page, plus .signs (sign -> code character), .source (path) and .sign_mode."""
    signs: dict = {}
    source: str = ""
    sign_mode: str = "chars"

    def decode(self, word):
        back = {v: k for k, v in self.signs.items()}
        sep = self.sign_mode[4:] if self.sign_mode.startswith("sep:") else ""
        return sep.join(back.get(ch, "?") for ch in word)


def splitter(mode):
    """A function word -> list of signs, for the sign mode."""
    if mode == "chars":
        return list
    if mode.startswith("sep:"):
        sep = mode[4:]
        return lambda w: [s for s in w.split(sep) if s]
    if mode.startswith("list:"):
        signs = [s.strip() for s in Path(mode[5:]).read_text(encoding="utf-8").splitlines() if s.strip()]
        pattern = re.compile("|".join(re.escape(s) for s in sorted(signs, key=len, reverse=True)) + "|.", re.S)
        return pattern.findall
    raise ValueError("signs must be chars, sep:<c> or list:<file>")


def parse_file(path, lines_per_page=None):
    """The raw file -> list of (page name, labels dict, list of (kind, words, starts_paragraph))."""
    pages, current, para_next = [], None, True
    for raw in Path(path).read_text(encoding="utf-8-sig").splitlines():
        text = raw.strip()
        if text.startswith("##"):
            continue
        if text.startswith("#page") or not text:
            if current is not None and current[2]:
                pages.append(current)
                current = None
            if text.startswith("#page"):
                bits = text.split()[1:]
                name = bits[0] if bits and "=" not in bits[0] else f"p{len(pages) + 1}"
                labels = dict(b.split("=", 1) for b in bits if "=" in b)
                current = (name, labels, [])
            para_next = True
            continue
        if text == "#para":
            para_next = True
            continue
        if current is None:
            current = (f"p{len(pages) + 1}", {}, [])
        kind = "P0"
        if text.startswith("@label "):
            kind, text = "L0", text[7:]
        words = text.split()
        if words:
            current[2].append((kind, words, para_next and kind == "P0"))
            if kind == "P0":
                para_next = False
    if current is not None and current[2]:
        pages.append(current)
    if lines_per_page and len(pages) == 1:
        name, labels, rows = pages[0]
        pages = [(f"p{i // lines_per_page + 1}", dict(labels), rows[i:i + lines_per_page])
                 for i in range(0, len(rows), lines_per_page)]
    return pages


def build(parsed, mode="chars", source=""):
    split = splitter(mode)
    out = Pages()
    out.signs, out.source, out.sign_mode = {}, str(source), mode
    for name, labels, rows in parsed:
        group = labels.get("leaf") or labels.get("sheet") or name
        page = Page(name, group, labels.get("quire", ""), labels.get("sheet", ""), labels.get("section", ""),
                    labels.get("style", labels.get("language", "")), labels.get("scribe", labels.get("hand", "")))
        page.labels = labels
        for n, (kind, words, starts) in enumerate(rows, 1):
            coded = []
            for w in words:
                signs = split(w) or [w]
                for s in signs:
                    if s not in out.signs:
                        out.signs[s] = chr(CODE0 + len(out.signs))
                coded.append("".join(out.signs[s] for s in signs))
            line = Line(name, str(n), kind, coded, ["."] * (len(coded) - 1), page.section, page.language, page.hand,
                        starts_paragraph=starts)
            line.raw_words = words
            page.lines.append(line)
        if n_rows := len(page.lines):
            # the last paragraph line before a new paragraph ends one
            for i in range(n_rows - 1):
                page.lines[i].ends_paragraph = page.lines[i + 1].starts_paragraph
            page.lines[-1].ends_paragraph = True
        out.append(page)
    return out


def split_path(path):
    return SPLIT_DIR / (Path(path).stem + ".split.json")


def set_aside(path, share=0.2, seed=1, lines_per_page=None, force=False):
    """Choose the held-back part, by page group, before anything is looked at. Uses names only, never words."""
    target = split_path(path)
    if target.exists() and not force:
        raise SystemExit(f"{target} already exists. The held-back part must not be chosen again.")
    parsed = parse_file(path, lines_per_page)
    groups = []
    for name, labels, _ in parsed:
        g = labels.get("leaf") or labels.get("sheet") or name
        if g not in groups:
            groups.append(g)
    if len(groups) < 5:
        raise SystemExit(f"Only {len(groups)} page groups. Add page breaks or use --lines-per-page "
                         "so that a part can be held back.")
    rng = random.Random(seed)
    held = set(rng.sample(groups, max(1, round(len(groups) * share))))
    rest = [g for g in groups if g not in held]
    explore = set(rng.sample(rest, len(rest) // 2))
    plan = {"source": str(Path(path).name), "seed": seed, "share": share, "lines_per_page": lines_per_page,
            "unit": "page group (leaf= or sheet= label, else page)",
            "made": datetime.date.today().isoformat(),
            "heldback": [g for g in groups if g in held],
            "explore": [g for g in rest if g in explore],
            "check": [g for g in rest if g not in explore]}
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(plan, indent=1), encoding="utf-8", newline="\n")
    return plan


def load(path, which="open", reason=None, signs="chars", lines_per_page=None, split_file=None):
    """Pages of the text. which: "open" (default), "explore", "check", "heldback", or "all" (no split needed,
    for texts that are only controls). "check", "heldback" and "all" on a text with a split need a reason."""
    target = Path(split_file) if split_file else split_path(path)
    plan = json.loads(target.read_text(encoding="utf-8")) if target.exists() else None
    if plan and lines_per_page is None:
        lines_per_page = plan.get("lines_per_page")
    pages = build(parse_file(path, lines_per_page), signs, path)
    if which == "all" and plan is None:
        return pages
    if plan is None:
        raise SystemExit(f"No held-back part chosen yet. Run: python -I src/any_loader.py setaside {path}")
    if which in ("check", "heldback", "all"):
        if not reason or len(reason) < 15:
            raise PermissionError(f"'{which}' needs a written reason (what was written down before looking).")
        ACCESS_LOG.parent.mkdir(exist_ok=True)
        with ACCESS_LOG.open("a", encoding="utf-8", newline="\n") as log:
            log.write(f"{datetime.datetime.now().isoformat(timespec='seconds')}\t{Path(path).name}\t{which}\t{reason}\n")
    keep = {"open": set(plan["explore"]) | set(plan["check"]), "explore": set(plan["explore"]),
            "check": set(plan["check"]), "heldback": set(plan["heldback"])}.get(which)
    if which != "all":
        if keep is None:
            raise ValueError("which must be open, explore, check, heldback or all")
        kept = Pages(p for p in pages if p.leaf in keep)
        kept.signs, kept.source, kept.sign_mode = pages.signs, pages.source, pages.sign_mode
        return kept
    return pages


def describe(pages):
    words = [w for p in pages for l in p.lines for w in l.words]
    lines = [l for p in pages for l in p.lines]
    return {"pages": len(pages), "lines": len(lines), "words": len(words), "different words": len(set(words)),
            "signs": len({ch for w in words for ch in w}),
            "label lines": sum(l.kind[0] == "L" for l in lines),
            "paragraph starts": sum(l.starts_paragraph for l in lines),
            "page labels seen": sorted({k for p in pages for k in getattr(p, "labels", {})})}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("action", choices=["setaside", "describe"])
    ap.add_argument("file")
    ap.add_argument("--share", type=float, default=0.2)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--lines-per-page", type=int)
    ap.add_argument("--signs", default="chars")
    a = ap.parse_args()
    if a.action == "setaside":
        plan = set_aside(a.file, a.share, a.seed, a.lines_per_page)
        print(json.dumps({k: (len(v) if isinstance(v, list) else v) for k, v in plan.items()}, indent=1))
        print(f"written: {split_path(a.file)}")
    else:
        print(json.dumps(describe(load(a.file, "open", signs=a.signs, lines_per_page=a.lines_per_page)), indent=1))


if __name__ == "__main__":
    main()
