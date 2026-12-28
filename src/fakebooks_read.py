"""Round 29, step 1: make other people's made-up books, and our two known books, in the shape our frozen code takes.

    cd C:/projects/voynich
    python -I src/fakebooks_read.py layout                      # the empty page shape: no word of the manuscript
    python -I src/fakebooks_read.py linemaker2 --seeds 5
    python -I src/fakebooks_read.py latin
    python -I src/fakebooks_read.py skribe_whole --program data/outside/skribe/x/scribe --seeds 5
    python -I src/fakebooks_read.py skribe_odd   --program data/outside/skribe/x/scribe --seeds 5
    python -I src/fakebooks_read.py markelov --program <folder of voynich_scribe.py> --copy <the typed copy in its data folder>
    python -I src/fakebooks_read.py naibbe   --program <its data folder>/naibbe.txt
    python -I src/fakebooks_read.py list                        # fingerprints of all books -> list.json

This program makes books. It measures nothing and prints no word of any book.

Where the real text goes in. The layout comes through src/book.py as places only. Our line maker learns its tables from
the first half of the open pages, read through src/book.py. The programs of skribe and markelov read the copy of the
real text that their own makers packed with them; it goes into the program and nowhere else. Every finished outside book is
compared with that input line by line, and the share of equal lines is written down (a count, no words).

A book is one text file: a line for each line of writing: page, line number, words. Page facts (leaf, section, Currier
language, scribe) and paragraph marks come from layout.json. The 4 leaves still kept sealed are left out of every book.

Safety: their code runs in this program with the network switched off, writes no files into their folder, and is started
from our folder. scipy is not installed; skribe asks for it only for its own scoring, which we do not run, so an empty
stand-in is given.

Makers and licences: skribe, Quim Quadrada, https://github.com/quimqu/voynich-scribe (MIT); markelov, Andrey Markelov,
https://doi.org/10.5281/zenodo.25258611 (MIT); naibbe, the cipher of Michael A. Greshko,
https://github.com/greshko/naibbe-cipher, its published text as packed by markelov.
"""
import argparse
import hashlib
import importlib
import json
import os
import random
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
from loader import ROOT, Line, Page, RARE  # noqa: E402

OUT = ROOT / "data/outside/fakebooks"
LAYOUT = OUT / "layout.json"
RESERVE = ROOT / "results/heldback_reserve.json"
KNOWN = ("linemaker2", "latin")
OUTSIDE = ("skribe_whole", "skribe_odd", "markelov", "naibbe")


# ------------------------------------------------------------------------------------------------ books on disk
def layout():
    return json.loads(LAYOUT.read_text(encoding="utf-8"))["pages"]


def paragraph_lines(page):
    return [l for l in page["lines"] if l["kind"][0] == "P" and l["count"]]


def save_book(maker, seed, words_of):
    """words_of: {(page, line number): [words]}"""
    folder = OUT / maker
    folder.mkdir(parents=True, exist_ok=True)
    rows = []
    for p in layout():
        for l in p["lines"]:
            ws = words_of.get((p["name"], l["number"]))
            if ws:
                assert all(w and not re.search(r"\s", w) for w in ws)
                rows.append(f"{p['name']}\t{l['number']}\t{' '.join(ws)}")
    path = folder / f"seed_{seed}.tsv"
    path.write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")
    print(maker, seed, len(rows), "lines", sum(r.count(" ") + 1 for r in rows), "words", flush=True)


def book_path(maker, seed):
    return OUT / maker / f"seed_{seed}.tsv"


def as_pages(words_of):
    """{(page, line number): [words]} -> loader.Page objects, only pages and lines that hold words."""
    out = []
    for p in layout():
        page = Page(p["name"], p["leaf"], p["quire"], p["bifolio"], p["section"], p["language"], p["hand"], [])
        for l in p["lines"]:
            ws = words_of.get((p["name"], l["number"]))
            if ws:
                page.lines.append(Line(p["name"], l["number"], l["kind"], list(ws), ["."] * (len(ws) - 1), p["section"],
                                       p["language"], l["hands"][0] if l["hands"] else p["hand"], l["starts"], l["ends"],
                                       list(l["hands"])))
        if page.lines:
            out.append(page)
    return out


def load_book(maker, seed):
    words = {}
    for row in book_path(maker, seed).read_text(encoding="utf-8").splitlines():
        page, number, text = row.split("\t")
        words[(page, number)] = text.split(" ")
    return as_pages(words)


def split(pages):
    """(the pages of the 21 leaves of the held-back runs, all other pages of the same made-up book)."""
    fresh = set(json.loads(RESERVE.read_text(encoding="utf-8"))["opened leaves"])
    return [p for p in pages if p.leaf in fresh], [p for p in pages if p.leaf not in fresh]


