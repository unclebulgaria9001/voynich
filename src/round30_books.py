"""Round 30, far word pairs: the proof books. Every one is made up or an ordinary book. The manuscript's words are not read.

    python -I src/round30_books.py skribe_whole <folder of scribe.py>     # 20 books each, seeds 1 to 20, by the makers' own
    python -I src/round30_books.py skribe_odd   <folder of scribe.py>     # programs, with the steps of Round 29
    python -I src/round30_books.py markelov     <folder of voynich_scribe.py> <the typed copy in its data folder>
    python -I src/round30_books.py list             # fingerprints

From the manuscript: the page shape (data/outside/fakebooks/layout.json, taken through src/book.py as places only in Round 29)
cut to the open pages, and for the copiers the older plain list of word counts (results/returns/wordcounts.json). The programs
of skribe and markelov read the copy of the text that their makers packed with them, as in Round 29.
"""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import fakebooks_read as fr  # noqa: E402
import pairs_texts as pt  # noqa: E402
import returns_texts as rt  # noqa: E402
from loader import ROOT  # noqa: E402

OLD, NEW = fr.OUT, ROOT / "data/outside/fakebooks30"
SEEDS = 20


# ------------------------------------------------------------------------------------------------ the page shape
def shape():
    """The open pages with paragraph lines, in book order: name, folded sheet, words in each line."""
    held = set(json.loads((ROOT / "data/holdout.json").read_text(encoding="utf-8"))["leaves"])
    out, layout = [], fr.layout()
    quires = {q: i for i, q in enumerate(dict.fromkeys(p["quire"] for p in layout), 1)}
    for p in layout:
        lines = fr.paragraph_lines(p)
        if lines and p["leaf"] not in held:
            out.append({"page": p["name"], "sheet": f"q{quires[p['quire']]:02d}s{p['bifolio']}", "language": p["language"],
                        "section": p["section"], "line_lengths": [l["count"] for l in lines]})
    return out                             # a sheet's number starts again in each gathering, so the gathering is needed too


def cut_book(folder, maker, seed, pages):
    """A made-up book on disk, cut to the open pages: (pages, sheets). Pages it does not write are left out."""
    kept, words = {p["page"]: p for p in pages}, {}
    lines = {(p["name"], l["number"]) for p in fr.layout() for l in fr.paragraph_lines(p)}
    for row in (folder / maker / f"seed_{seed}.tsv").read_text(encoding="utf-8").splitlines():
        page, number, text = row.split("\t")
        if page in kept and (page, number) in lines:
            words.setdefault(page, []).extend(text.split(" "))
    names = [p["page"] for p in pages if p["page"] in words]
    return [words[n] for n in names], [kept[n]["sheet"] for n in names]


# ------------------------------------------------------------------------------------------------ books with a message
def stretch(name, need, start):
    """`need` words of a book from the share `start` of the room it has; the whole book if it is shorter."""
    w = rt.book_words(name)
    at = int(start * max(0, len(w) - need))
    return w[at:at + need]


def pour(words, pages):
    """Onto the pages in order; pages past the end of a short book are left out."""
    out, at = [], 0
    for p in pages:
        n = sum(p["line_lengths"])
        if at + n > len(words):
            break
        out.append(list(words[at:at + n]))
        at += n
    return out


def sheet_by_sheet(words, pages):
    """The text runs on through both leaves of a folded sheet before the next sheet, as if written before folding."""
    order = {s: i for i, s in enumerate(dict.fromkeys(p["sheet"] for p in pages))}
    todo = sorted(range(len(pages)), key=lambda i: (order[pages[i]["sheet"]], i))
    out = [None] * len(pages)
    for i, ws in zip(todo, pour(words, [pages[i] for i in todo]), strict=True):
        out[i] = ws
    return out


