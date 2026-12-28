"""Build the first layer of the model: small tables of sheets, leaves, pages, photographs, lines and blocks.

    python -I src/model_build.py

No table holds a word or letter of the manuscript. The typed copy is reached only through book.py, in "places" mode,
and each build is one logged whole-book read of kind "build". What each column means is in model/TABLES.md.
Building again from the same inputs gives the same bytes: the build number and time change only when something else did.
"""
import csv
import io
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import book  # noqa: E402
import runlog  # noqa: E402
from runlog import ROOT, fingerprint  # noqa: E402

COPY = "ZL3b"
WHY = "first layer of the model: places only, no words"
SHEETS = ROOT / "data/structure/bifolios.tsv"
HOLDOUT = ROOT / "data/holdout.json"
RESERVE = ROOT / "results/heldback_reserve.json"        # leaf names only: the four kept shut in the first held-back run
IMAGES = ROOT / "data/images"
RELEASED = "2026-12-27"            # the two frozen held-back runs (logs/heldback_access.log)
RELEASED_RESERVE = "2026-12-28"    # the first whole-book read after them (same log)
INK_MARK = 0.98                    # ink.tsv is only made if at least this share of the map's words match

YES = r"yes|no"
PAGE = r"f\d+[rv]\d?|fRos"
LEAF = r"f\d+"
LINE = rf"(?:{PAGE})\.\d+"
WORD = rf"{LINE}\.w\d+(?:-\d+)?"
SHEET = r"q\d\ds\d"
BOX = r"\d+,\d+,\d+,\d+"
KIND = r"P[01bcrt]|L[0acfnpstxz]|C[ac]|R[io]"
BLOCKS = ("paragraph", "unmarked lines", "ring", "spoke", "label", "title", "outside note")
LABEL = r"(?:Front cover|Inside front cover|Back flyleaf (?:recto|verso-inside back cover)|Head|Tail|Fore-edge|Spine|" \
        r"Back cover|\d+[rv](?: \(part\))?(?: (?:and )?\d+[rv](?: \(part\))?)?(?: \((?:part of 85-86 )?foldout\))?)"
SURE = ("as published", "less sure: centre of the quire is lost", "less sure: fold-out panels", "less sure: one large multi-panel sheet")
SHOWN = ("one page a side", "every panel of the side", "not known which panel", "no typed page")
STATES = ("open from the start", "held back, then opened", "held back as reserve, then opened")
SECTIONS = ("herbal", "astronomical", "cosmological", "zodiac", "balneological", "pharmaceutical", "stars", "text only")


def one_of(*words):
    return "|".join(re.escape(w) for w in words)


