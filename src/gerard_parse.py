"""Parse Gerard's Herball (1633, TCP text A01622) into chapter and page units for the Gerard proving ground.

Run:  cd C:/projects/voynich && python -I src/gerard_parse.py data/herbal/gerard1633/A01622.xml

SAFETY: the XML is a downloaded file and is read as data only. The script refuses a file with a DOCTYPE or an
entity declaration, so no entity (internal or external) can be expanded, and it uses the standard library's
xml.etree parser with no network access. It never executes anything from the download folder.

What it keeps, per chapter (<div type="chapter">):
  * the chapter's title (its <head>), kept apart and never used as running text;
  * every woodcut caption (<figure><head>), in order, with the printed page it sits on;
  * the running text: every text node inside the chapter that is NOT inside a figure, a <head>, a marginal <note> or a
    <gap> (an untyped word), split into stretches by printed page (<pb>).
End-of-line hyphens (<g ref="char:EOLhyphen"/>) join the two halves of a word; other special characters are dropped.

Output: data/herbal/gerard1633_parsed.json (outside the download folder) and results/gerard_parse.json (counts).
"""
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEI = "{http://www.tei-c.org/ns/1.0}"


def tag(el):
    t = el.tag
    return t.split("}", 1)[1] if isinstance(t, str) and "}" in t else t


def words_of(text):
    return re.findall(r"[^\W\d_]+", text.lower())


def flat(el):
    """All text of an element, joining end-of-line hyphens, dropping gaps."""
    out = []

    def rec(e):
        tg = tag(e)
        if tg == "gap":
            out.append(" ")
        elif tg == "g":
            if e.get("ref") != "char:EOLhyphen":
                out.append("")
        else:
            if e.text:
                out.append(e.text)
            for c in e:
                rec(c)
        if e.tail and e is not el:
            out.append(e.tail)
    rec(el)
    return "".join(out)


def main(path):
    raw = Path(path).read_bytes()
    if b"<!DOCTYPE" in raw or b"<!ENTITY" in raw:
        sys.exit("REFUSED: the file declares a DOCTYPE or an entity")
    root = ET.fromstring(raw)
    del raw
    pages = []            # printed pages in order: {"n": printed number or None, "facs": image id}
    chapters = []
    state = {"page": -1}

    def new_page(e):
        pages.append({"n": e.get("n"), "facs": e.get("facs")})
        state["page"] = len(pages) - 1

    def walk_outside(e, book):
        """Walk outside chapters: track page breaks and the current book number; hand chapters to walk_chapter."""
        tg = tag(e)
        if tg == "pb":
            new_page(e)
            return
        if tg == "div" and e.get("type") == "book":
            book = e.get("n")
        if tg == "div" and e.get("type") == "chapter":
            chapters.append(walk_chapter(e, book))
            return
        for c in e:
            walk_outside(c, book)

    def walk_chapter(ch, book):
        rec = {"book": book, "n": ch.get("n"), "title": "", "figures": [], "parts": []}
        buf = {"page": state["page"], "text": []}

        def flush():
            txt = re.sub(r"\s+", " ", "".join(buf["text"])).strip()
            if txt:
                rec["parts"].append([buf["page"], txt])
            buf["text"] = []
            buf["page"] = state["page"]

        BLOCK = ("p", "div", "head", "item", "l", "list", "lg", "note")
        title_el = ch.find(TEI + "head")

        def rec_el(e, skip):
            tg = tag(e)
            if tg == "pb":
                flush()
                new_page(e)
                buf["page"] = state["page"]
            elif tg == "figure":
                for h in e:
                    if tag(h) == "head":
                        cap = re.sub(r"\s+", " ", flat(h)).strip()
                        rec["figures"].append([state["page"], cap])
                for c in e:                      # page breaks inside a figure still count; its text does not
                    if tag(c) != "head":
                        rec_el(c, True)
            elif tg in ("g", "gap"):
                if not skip:
                    buf["text"].append(" " if tg == "gap" else "")
            else:
                if e is title_el:
                    rec["title"] = re.sub(r"\s+", " ", flat(e)).strip()
                skip_here = skip or tg in ("head", "note")
                if e.text and not skip_here:
                    buf["text"].append(e.text)
                for c in e:
                    rec_el(c, skip_here)
                if tg in BLOCK and not skip:
                    buf["text"].append(" ")
            if e.tail and not skip:
                buf["text"].append(e.tail)

        if ch.text:
            buf["text"].append(ch.text)
        for c in ch:
            rec_el(c, False)
        flush()
        return rec

    walk_outside(root, None)

    # counts
    nfig = sum(len(c["figures"]) for c in chapters)
    text_words = sum(len(words_of(t)) for c in chapters for _p, t in c["parts"])
    cap_words = sum(len(words_of(cap)) for c in chapters for _p, cap in c["figures"])
    page_fig = {}
    for c in chapters:
        for p, _cap in c["figures"]:
            page_fig[p] = page_fig.get(p, 0) + 1
    counts = {
        "chapters": len(chapters),
        "chapters with 1+ figures": sum(1 for c in chapters if c["figures"]),
        "chapters with 2+ figures": sum(1 for c in chapters if len(c["figures"]) >= 2),
        "chapters with 5+ figures": sum(1 for c in chapters if len(c["figures"]) >= 5),
        "figures (captioned woodcuts inside chapters)": nfig,
        "figures with an empty caption": sum(1 for c in chapters for _p, cap in c["figures"] if not words_of(cap)),
        "page breaks in the whole file": len(pages),
        "printed pages carrying chapter text or figures": len({p for c in chapters for p, _t in c["parts"]}
                                                              | set(page_fig)),
        "printed pages with 1+ figures": len(page_fig),
        "printed pages with 2+ figures": sum(1 for v in page_fig.values() if v >= 2),
        "running-text words in chapters": text_words,
        "caption words": cap_words,
        "books (parts of the Herball)": sorted({c["book"] for c in chapters if c["book"]}),
    }
    out = {"source": "Gerard, The herball or Generall historie of plantes (London, 1633), TCP text A01622, CC0",
           "url": "https://github.com/textcreationpartnership/A01622",
           "made_by": "src/gerard_parse.py", "pages": pages, "chapters": chapters}
    dst = ROOT / "data" / "herbal" / "gerard1633_parsed.json"
    dst.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (ROOT / "results" / "gerard_parse.json").write_text(json.dumps(counts, indent=1), encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps(counts, indent=1))
    c0 = chapters[0]
    print(c0["title"], c0["figures"], [(p, t[:200]) for p, t in c0["parts"][:3]])


if __name__ == "__main__":
    main(sys.argv[1])