def made_word(rng):
    """A made-up word in the general shape of the manuscript's words: a few fronts, middles and ends."""
    return (rng.choice(["", "", "o", "qo", "d", "s", "y"]) + rng.choice(["k", "t", "p", "ch", "sh", "l", "r", "ckh", "cth"])
            + rng.choice(["", "e", "ee", "o", "a", "eo", "d", "ch"]) + rng.choice(["", "k", "d", "l", "r", "t"])
            + rng.choice(["y", "dy", "aiin", "ain", "ol", "or", "al", "ar", "am", "s", "o"]))


def codes(vocab, each, rng):
    used, book = set(), {}
    for w in vocab:
        got = []
        while len(got) < each:
            c = made_word(rng)
            while c in used:
                c += rng.choice(["y", "o", "l", "r", "d", "s"])
            used.add(c)
            got.append(c)
        book[w] = got
    return book


def word_code(pages, seed, each):
    """A code book: each word has one code (each=1) or three, picked at random at 5:3:2 each time."""
    rng = random.Random(seed)
    book = codes(list(dict.fromkeys(w for p in pages for w in p)), each, rng)
    return [[book[w][0] if each == 1 else rng.choices(book[w], (5, 3, 2))[0] for w in p] for p in pages]


def shorthand(pages, seed, free):
    """Fixed: the first two letters and the last. Free: each time at random that, the first three letters, or the word
    without its inner vowels."""
    rng, vowels = random.Random(seed), set("aeiouyàèéìòùáíóúâêîôûäöüαεηιουωάέήίόύώ")

    def forms(w):
        return [w if len(w) < 4 else w[:2] + w[-1], w[:3], w[0] + "".join(c for c in w[1:-1] if c not in vowels) + w[-1:]
                if len(w) > 1 else w]
    return [[rng.choice(forms(w)) if free else forms(w)[0] for w in p] for p in pages]


def naibbe_like(words, pages, seed, new_tables=False):
    """Our own build after the published description of the Naibbe cipher (Greshko 2025), with made-up tables: spaces are
    dropped, the letters are cut at random into ones and twos (half and half), and each piece becomes one word from one of
    6 tables picked by cards at 5:2:2:2:1:1. A pair's word is a front for its first letter and a back for its second. new_tables: fresh tables for each
    folded sheet."""
    rng = random.Random(seed)
    text = "".join(words)
    letters = sorted(set(text))

    def fresh():
        tables = []
        for _ in range(6):
            c = codes(letters, 1, rng)
            front = {a: rng.choice(["", "o", "qo", "d", "s", "y"]) + rng.choice(["k", "t", "ch", "sh", "ckh", "p"])
                     + rng.choice(["", "e", "o"]) for a in letters}
            back = {a: rng.choice(["", "ee", "e", "d", "a"]) + rng.choice(["dy", "aiin", "ain", "ol", "or", "al", "ar", "y", "s"])
                    for a in letters}
            tables.append((c, front, back))
        return tables
    out, at, of_sheet, shared = [], 0, {}, fresh()
    for p in pages:
        tables = of_sheet.setdefault(p["sheet"], fresh()) if new_tables else shared
        for _ in range(sum(p["line_lengths"])):
            if at >= len(text) - 1:
                break
            c, front, back = rng.choices(tables, (5, 2, 2, 2, 1, 1))[0]
            if rng.random() < 0.5:
                out.append(c[text[at]][0])
                at += 1
            else:
                out.append(front[text[at]] + back[text[at + 1]])
                at += 2
    return pour(out, pages)


# ------------------------------------------------------------------------------------------------ books without one
def shuffled_words(words, seed):
    words = list(words)
    random.Random(seed).shuffle(words)
    return words


_SETTING = {}


def copier(pages, seed, run=0.0):
    """The fixed copy-and-change maker of the first proof; `run` is how often it starts copying 2 to 4 words in a row from
    300 words back or more (each kept 3 times in 4, else changed by one sign)."""
    if not _SETTING:
        _SETTING.update(json.loads((ROOT / "results/pairs/copier_match.json").read_text(encoding="utf-8"))["all"]["setting"])
    return pt.copier(pages, seed, key="all", run=run, frm="far", **_SETTING)


