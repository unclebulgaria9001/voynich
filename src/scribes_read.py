"""SCRIBES: read real medieval transcriptions into paragraphs -> lines -> words.

    python -I src/scribes_read.py counts                 # per scribe: paragraphs, lines, words per line (no endings)
    python -I src/scribes_read.py counts --fake DIR      # the same on the made-up files in DIR

What each reader returns (read_source(name) / read_all()):
    {scribe_name: [paragraph, ...]}
    paragraph = [line, ...]                      in reading order
    line      = {"words": [str, ...], "px": float or None}   px = the line's ink width in pixels, if known

Rules shared by every reader:
- A paragraph is kept only if its START and its END were both seen: it begins at a paragraph-start signal and
  ends just before the next one (or before a heading). Text before the first start signal on a run of pages, and
  the paragraph still open at the end of a run, are thrown away. A run of pages is broken wherever the next page
  in the files is not the next page of the manuscript.
- Paragraph-start signals are listed per source in SOURCES below. Line length is NEVER used to decide where a
  paragraph ends (that would decide the answer in advance).
- Headings (rubrics, formula titles), running titles, margin notes, page numbers, catchwords, lines written
  between the lines, and drop-capital letters standing alone are not text lines of a paragraph.
- A word is a space-separated token holding at least one letter, digit or abbreviation sign (a paraph sign or a
  lone punctuation mark is not a word). Spacing is the transcriber's record of the scribe's spacing.
- Duplicate files of the same page (a second, normalised copy of the transcription) are skipped.

Downloads are untrusted: run only with python -I. Paths come from the command line or from the fixed folder
data/outside/scribes/ inside the repository. Nothing downloaded is executed.
"""
import re
import statistics as st
import sys
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "outside" / "scribes"

NOT_WORD = set(".,:;·!?/\\()[]{}-–—'\"|¶⁋❡§*=+<>«»‸")


# ---------------------------------------------------------------- small helpers

def words_of(text):
    out = []
    for t in (text or "").split():
        if any((c not in NOT_WORD) and not unicodedata.combining(c) and not c.isspace() for c in t):
            out.append(t)
    return out


def sign_len(word):
    """Width of a word in letters: combining marks (abbreviation strokes over a letter) do not count."""
    return sum(1 for c in word if not unicodedata.combining(c) and c not in "﻿​")


def page_key(path):
    """(run, number) for a page file. Pages are consecutive when run is equal and number differs by 1.
    Folio names like 236r / 236v count as 472 / 473."""
    stem = path.name.split(".")[0]
    m = re.search(r"(\d+)\s*([rv])?(?!.*\d)", stem)
    if not m:
        return (stem, 0)
    n = int(m.group(1))
    if m.group(2):
        n = 2 * n + (1 if m.group(2) == "v" else 0)
    return (stem[:m.start()], n)


def strip_ns(tag):
    return tag.split("}")[-1]


# ---------------------------------------------------------------- items -> paragraphs (shared by all readers)
# Each page is turned into a list of items in reading order:
#   ("text", line_dict, starts_here)   a text line; starts_here=True if a paragraph-start signal sits on it
#   ("head", None, False)               a heading: ends the paragraph before it; the next text line starts one

def assemble(pages):
    """pages: list of (key, items), already in manuscript order. Returns a list of paragraphs (lists of lines)."""
    paras, cur, known = [], [], False      # known: the current paragraph's start was seen
    prev_key = None
    for key, items in pages:
        if prev_key is None or not (key[0] == prev_key[0] and key[1] == prev_key[1] + 1):
            cur, known = [], False          # a gap in the pages: the open paragraph is lost
        prev_key = key
        pending_start = False
        for kind, line, starts in items:
            if kind == "head":
                if known and cur:
                    # a heading written on the same row as the paragraph's last line (a rubric filling the
                    # rest of that row): the paragraph is kept, and its last line is marked
                    if line and cur[-1].get("y") is not None and line.get("y") is not None:
                        h = line.get("h") or cur[-1].get("h") or 0
                        if h and abs(line["y"] - cur[-1]["y"]) < 0.5 * h:
                            cur[-1]["shared_row"] = True
                    paras.append(cur)
                cur, known, pending_start = [], False, True
                continue
            if starts or pending_start:
                if known and cur:
                    paras.append(cur)
                cur, known, pending_start = [line], True, False
            else:
                if known:
                    cur.append(line)
    return paras


# ---------------------------------------------------------------- ALTO (eScriptorium, SegmOnto labels)

