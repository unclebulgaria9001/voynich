"""Make a short card for each page, without words, and a list with one line per page.

    python -I src/cards.py

Made only from the tables in model/ (it never opens the book). A card says what the page is, where it sits, and what
kinds of writing it has. It never says how much text there is in a line, what any test found, or what a word or plant
may mean. Every card is at most 60 lines.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import runlog  # noqa: E402
from model_build import table  # noqa: E402
from runlog import ROOT  # noqa: E402

MODEL = ROOT / "model"
MOST = 60
LAST = {"P0": "ordinary", "P1": "ordinary text set in from the left", "Pt": "a title", "Pc": "centred",
        "Pr": "set to the right", "Pb": "free-floating"}
LABELS = {"L0": "not clearly by a drawing", "La": "by a part of a sky drawing", "Lc": "by a jar", "Lf": "by a plant part",
          "Ln": "by a bathing figure", "Lp": "by a large plant", "Ls": "by a star", "Lt": "by a tube or tub",
          "Lz": "by a zodiac part", "Cc": "runs clockwise", "Ca": "runs anti-clockwise", "Ri": "reads inwards", "Ro": "reads outwards"}
PLURAL = {"label": "labels", "ring": "rings", "spoke": "spokes", "paragraph": "paragraphs",
          "unmarked lines": "groups of unmarked lines", "title": "titles", "outside note": "outside notes"}


def number(name):
    return name.rsplit(".", 1)[1]


def one(b, lines):
    """The line of a card for one block."""
    if b["kind"] not in ("paragraph", "unmarked lines"):
        return f"  {b['block']}  {b['kind']}, {LABELS[b['last_line_kind']]}"
    first, last = number(b["first_line"]), number(b["last_line"])
    text = f"  {b['block']}  {b['kind']}, " + (f"line {first}" if first == last else f"lines {first} to {last}")
    if b["kind"] == "paragraph":
        text += f", last line {LAST[b['last_line_kind']]}"
        beside = lines[b["last_line"]]["shares_row_with"]
        if beside:
            text += f", on the same row as line {number(beside)}"
    return text


def writing(blocks, lines, room):
    """Blocks in order. Labels, rings and spokes of one kind in a row share a line; more is grouped if there is no room."""
    for together in (("label", "ring", "spoke"), tuple(PLURAL)):
        groups = []
        for b in blocks:
            alike = (b["kind"], b["last_line_kind"] if b["kind"] in ("label", "ring", "spoke") else "")
            if groups and b["kind"] in together and groups[-1][0] == alike:
                groups[-1][1].append(b)
            else:
                groups.append((alike, [b]))
        out = []
        for (kind, detail), g in groups:
            if len(g) == 1:
                out.append(one(g[0], lines))
            else:
                out.append(f"  {g[0]['block']} to {number(g[-1]['block'])}  {len(g)} {PLURAL[kind]}"
                           + (f", each {LABELS[detail]}" if detail else ""))
        if len(out) <= room:
            return out
    totals = {}
    for b in blocks:
        totals[b["kind"]] = totals.get(b["kind"], 0) + 1
    return ["  too many to list; in all: " + ", ".join(f"{n} {k if n == 1 else PLURAL[k]}" for k, n in totals.items())]


def faces(page, pages, leaves):
    if page["side"] not in ("r", "v") or page["panel_no"] or leaves[page["leaf"]]["foldout"] == "yes":
        return "faces: not worked out (fold-out)"
    there = [l for l in leaves if leaves[l]["present_or_missing"] == "present"]
    at = there.index(page["leaf"]) + (1 if page["side"] == "v" else -1)
    if not 0 <= at < len(there):
        return "faces: no other leaf"
    if leaves[there[at]]["foldout"] == "yes":
        return "faces: not worked out (fold-out next to it)"
    return f"faces {there[at]}{'r' if page['side'] == 'v' else 'v'}"


def card(page, t, build):
    name = page["page"]
    leaves, sheets, lines = t["leaves"], t["sheets"], t["lines"]
    mine = [b for b in t["blocks"].values() if b["page"] == name]
    out = [f"PAGE {name}      card without words, from build {build['build']:04d} of {build['made'][:10]}", "", "OBJECT"]
    for leaf in page["leaf"].split(";"):
        l = leaves[leaf]
        s = sheets[l["sheet"]]
        out.append(f"  leaf {leaf}, {'fold-out' if l['foldout'] == 'yes' else 'not a fold-out'}; leaf status: {l['release_state']}"
                   + (f", {l['release_date']}" if l["release_date"] else ""))
        out.append(f"  sheet {l['sheet']}" + (f" (also {s['second_code']})" if s["second_code"] else "")
                   + f"; the other leaf of this sheet is {l['partner_leaf']}"
                   + (" (missing)" if leaves[l["partner_leaf"]]["present_or_missing"] == "missing" else "")
                   + ("" if s["how_sure"] == "as published" else f"; {s['how_sure']}"))
    side = {"r": "front", "v": "back", "v;r": "back of the first leaf and front of the second"}[page["side"]]
    out.append(f"  {side}" + (f", panel {page['panel_no']} in the typed copy's page name" if page["panel_no"] else ""))
    if page["loader_leaf"] != page["leaf"]:
        out.append(f"  our loader calls this leaf {page['loader_leaf']} (folios 85 and 86 are one sheet)")
    out.append(f"  place in today's order: {page['bound_order']} of {len(t['pages'])} typed pages; {faces(page, t['pages'], leaves)}")
    shown = [p for p in t["photos"].values() if name in p["pages_shown"].split(";")]
    folio = name[1:].rstrip("0123456789") if page["panel_no"] else name[1:]
    maybe = [p for p in t["photos"].values() if p["how_known"].startswith("not known") and folio in p["library_label"]]
    for p in shown:
        out.append(f"  photograph: image {p['library_number']} (the library's order, first image = 0)"
                   + ("" if p["fingerprint"] else ", not in our folder"))
    if not shown:
        out.append("  photograph: image " + " or ".join(p["library_number"] for p in maybe) + "; which one shows this panel is not worked out")
    out += ["", "TAGS FROM THE MAIN TYPED COPY (other people's judgement)",
            f"  section: {page['section_zl'] or 'none given'}    writing style: {page['style_zl'] or 'none given'}    scribe: "
            + ("changes on this page, see scribe_spans.tsv" if page["scribe_mixed"] == "yes" else page["scribe_zl"] or "none given"),
            "", "PICTURES", "  no frozen list yet", "", "WRITING (kinds and places only)"]
    kept = [b for b in mine if lines[b["first_line"]]["in_default_load"] == "yes"]
    loose = [b for b in mine if b not in kept]
    tail = ["", "LEFT OUT OF THE DEFAULT LOAD"]
    if page["in_default_load"] == "no":
        tail.append("  the whole page: ask for loose text to get it")
    tail += [f"  {b['block']}  outside note, line {number(b['first_line'])}" for b in loose] or ["  nothing on this page"]
    out += writing(kept, lines, MOST - len(out) - len(tail)) or ["  none of the manuscript's own"]
    out += tail
    if len(out) > MOST:
        raise ValueError(f"{name}: the card is longer than {MOST} lines")
    return "\n".join(out) + "\n"


def index(t, build):
    out = ["# One line per page", "",
           f"Made from build {build['build']:04d} of {build['made'][:10]}. No word of the manuscript and no result of any test is in",
           "this list or on the cards. Section, style and scribe are the typed copy's tags, so other people's judgement.", "",
           "| Page | Sheet | Section | Style | Scribe | Writing | In the default load |", "|---|---|---|---|---|---|---|"]
    for name, p in t["pages"].items():
        count = {}
        for b in t["blocks"].values():
            if b["page"] == name:
                count[b["kind"]] = count.get(b["kind"], 0) + 1
        out.append(f"| [{name}]({name}.md) | {t['leaves'][p['leaf'].split(';')[0]]['sheet']} | {p['section_zl'] or 'none given'} | "
                   f"{p['style_zl'] or 'none given'} | {'changes' if p['scribe_mixed'] == 'yes' else p['scribe_zl'] or 'none given'} | "
                   + ", ".join(f"{n} {k if n == 1 else PLURAL[k]}" for k, n in count.items()) + f" | {p['in_default_load']} |")
    return "\n".join(out) + "\n"


def make(model, out):
    """Write the cards and the list into `out`; return the file names."""
    keys = {"sheets": "sheet", "leaves": "leaf", "pages": "page", "photos": "photo", "lines": "line", "blocks": "block"}
    t = {name: {r[key]: r for r in table(model / f"{name}.tsv")} for name, key in keys.items()}
    build = json.loads((model / "manifest.json").read_text(encoding="utf-8"))
    out.mkdir(parents=True, exist_ok=True)
    texts = {f"{name}.md": "```\n" + card(p, t, build) + "```\n" for name, p in t["pages"].items()}
    texts["INDEX.md"] = index(t, build)
    for name, text in texts.items():
        (out / name).write_text(text, encoding="utf-8", newline="\n")
    return list(texts)


def main():
    with runlog.start(kind="card", reason="page cards without words, from the model tables", seed=None) as run:
        names = make(MODEL, MODEL / "cards")
        run.result("model/cards/INDEX.md")
        run.counted_tests = run.reported_figures = 0
        print(len(names) - 1, "cards and one list")


if __name__ == "__main__":
    main()