# The written list of tables and columns, each with the only cells it may hold. Anything else stops the build.
TABLES = {
    "sheets": {"sheet": SHEET, "second_code": r"[A-T]\d|", "quire": r"\d+", "sheet_in_quire": r"\d", "leaves": f"{LEAF};{LEAF}",
               "foldout": YES, "how_sure": one_of(*SURE), "source": "voynich\\.nu"},
    "leaves": {"leaf": LEAF, "sheet": SHEET, "partner_leaf": LEAF, "position_in_quire": r"\d+",
               "present_or_missing": "present|missing", "foldout": YES, "loader_leaf": rf"{LEAF}|f85-86|",
               "release_state": one_of(*STATES) + "|", "release_date": r"\d{4}-\d\d-\d\d|"},
    "pages": {"page": PAGE, "leaf": rf"{LEAF}(?:;{LEAF})?", "loader_leaf": rf"{LEAF}|f85-86", "side": "r|v|v;r",
              "panel_no": r"\d|", "bound_order": r"\d+", "section_zl": one_of(*SECTIONS) + "|", "style_zl": "A|B|", "scribe_zl": "[1-5]|",
              "scribe_mixed": YES, "in_default_load": YES},
    "photos": {"photo": r"image-\d{3}", "library_number": r"\d+", "library_label": LABEL, "fingerprint": r"[0-9a-f]{64}|",
               "width": r"\d+|", "height": r"\d+|", "pages_shown": rf"(?:(?:{PAGE})(?:;(?:{PAGE}))*)?",
               "how_known": one_of(*SHOWN)},
    "lines": {"line": LINE, "page": PAGE, "raw_tag": rf"{LINE},[@+*=&~/!](?:{KIND})", "kind": KIND, "row_mark": r"[@+*=&~/!]",
              "shares_row_with": rf"(?:{LINE})?", "block": rf"(?:{PAGE})\.B\d+", "order_in_block": r"\d+",
              "text_line_no": r"\d+|", "pieces": r"\d+", "words_if_joined": r"\d+", "drawing_breaks": r"\d+",
              "drawing_breaks_uneven": r"\d+", "is_ring": YES, "hand_kind": "main|outside", "in_default_load": YES},
    "blocks": {"block": rf"(?:{PAGE})\.B\d+", "page": PAGE, "kind": one_of(*BLOCKS), "first_line": LINE, "last_line": LINE,
               "last_ordinary_line": rf"(?:{LINE})?", "last_line_kind": KIND, "lines": r"\d+", "is_last_on_page": YES + "|",
               "start_is_typists_choice": YES, "marks_source": "typist's paragraph marks|no marks: lines in a row|one typed line"},
    "scribe_spans": {"page": PAGE, "from_word": WORD, "to_word": WORD, "scribe": "[1-5]", "source": "ZL3b scribe tags"},
    "ink": {"word": rf"(?:{WORD})?", "map_word_id": WORD, "match": "same|differs|none", "trust": one_of(*book.TRUST),
            "photo": r"image-\d{3}|", "map_image": r"f[\w+.-]+", "box": rf"(?:{BOX})?", "ink_box": rf"(?:{BOX})?",
            "map_holdout": YES},
}
KEYS = {"sheets": "sheet", "leaves": "leaf", "pages": "page", "photos": "photo", "lines": "line", "blocks": "block",
        "ink": "map_word_id"}      # names in these columns must be unique, and may never go away


def yes(x):
    return "yes" if x else "no"


def render(name, rows):
    """The table as text. Stops at a column or a cell that is not on the written list."""
    allowed = {c: re.compile(p) for c, p in TABLES[name].items()}
    out = ["\t".join(allowed)]
    for row in rows:
        if list(row) != list(allowed):
            raise ValueError(f"{name}: columns {list(row)} are not the written list")
        for column, cell in row.items():
            if not allowed[column].fullmatch(str(cell)):
                raise ValueError(f"{name}.{column}: a cell is not of the allowed form (row {len(out)})")
        out.append("\t".join(map(str, row.values())))
    if name in KEYS:
        names = [row[KEYS[name]] for row in rows]
        if len(set(names)) != len(names):
            raise ValueError(f"{name}: a name is used twice")
    return "\n".join(out) + "\n"


def table(path):
    with io.open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


# ------------------------------------------------------------------ the object

def folios(page):
    """Library leaves and sides of a page. The rosettes page is the back of f85 and the front of f86."""
    if page == "fRos":
        return ["f85", "f86"], "v;r", ""
    leaf, side, panel = re.fullmatch(r"(f\d+)([rv])(\d?)", page).groups()
    return [leaf], side, panel


def make_leaves(pages):
    held = set(json.loads(HOLDOUT.read_text(encoding="utf-8"))["leaves"])
    reserve = set(json.loads(RESERVE.read_text(encoding="utf-8"))["reserve leaves"])
    loaders = {leaf: p.leaf for p in pages for leaf in folios(p.name)[0]}
    rows = []
    for r in table(SHEETS):
        leaf, there = r["folio"], r["status"] != "missing"
        state, date = ("", "") if not there else (STATES[2], RELEASED_RESERVE) if leaf in reserve else \
            (STATES[1], RELEASED) if leaf in held else (STATES[0], "")
        rows.append({"leaf": leaf, "sheet": r["bifolio"], "partner_leaf": r["conjugate"],
                     "position_in_quire": r["position_in_quire"], "present_or_missing": "present" if there else "missing",
                     "foldout": r["foldout"], "loader_leaf": loaders.get(leaf, ""), "release_state": state,
                     "release_date": date})
    return rows