def _alto_pages(files, cfg):
    pages = []
    for f in files:
        r = ET.parse(f).getroot()
        lab = {e.get("ID"): (e.get("LABEL") or "") for e in r.iter() if strip_ns(e.tag) == "OtherTag"}
        blocks = [b for b in r.iter() if strip_ns(b.tag) == "TextBlock"]
        drops = []
        for b in blocks:
            if lab.get(b.get("TAGREFS"), "").startswith("DropCapitalZone"):
                drops.append(tuple(float(b.get(k) or 0) for k in ("HPOS", "VPOS", "WIDTH", "HEIGHT")))
        items, heights = [], []
        for b in blocks:
            bl = lab.get(b.get("TAGREFS"), "")
            if not bl.startswith("MainZone"):
                continue
            for l in b:
                if strip_ns(l.tag) != "TextLine":
                    continue
                ll = lab.get(l.get("TAGREFS"), "DefaultLine") or "DefaultLine"
                text = " ".join((s.get("CONTENT") or "") for s in l if strip_ns(s.tag) == "String")
                x, y = float(l.get("HPOS") or 0), float(l.get("VPOS") or 0)
                w, h = float(l.get("WIDTH") or 0), float(l.get("HEIGHT") or 0)
                if ll.startswith("HeadingLine"):
                    items.append(["head", {"y": y, "h": h}, False])
                elif ll.startswith("DropCapitalLine") and len(words_of(text)) <= 1 and len(text.strip()) <= 2:
                    items.append(("drop", None, False))      # the initial letter standing alone
                elif ll.startswith("InterlinearLine"):
                    continue
                else:
                    wd = words_of(text)
                    if not wd:
                        continue
                    items.append(["text", {"words": wd, "px": w or None, "x": x, "y": y, "h": h}, False])
                    if h:
                        heights.append(h)
        lh = st.median(heights) if heights else 60.0
        # a drop capital zone starts the topmost main-zone line beside it (to its right, overlapping in height)
        for (dx, dy, dw, dh) in drops:
            cands = [it for it in items if it[0] == "text" and it[1]["x"] >= dx and
                     dy - 0.6 * lh <= it[1]["y"] <= dy + dh]
            if cands:
                min(cands, key=lambda it: it[1]["y"])[2] = True
        # a stand-alone drop-capital line starts the next text line
        out, flag = [], False
        for it in items:
            if it[0] == "drop":
                flag = True
                continue
            if it[0] == "text":
                out.append(("text", {k: it[1][k] for k in ("words", "px", "y", "h")}, bool(it[2] or flag)))
                flag = False
            else:
                out.append(tuple(it))
                flag = False
        pages.append((page_key(f), out))
    pages.sort(key=lambda p: p[0])
    return pages


def read_alto(folder, skip=("chocomufin", "normalized")):
    files = [f for f in Path(folder).rglob("*.xml") if not any(s in f.name for s in skip)]
    return assemble(_alto_pages(files, {}))


# ---------------------------------------------------------------- PAGE XML, region "formula" with header lines

def _custom_type(el):
    m = re.search(r"structure\s*\{type:([^;}]*)", el.get("custom") or "")
    return m.group(1).strip() if m else ""


def _page_line(l):
    u = l.find("{*}TextEquiv/{*}Unicode")
    text = (u.text or "") if u is not None else ""
    bl = l.find("{*}Baseline")
    pts = []
    src = bl if bl is not None else l.find("{*}Coords")
    if src is not None and src.get("points"):
        pts = [tuple(map(float, p.split(","))) for p in src.get("points").split()]
    px = (max(p[0] for p in pts) - min(p[0] for p in pts)) if pts else None
    return text, px


def read_page_formulary(folder):
    """PAGE XML where each copied document sits in a region typed 'formula' and opens with 'header line' lines
    (its title). Paragraph = the text lines after a header, up to the next header."""
    pages = []
    for f in Path(folder).rglob("*.xml"):
        r = ET.parse(f).getroot()
        items = []
        for reg in r.iter():
            if strip_ns(reg.tag) != "TextRegion" or _custom_type(reg) != "formula":
                continue
            for l in reg:
                if strip_ns(l.tag) != "TextLine":
                    continue
                t = _custom_type(l)
                text, px = _page_line(l)
                if t == "header line":
                    items.append(("head", None, False))
                elif t in ("text line", ""):
                    wd = words_of(text)
                    if wd:
                        items.append(("text", {"words": wd, "px": px}, False))
        pages.append((page_key(f), items))
    pages.sort(key=lambda p: p[0])
    return assemble(pages)


# ---------------------------------------------------------------- TEI with <lb/> and <p> / <ab> / <head>

def read_tei(path):
    """TEI where the manuscript's line ends are <lb/> and paragraphs are <p> or <ab>. Each <p>/<ab> is one
    paragraph; its lines are the stretches between <lb/>. <head> is a heading. <note>, <fw>, <add place=margin>
    and <del> text are left out. Used for the made-up check files (and any TEI source added later)."""
    root = ET.parse(path).getroot()
    paras = []

    def text_of(el, acc):
        tag = strip_ns(el.tag)
        if tag in ("note", "fw", "del", "head", "figure", "desc"):
            if el.tail:
                acc.append(el.tail)
            return
        if tag == "lb":
            acc.append("\n")
        if el.text:
            acc.append(el.text)
        for c in el:
            text_of(c, acc)
        if el.tail and el is not None:
            acc.append(el.tail)

    for el in root.iter():
        if strip_ns(el.tag) in ("p", "ab"):
            acc = []
            if el.text:
                acc.append(el.text)
            for c in el:
                text_of(c, acc)
            raw = "".join(acc).split("\n")
            lines = [{"words": words_of(x), "px": None} for x in raw]
            lines = [l for l in lines if l["words"]]
            if lines:
                paras.append(lines)
    return paras