def plant_runs(pages, seed, rate):
    """Lay far-copied runs over a finished book, by the same rule: 2 to 4 words from 300 words back or more, over the words
    that stood there. Returns the pages and the share of words that were laid over."""
    rng = random.Random(seed)
    flat, at, laid = [w for p in pages for w in p], 300, 0
    while at < len(flat):
        if rng.random() < rate:
            n = min(rng.choice((2, 2, 3, 4)), len(flat) - at)
            if at - 300 - n > 0:
                start = rng.randrange(0, at - 300 - n)
                for k in range(n):
                    if rng.random() < 0.75:
                        flat[at + k] = flat[start + k]
                laid += n
                at += n
                continue
        at += 1
    out, i = [], 0
    for p in pages:
        out.append(flat[i:i + len(p)])
        i += len(p)
    return out, laid / len(flat)


def pet_phrases(pages, seed, rate, phrases=100):
    """The fixed copier, whose writer also has 100 favourite two-word phrases and uses one at this rate."""
    rng = random.Random(1000 + seed)
    lex = pt.lexicon("all")
    pets = [(lex.draw(rng), lex.draw(rng)) for _ in range(phrases)]
    out = [list(p) for p in copier(pages, seed)]
    for p in out:
        for i in range(len(p) - 1):
            if rng.random() < rate:
                p[i:i + 2] = rng.choice(pets)
    return out


def fitting_writer(pages, seed, choices, whole=False):
    """No message, no copying: each word is picked from `choices` words drawn by how common they are, as the one that fits best
    after the word before. What fits is a made-up table: the last two letters of one word against the first two of the next. The
    first shuffle holds one letter on each side, so it does not hold this habit; the harder one does. whole=True: the table is for
    whole words, which neither holds."""
    rng, like = random.Random(seed), {}
    lex = pt.lexicon("all")
    out, before = [], "  "
    for p in pages:
        page = []
        for _ in range(sum(p["line_lengths"])):
            got = [lex.draw(rng) for _ in range(choices)]
            page.append(max(got, key=lambda w: like.setdefault((before, w) if whole else (before[-2:], w[:2]), rng.gauss(0, 1))))
            before = page[-1]
        out.append(page)
    return out


def taught_linemaker(pages, seed):
    """Our line maker, version 2, with its tables learned from a skribe book (so no page of the manuscript is read)."""
    import line_make2 as lm
    setting = json.loads((ROOT / "results/line2_fit_B.json").read_text(encoding="utf-8"))["best"]["setting"]
    out = {}
    fr.OUT = NEW
    source = fr.load_book("skribe_whole", seed)
    for lang in "AB":
        todo = [p for p in pages if p["language"] == lang]
        table = lm.learn([p for p in source if p.language == lang and any(l.kind[0] == "P" and l.words for l in p.lines)])
        made = lm.make(setting, table, [[(i == 0, n) for i, n in enumerate(p["line_lengths"])] for p in todo], seed=300 + seed)
        for p, lines in zip(todo, made, strict=True):
            out[p["page"]] = [w for l in lines for w in l]
    kept = [p for p in pages if p["page"] in out]
    return [out[p["page"]] for p in kept], [p["sheet"] for p in kept]


# ------------------------------------------------------------------------------------------------ more outside books
def make_outside(what, program, copy=None):
    fr.OUT = NEW
    if what == "markelov":
        fr.make_markelov(program, copy, SEEDS)
    else:
        fr.make_skribe(program, SEEDS, what == "skribe_odd")


def make_list():
    old = json.loads((OLD / "list.json").read_text(encoding="utf-8"))["books"]
    books = {f"{p.parent.name}/{p.name}": fr.sha(p) for p in sorted(NEW.glob("*/seed_*.tsv"))}
    same = [b for b in books if b in old]
    print(len(books), "books;", sum(books[b] == old[b] for b in same), "of", len(same), "are the same as in Round 29")
    (NEW / "list.json").write_text(json.dumps({"what": "SHA-256 fingerprints of the extra made-up books of Round 30",
                                               "books": books}, indent=1), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    make_list() if sys.argv[1] == "list" else make_outside(*sys.argv[1:])
