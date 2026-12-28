"""Build model/texts.csv: every comparison text we hold (languages, books, word lists, made-up ciphers).

    python -I src/model_texts.py

Reads file names, sizes and the credits in SOURCES.md. Reads no manuscript text: data/transliteration, data/words
and data/outside/karolrybak_voynichese are never opened, only listed as "manuscript, through the loader only".
"""
import csv
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GROUPS = [("compare", "book or text in a known language", "what real writing looks like"),
          ("shelf2", "book, part used to train a language model", "what real writing looks like"),
          ("shelf3", "book, part used to train a language model", "what real writing looks like"),
          ("controls", "made-up cipher or shuffled book, answer known", "proving a tool before the manuscript"),
          ("timm_schinner", "text with no message, made by a published program", "what no message looks like"),
          ("benchmark", "made-up test text, answer known", "marking the whole workflow blind"),
          ("benchmark2", "made-up test text, answer known", "marking the whole workflow blind"),
          ("benchmark3", "made-up test text, answer known", "marking the whole workflow blind"),
          ("copiale", "real cipher, solved by others", "proving a tool on a real cipher"),
          ("herbal", "printed herbal, 1633", "proving the picture-and-text tests"),
          ("lists_raw", "word list", "what lists look like"),
          ("wheels", "lists of month, zodiac and number names", "the wheel-label test"),
          ("music", "Gregorian chant", "the music test"),
          ("outside/scribes", "real medieval manuscripts, typed line by line", "how real scribes end paragraphs")]


def main():
    src = (Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "SOURCES.md").read_text(encoding="utf-8").split("\n")
    rows = []
    for folder, kind, use in GROUPS:
        base = ROOT / "data" / folder
        if not base.exists():
            continue
        if folder in ("music", "outside/scribes", "benchmark", "benchmark2", "benchmark3", "copiale"):
            items = [p for p in sorted(base.iterdir()) if p.is_dir() or p.suffix == ".txt"]
        else:
            items = [p for p in sorted(base.rglob("*")) if p.is_file() and p.suffix in (".txt", ".json", ".csv")
                     and p.name != "README.json"]
        for p in items:
            fs = [p] if p.is_file() else [q for q in p.rglob("*") if q.is_file()]
            size = sum(q.stat().st_size for q in fs)
            m = re.match(r"([a-z]+)_(\d{3,4}s?)?_?(.*?)(?:\.|$)", p.name) if folder in ("compare", "controls", "shelf2") else None
            credit = next((l for l in src if p.name.replace(".train", "") in l), "")
            link = (re.search(r"https?://[^\s|)>]+", credit) or [""])[0]
            rows.append([f"text-{len(rows)+1:03d}", p.relative_to(ROOT).as_posix(), kind, m[1] if m else "",
                         (m[2] or "") if m else "", use, len(fs), size,
                         hashlib.sha256(p.read_bytes()).hexdigest()[:12] if p.is_file() else "",
                         link, "named in SOURCES.md" if credit else "not named by file in SOURCES.md"])
    out = ROOT / "model" / "texts.csv"
    with out.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["text_id", "path", "kind", "language", "year", "used_for", "files", "bytes", "fingerprint", "link", "credit"])
        w.writerows(rows)
    c = [r for r in rows if r[1].startswith("data/compare") and ".train" not in r[1]]
    print(len(rows), "rows;", len(c), "books and texts in", len({r[3] for r in c}), "languages; no credit by file:",
          sum(r[-1].startswith("not") for r in rows), "of which in data/compare:", [r[1] for r in c if r[-1].startswith("not")])


if __name__ == "__main__":
    main()