# ------------------------------------------------------------------------------------------------ makers
def make_layout():
    import book
    import runlog
    with runlog.start(kind="build", seed=None, reason="Round 29: the empty page shape for made-up books, no words") as run:
        why = "Round 29: the empty page shape for made-up books, no words"
        got = book.read(purpose="build", why=why, pages="all", copy="ZL3b", line_kinds="all", loose_text=False,
                        spaces="split", give="places")
        sealed = set(json.loads(RESERVE.read_text(encoding="utf-8"))["reserve leaves"])
        pages = [{"name": p.name, "leaf": p.leaf, "quire": p.quire, "bifolio": p.bifolio, "section": p.section,
                  "language": p.language, "hand": p.hand,
                  "lines": [{"number": l.number, "kind": l.kind, "count": l.count, "starts": l.starts_paragraph,
                             "ends": l.ends_paragraph, "hands": sorted(set(l.hands))} for l in p.lines]}
                 for p in got if p.leaf not in sealed]
        OUT.mkdir(parents=True, exist_ok=True)
        LAYOUT.write_text(json.dumps({"what": "The page shape of the typed copy ZL3b: names, line kinds, word counts and "
                                      "paragraph marks. No words. The 4 sealed leaves are left out.",
                                      "pages": pages}), encoding="utf-8", newline="\n")
        run.result(LAYOUT)
    print(len(pages), "pages")


def half_pages():
    """The first half of the open pages (data/tie_split.json), the half our line maker was fitted on."""
    import book
    keep = set(json.loads((ROOT / "data/tie_split.json").read_text(encoding="utf-8"))["explore"])
    got = book.read(purpose="exploration", why="Round 29: tables for our own line maker, version 2", pages="open", copy="ZL3b",
                    line_kinds="all", loose_text=False, spaces="split", give="words")
    return [p for p in got if p.leaf in keep]


def make_linemaker2(seeds):
    import line_make2 as lm
    import runlog
    setting = json.loads((ROOT / "results/line2_fit_B.json").read_text(encoding="utf-8"))["best"]["setting"]
    with runlog.start(kind="exploration", seed=290000, reason="Round 29: tables for our own line maker, version 2") as run:
        pages = half_pages()
        tables = {lang: lm.learn([p for p in pages if p.language == lang
                                  and any(l.kind[0] == "P" and l.words for l in p.lines)]) for lang in "AB"}
        for s in range(1, seeds + 1):
            words = {}
            for lang in "AB":
                todo = [(p["name"], paragraph_lines(p)) for p in layout() if p["language"] == lang and paragraph_lines(p)]
                made = lm.make(setting, tables[lang], [[(l["starts"], l["count"]) for l in ls] for _, ls in todo],
                               seed=290000 + 10 * s + (lang == "B"))
                for (name, ls), lines in zip(todo, made, strict=True):
                    words.update({(name, l["number"]): ws for l, ws in zip(ls, lines, strict=True)})
            save_book("linemaker2", s, words)
            run.result(book_path("linemaker2", s))


def pour(stream):
    """THE PLAIN RULE: pour a running text into the real paragraph lines, page after page, by word count."""
    it, words = iter(stream), {}
    for p in layout():
        for l in paragraph_lines(p):
            words[(p["name"], l["number"])] = [next(it) for _ in range(l["count"])]
    return words


def make_latin():
    save_book("latin", 1, pour((ROOT / "data/compare/latin_1484_travel.txt").read_text(encoding="utf-8").split()))


def make_naibbe(path, seeds):
    """One published text, so the 5 books are 5 starting places in it (each runs round to the start). Not independent."""
    text = [w for l in Path(path).read_text(encoding="utf-8").splitlines() if not l.startswith("#") for w in l.split()]
    assert all(re.fullmatch(r"[a-z]+", w) for w in text), "not a plain list of words"
    for s in range(1, seeds + 1):
        cut = (s - 1) * len(text) // seeds
        around = text[cut:] + text[:cut]
        save_book("naibbe", s, pour(around + around))


def no_network():
    import socket

    def refuse(*a, **k):
        raise PermissionError("no network for outside code")
    socket.socket = socket.create_connection = socket.getaddrinfo = refuse


def equal_lines(book, real):
    """Share of the book's lines that are word for word the line at the same place in the program's own input."""
    return round(sum(real.get(k) == ws for k, ws in book.items()) / len(book), 4)


def note_equal(maker, seed, share):
    path = OUT / "equal_lines.json"
    d = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    d[f"{maker}/{seed}"] = share
    path.write_text(json.dumps(dict(sorted(d.items())), indent=1), encoding="utf-8", newline="\n")


