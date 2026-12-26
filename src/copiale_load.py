"""Intake of the Copiale cipher transcription into the project's generic loader format (any_loader.py).

    python -I src/copiale_load.py inventory <raw transcription>
    python -I src/copiale_load.py convert <raw transcription> <out file>      # e.g. data/copiale/copiale.txt
    python -I src/copiale_load.py setaside <out file>                          # 25% of pages held back, seed 2011

Reads ONLY the cipher transcription (data/copiale/raw/copiale-transcription.txt). Never the deciphered file.

The raw file (as published by the solvers): lines starting "##" are comments or page markers ("## PAGE 12");
text lines are separated by blank lines; every sign is one space-separated ASCII code ("lam", "x.", "three", ":").
There are NO word spaces in the transcription.

Conversion choices (written down before any test was run):
- "## PAGE n" starts a page "#page pNNN". Other "##" lines are dropped.
- Each text line becomes ONE loader "word": its signs joined by "|" (loaded with --signs sep:|). Word breaks are
  unknown, so, as the intake skill says, spaces are treated as unknown; the line is kept as the unit.
- Signs are kept exactly as transcribed, capitals included (capitals are distinct codes in the transcription).
- A sign containing "?" (unsure reading) is kept as one marked sign "?".
- Lines starting "#" (catch words at the page bottom, a repeat of the next page's first word) are dropped,
  because they duplicate text; any other sign containing "#" is dropped too.
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

SEP = "|"
SPLIT_SEED, SPLIT_SHARE = 2011, 0.25


def read_raw(path):
    """-> list of (page name, list of lines, each a list of sign codes)."""
    pages, cur = [], None
    for raw in Path(path).read_text(encoding="utf-8-sig").splitlines():
        t = raw.strip()
        if t.startswith("##"):
            body = t.lstrip("#").strip()
            if body.upper().startswith("PAGE"):
                num = body.split()[1] if len(body.split()) > 1 else str(len(pages) + 1)
                cur = (f"p{int(num):03d}" if num.isdigit() else f"p{num}", [])
                pages.append(cur)
            continue
        if not t:
            continue
        if cur is None:
            cur = ("p000", [])
            pages.append(cur)
        if t.startswith("#"):          # a catch-word line: repeats the next page's first word
            continue
        signs = []
        for s in t.split():
            if "#" in s:
                continue
            signs.append("?" if "?" in s else s)
        if signs:
            cur[1].append(signs)
    return [p for p in pages if p[1]]


def inventory(path):
    pages = read_raw(path)
    c = Counter(s for _, lines in pages for line in lines for s in line)
    return {"pages": len(pages), "lines": sum(len(l) for _, l in pages), "signs (tokens)": sum(c.values()),
            "different signs": len(c), "unsure": c.get("?", 0),
            "separator used in a sign": any(SEP in s for s in c), "all signs by count": c.most_common()}


def convert(path, out):
    pages = read_raw(path)
    rows = ["## Copiale cipher, converted by src/copiale_load.py from the solvers' transcription.",
            "## One line = one transcription line; signs joined by '|'; word breaks unknown."]
    for name, lines in pages:
        rows.append(f"#page {name}")
        rows.extend(SEP.join(line) for line in lines)
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
    return {"pages": len(pages), "lines": sum(len(l) for _, l in pages), "out": str(out)}


def main():
    act, path = sys.argv[1], sys.argv[2]
    if act == "inventory":
        r = inventory(path)
        print(json.dumps({k: v for k, v in r.items() if k != "all signs by count"}, indent=1))
        print(" ".join(f"{s}:{n}" for s, n in r["all signs by count"]))
    elif act == "convert":
        print(json.dumps(convert(path, sys.argv[3]), indent=1))
    elif act == "setaside":
        from any_loader import set_aside
        plan = set_aside(path, share=SPLIT_SHARE, seed=SPLIT_SEED)
        print(json.dumps({k: (len(v) if isinstance(v, list) else v) for k, v in plan.items()}, indent=1))


if __name__ == "__main__":
    main()