def make_sheets(pages):
    codes = {}
    for p in pages:
        for leaf in folios(p.name)[0]:
            codes.setdefault(leaf, set()).add(p.quire + p.bifolio)
    sheets = {}
    for r in table(SHEETS):
        s = sheets.setdefault(r["bifolio"], {"rows": [], "codes": set()})
        s["rows"].append(r)
        s["codes"] |= codes.get(r["folio"], set())
    out = []
    for name, s in sheets.items():
        if len(s["codes"]) > 1:
            raise ValueError(f"{name}: the typed copy gives it two codes")
        quire = s["rows"][0]["quire"]
        lost = name in ("q08s3", "q08s4", "q08s5")
        out.append({"sheet": name, "second_code": "".join(s["codes"]), "quire": quire,
                    "sheet_in_quire": s["rows"][0]["sheet_in_quire"], "leaves": ";".join(r["folio"] for r in s["rows"]),
                    "foldout": yes(any(r["foldout"] == "yes" for r in s["rows"])),
                    "how_sure": SURE[1] if lost else SURE[2] if quire == "19" else SURE[3] if quire == "14" else SURE[0],
                    "source": "voynich.nu"})
    return out


def make_pages(pages):
    rows = []
    for n, p in enumerate(pages, 1):
        leaves, side, panel = folios(p.name)
        scribes = {h for l in p.lines for h in l.hands if h}
        rows.append({"page": p.name, "leaf": ";".join(leaves), "loader_leaf": p.leaf, "side": side, "panel_no": panel,
                     "bound_order": n, "section_zl": p.section, "style_zl": p.language, "scribe_zl": p.hand,
                     "scribe_mixed": yes(len(scribes) > 1), "in_default_load": yes(p.name in p.default)})
    return rows


def make_photos(pages):
    index = json.loads((IMAGES / "index.json").read_text(encoding="utf-8"))
    photos = {int(p["file"][:3]): p for p in index["pages"]}
    skipped = index["skipped (held back)"]
    gaps = sorted(set(range(max(photos) + 1)) - set(photos))
    if len(gaps) != len(skipped):
        raise ValueError("the photographs left out do not fit the gaps in the library's numbers")
    photos.update({n: {"label": label} for n, label in zip(gaps, skipped)})
    sides, count = {}, {}
    for p in pages:
        if p.name != "fRos":
            sides.setdefault(p.name.rstrip("0123456789") if p.name[-1].isdigit() else p.name, []).append(p.name)
    for p in photos.values():
        for side in re.findall(r"\d+[rv]", p["label"]):
            count[side] = count.get(side, 0) + 1
    rows = []
    for n, p in sorted(photos.items()):
        label = p["label"].strip("[]")
        shown, unsure = [], False
        if label == "85v and 86r (foldout)":
            shown, how = ["fRos"], SHOWN[1]
        else:
            found = re.findall(r"(\d+[rv])( \(part\))?", label)
            for side, part in found:
                here = sides.get("f" + side, [])
                if len(here) > 1 and (part or count[side] > 1):
                    unsure = True
                else:
                    shown += here
            how = SHOWN[2] if unsure else SHOWN[3] if not shown else \
                SHOWN[1] if any(folios(x)[2] for x in shown) else SHOWN[0]
        file = IMAGES / p["file"] if "file" in p else None
        rows.append({"photo": f"image-{n:03d}", "library_number": n, "library_label": label,
                     "fingerprint": fingerprint(file) if file else "", "width": p.get("width", ""),
                     "height": p.get("height", ""), "pages_shown": ";".join(shown), "how_known": how})
    return rows


# ------------------------------------------------------------------ the writing