def make_skribe(program, seeds, odd):
    import types
    if odd:
        os.environ["SCRIBE_TRAIN"] = "odd"
    else:
        os.environ.pop("SCRIBE_TRAIN", None)
    os.environ.pop("SCRIBE_CORPUS", None)
    no_network()
    stats = types.ModuleType("scipy.stats")
    stats.spearmanr = lambda *a, **k: (_ for _ in ()).throw(RuntimeError("scipy is not here"))
    sys.modules["scipy"], sys.modules["scipy.stats"] = types.ModuleType("scipy"), stats
    sys.path.insert(0, str(Path(program).resolve()))
    their = importlib.import_module("scribe")
    maker = "skribe_odd" if odd else "skribe_whole"
    lines = [l for l in their.L_ALL if not odd or their.folio_num(l["page"]) % 2 == 0]
    sealed = set(json.loads(RESERVE.read_text(encoding="utf-8"))["reserve leaves"])
    ours = {(p["name"], l["number"]) for p in layout() for l in p["lines"]}

    def key(l):
        return l["page"], l["locus"].split(".")[1].split(",")[0]
    lost = [key(l)[0] for l in lines if key(l) not in ours]
    assert all(re.match(r"f\d+", n).group() in sealed or n == "f116v" for n in lost), sorted(set(lost))
    for s in range(1, seeds + 1):
        made = their.Escriba().write(seed=s, layout=lines)
        assert len(made) == len(lines)
        words = {key(l): m["ws"] for l, m in zip(lines, made) if key(l) in ours}
        save_book(maker, s, words)
        note_equal(maker, s, equal_lines(words, {key(l): l["ws"] for l in lines}))


def make_markelov(program, copy, seeds):
    no_network()
    sys.path.insert(0, str(Path(program).resolve()))
    their = importlib.import_module("voynich_scribe")
    T = their.Transcription
    raw = T.load(copy)
    lines = T.format(raw)
    numbers, header = [], None                         # their lines carry no line number: find it the same way they read
    for r in raw:
        if re.match(r"<(f\w+)>\s*<!(.*)>", r):
            header = r
        elif header and T.format([header, r]):
            numbers.append(re.match(r"<f\w+\.(\w+),", r).group(1))
    assert len(numbers) == len(lines)
    for l, n in zip(lines, numbers):
        l["number"] = n
    bifolia = T.select_bifolia(lines, language="A", scribe="1", section="H")
    named = {}
    for l in lines:
        if any(l["words"]):
            named.setdefault(l["page"], []).append(l["number"])
    params = their.Scribe.load_params(next((Path(program) / "data").glob("ZL3b*.params.json")))
    exemplar, todo = T.words_of(bifolia[:1]), bifolia[1:]
    ours = {(p["name"], l["number"]) for p in layout() for l in p["lines"]}

    def spell(w):
        return RARE.sub(lambda m: chr(0xE000 + int(m.group(1))), "".join(w).replace("{", "").replace("}", ""))

    def by_place(b):
        out = {}
        for bif in b:
            for page in bif["pages"]:
                for n, (_, ws) in zip(named[page["name"]], page["lines"], strict=True):
                    if (page["name"], n) in ours:
                        out[(page["name"], n)] = [spell(w) for w in ws]
        return out
    real = by_place(todo)
    for s in range(1, seeds + 1):
        words = by_place(their.Scribe(exemplar, params, random.Random(s)).write(todo))
        save_book("markelov", s, words)
        note_equal("markelov", s, equal_lines(words, real))


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def make_list():
    books = {f"{p.parent.name}/{p.name}": sha(p) for p in sorted(OUT.glob("*/seed_*.tsv"))}
    out = {"what": "SHA-256 fingerprints of the page shape and of every made-up book of Round 29",
           "layout.json": sha(LAYOUT), "books": books}
    (OUT / "list.json").write_text(json.dumps(out, indent=1), encoding="utf-8", newline="\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["layout", "list", *KNOWN, *OUTSIDE])
    ap.add_argument("--program")
    ap.add_argument("--copy")
    ap.add_argument("--seeds", type=int, default=5)
    a = ap.parse_args()
    if a.what == "layout":
        make_layout()
    elif a.what == "list":
        make_list()
    elif a.what == "linemaker2":
        make_linemaker2(a.seeds)
    elif a.what == "latin":
        make_latin()
    elif a.what == "naibbe":
        make_naibbe(a.program, a.seeds)
    elif a.what == "markelov":
        make_markelov(a.program, a.copy, a.seeds)
    else:
        make_skribe(a.program, a.seeds, a.what == "skribe_odd")