# ---------------------------------------------------------------- the sources

S = DATA
CAST = S / "castilian_regimiento" / "data_v2" / "corpus" / "in_domain"
SOURCES = {
    "wauchier_bnf_fr_412": {
        "read": lambda: read_alto(S / "cremma_bnf_fr_412-wauchier"),
        "signal": "drop capital (DropCapitalLine / DropCapitalZone) or rubric heading (HeadingLine)"},
    "regimiento_madrid_A": {
        "read": lambda: read_alto(CAST / "Mad_A" / "Hand_A"),
        "signal": "rubric heading (HeadingLine:rubric) or drop capital zone"},
    "regimiento_sevilla_Z": {
        "read": lambda: read_alto(CAST / "Sev_Z"),
        "signal": "rubric heading (HeadingLine:rubric) or drop capital zone"},
    "regimiento_salamanca_L": {
        "read": lambda: read_alto(CAST / "Sal_L"),
        "signal": "rubric heading (HeadingLine:rubric) or drop capital zone"},
    "regimiento_valencia_S_hand_C": {
        "read": lambda: read_alto(CAST / "Val_S" / "Hand_C"),
        "signal": "rubric heading (HeadingLine:rubric) or drop capital zone"},
    "regimiento_valencia_S_hand_D": {
        "read": lambda: read_alto(CAST / "Val_S" / "Hand_D"),
        "signal": "rubric heading (HeadingLine:rubric) or drop capital zone"},
    "sept_sages_bnf_fr_22549": {
        "read": lambda: read_alto(S / "cremma_bnf_fr_22549-septSages"),
        "signal": "drop capital (DropCapitalLine / DropCapitalZone)"},
    "examens_moraux_kbr_9232": {
        "read": lambda: read_alto(S / "cremma_kbr_9232-examensMoraux"),
        "signal": "heading (HeadingLine) or drop capital zone"},
    "formulary_munich_463": {
        "read": lambda: read_page_formulary(S / "enhg_diplomatic"),
        "signal": "formula title (header line) inside a region typed 'formula'"},
}


# Units that get a verdict. A scribe with 60 or more paragraphs of 3+ lines is its own unit; smaller scribes are
# pooled (each scribe's free pours are still made on its own paragraphs, then added up).
UNITS = {
    "Wauchier, Paris BnF fr. 412": ["wauchier_bnf_fr_412"],
    "Regimiento de los principes, five hands": ["regimiento_madrid_A", "regimiento_sevilla_Z",
                                                "regimiento_salamanca_L", "regimiento_valencia_S_hand_C",
                                                "regimiento_valencia_S_hand_D"],
    "Two smaller Old French prose books": ["sept_sages_bnf_fr_22549", "examens_moraux_kbr_9232"],
}
REPORT_ONLY = ["formulary_munich_463"]     # too few paragraphs and documents rather than running prose


def read_source(name):
    return SOURCES[name]["read"]()


def read_all():
    return {n: read_source(n) for n in SOURCES}


def read_fake(folder):
    """The made-up check files: fake_alto_*.xml (ALTO, SegmOnto labels), fake_tei_*.xml (TEI)."""
    folder = Path(folder)
    out = {}
    alto = sorted(folder.glob("fake_alto_*"))
    for d in alto:
        if d.is_dir():
            out[d.name] = read_alto(d)
    for f in sorted(folder.glob("fake_tei_*.xml")):
        out[f.stem] = read_tei(f)
    return out


# ---------------------------------------------------------------- counts only (never how a paragraph ends)

def counts(by_scribe):
    """Paragraph and line counts and typical line length, from NON-FINAL lines only."""
    rows = {}
    for name, paras in by_scribe.items():
        p3 = [p for p in paras if len(p) >= 3]
        nonfinal = [l for p in p3 for l in p[:-1]]
        rows[name] = {
            "paragraphs_all": len(paras),
            "paragraphs_3plus": len(p3),
            "lines_in_3plus": sum(len(p) for p in p3),
            "lines_per_paragraph_median": st.median([len(p) for p in p3]) if p3 else None,
            "words_per_nonfinal_line_median": st.median([len(l["words"]) for l in nonfinal]) if nonfinal else None,
            "letters_per_nonfinal_line_median":
                st.median([sum(sign_len(w) for w in l["words"]) + len(l["words"]) - 1 for l in nonfinal])
                if nonfinal else None,
            "nonfinal_lines_with_pixel_width": sum(1 for l in nonfinal if l["px"]),
        }
    return rows


if __name__ == "__main__":
    import json
    sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    if a and a[0] == "counts":
        data = read_fake(a[a.index("--fake") + 1]) if "--fake" in a else read_all()
        print(json.dumps(counts(data), indent=1, ensure_ascii=False))