def make_lines_and_blocks(pages, joined):
    """pages: places with unsure spaces split; joined: {line name: words when they are joined}."""
    lines, blocks = [], []
    for p in pages:
        block, open_, mine, last, text_no = None, False, [], None, 0
        for l in p.lines:
            ordinary, group = l.kind[0] == "P", l.kind[0]
            if l.kind == "Lx":
                kind, marks = "outside note", "one typed line"
            elif not ordinary:
                kind, marks = {"C": "ring", "R": "spoke", "L": "label"}[group], "one typed line"
            elif l.starts_paragraph or open_:
                kind, marks = "paragraph", "typist's paragraph marks"
            elif l.kind == "Pt":
                kind, marks = "title", "one typed line"
            else:
                kind, marks = "unmarked lines", "no marks: lines in a row"
            carries_on = (kind == "paragraph" and not l.starts_paragraph) or \
                         (kind == "unmarked lines" and last is not None and last["kind"] == kind)
            if carries_on:
                b = block if kind == "paragraph" else last
            else:
                b = {"name": f"{p.name}.B{l.number}", "kind": kind, "marks": marks, "lines": []}
                mine.append(b)
            if kind == "paragraph":
                block, open_ = b, not l.ends_paragraph
            b["lines"].append(l)
            last = b
            before = p.lines[p.lines.index(l) - 1] if l is not p.lines[0] else None
            next_to = before and int(before.number) == int(l.number) - 1 and l.row_mark in "=&~"
            if ordinary and not (next_to and before.kind[0] == "P"):
                text_no += 1
            lines.append({"line": l.name, "page": p.name, "raw_tag": l.tag, "kind": l.kind, "row_mark": l.row_mark,
                          "shares_row_with": before.name if next_to else "", "block": b["name"],
                          "order_in_block": len(b["lines"]), "text_line_no": text_no if ordinary else "",
                          "pieces": l.count, "words_if_joined": joined[l.name],
                          "drawing_breaks": sum(m != "" for m in l.marks), "drawing_breaks_uneven": l.marks.count("~"),
                          "is_ring": yes(group == "C"), "hand_kind": "outside" if l.kind == "Lx" else "main",
                          "in_default_load": yes(l.name in p.default)})
        if open_:
            raise ValueError(f"{p.name}: a paragraph is still open at the end of the page")
        paragraphs = [b for b in mine if b["kind"] == "paragraph"]
        for b in mine:
            plain = [l for l in b["lines"] if l.kind == "P0"]
            blocks.append({"block": b["name"], "page": p.name, "kind": b["kind"], "first_line": b["lines"][0].name,
                           "last_line": b["lines"][-1].name, "last_ordinary_line": plain[-1].name if plain else "",
                           "last_line_kind": b["lines"][-1].kind, "lines": len(b["lines"]),
                           "is_last_on_page": yes(b is paragraphs[-1]) if b["kind"] == "paragraph" else "",
                           "start_is_typists_choice": yes(b["kind"] == "ring"), "marks_source": b["marks"]})
    return lines, blocks


def make_spans(pages):
    """Runs of words by one scribe, only for pages where the scribe changes."""
    rows = []
    for p in pages:
        words = [(f"{l.name}.w{n}", h) for l in p.lines for n, h in enumerate(l.hands, 1)]
        if len({h for _, h in words if h}) < 2:
            continue
        for i, (word, hand) in enumerate(words):
            if i and hand == words[i - 1][1]:
                rows[-1]["to_word"] = word
            else:
                rows.append({"page": p.name, "from_word": word, "to_word": word, "scribe": hand, "source": "ZL3b scribe tags"})
    return rows


def make_ink(photos):
    places = book.ink(purpose="build", why=WHY, pages="all", copy=COPY, line_kinds="all", loose_text=True, trust="all")
    share = sum(p.match == "same" for p in places) / len(places)
    if share < INK_MARK:
        raise ValueError(f"only {share:.3f} of the outside map's words match: ink.tsv not made")
    whole = {}                 # only photographs of one whole side can be tied to the map's image name for sure
    for r in photos:
        if re.fullmatch(r"\d+[rv]", r["library_label"]):
            whole.setdefault("f" + r["library_label"], []).append(r["photo"])
    rows = [{"word": p.word, "map_word_id": p.map_word_id, "match": p.match, "trust": p.trust,
             "photo": whole[p.map_image][0] if len(whole.get(p.map_image, [])) == 1 else "", "map_image": p.map_image,
             "box": ",".join(map(str, p.box)), "ink_box": ",".join(map(str, p.ink_box)), "map_holdout": p.map_holdout}
            for p in places]
    by_trust = {t: {m: sum(p.trust == t and p.match == m for p in places) for m in ("same", "differs", "none")}
                for t in book.TRUST}
    return rows, by_trust


# ------------------------------------------------------------------ putting it together

def build(out):
    """Make every table in the folder `out` and return the manifest."""
    def ask(**how):
        return book.read(purpose="build", why=WHY, pages="all", copy=COPY, line_kinds="all", give="places", **how)
    pages = ask(loose_text=True, spaces="split")
    joined = {l.name: l.count for p in ask(loose_text=True, spaces="join") for l in p.lines}
    default = ask(loose_text=False, spaces="split")
    names = {p.name for p in default} | {l.name for p in default for l in p.lines}
    for p in pages:
        p.default = names
    photos = make_photos(pages)
    lines, blocks = make_lines_and_blocks(pages, joined)
    ink, by_trust = make_ink(photos)
    rows = {"sheets": make_sheets(pages), "leaves": make_leaves(pages), "pages": make_pages(pages), "photos": photos,
            "lines": lines, "blocks": blocks, "scribe_spans": make_spans(pages), "ink": ink}
    texts = {name: render(name, r) for name, r in rows.items()}
    out.mkdir(parents=True, exist_ok=True)
    for name, key in KEYS.items():         # a name, once given, may not go away
        if (out / f"{name}.tsv").exists():
            gone = {r[key] for r in table(out / f"{name}.tsv")} - {r[key] for r in rows[name]}
            if gone:
                raise ValueError(f"{name}: names from the last build are gone: {sorted(gone)[:5]}")
    for name, text in texts.items():
        (out / f"{name}.tsv").write_text(text, encoding="utf-8", newline="\n")
    manifest = {
        "build": None, "made": None,
        "inputs": {"typed copy": book.source(COPY), "outside word-position map": book.ink_source(),
                   **{name: {"name": path.relative_to(ROOT).as_posix(), "fingerprint": fingerprint(path)} for name, path in (
                       ("sheet table", SHEETS), ("held-back list", HOLDOUT), ("reserve leaves", RESERVE),
                       ("photograph list", IMAGES / "index.json"))}},
        "code": {f"src/{n}.py": fingerprint(ROOT / f"src/{n}.py") for n in ("model_build", "book", "loader")},
        "tables": {name: {"rows": len(rows[name]), "fingerprint": fingerprint(out / f"{name}.tsv")} for name in rows},
        "ink_match_by_trust": by_trust}
    path = out / "manifest.json"
    old = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"build": 0}
    same = {**old, "build": None, "made": None} == manifest
    manifest["build"] = old["build"] if same else old["build"] + 1
    manifest["made"] = old["made"] if same else runlog.now().isoformat(timespec="seconds")
    path.write_text(json.dumps(manifest, indent=1) + "\n", encoding="utf-8", newline="\n")
    return manifest


def main():
    with runlog.start(kind="build", reason=WHY, seed=None) as run:
        manifest = build(ROOT / "model")
        for name in TABLES:
            run.result(f"model/{name}.tsv")
        run.result("model/manifest.json")
        run.counted_tests = run.reported_figures = 0
        print(f"build {manifest['build']}:", {n: t["rows"] for n, t in manifest["tables"].items()})


if __name__ == "__main__":
    main()
