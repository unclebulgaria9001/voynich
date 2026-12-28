"""The door: the one way for a script to get the text of the manuscript, or the places of its words on a photograph.

    import book, runlog
    with runlog.start(kind="exploration", reason="why I am looking", seed=None):
        pages = book.read(purpose="exploration", why="why I am looking", pages="open", copy="ZL3b",
                          line_kinds=["P0", "P1"], loose_text=False, spaces="split", give="words")

Nothing has a default: every caller must choose. Each call adds one line to logs/reads.log.

purpose     "test" (planned; needs its plan file and an open run for it), "exploration" (counted apart, never a finding),
            "lookup" (named rows that a plan lists; needs the plan file), "build", "card"
why         the plan file for a test or lookup; for the rest, a written reason
pages       "open", "heldback", "all", or a list of page names
copy        "ZL3b" (Zandbergen-Landini) or "IT2a" (Takahashi)
line_kinds  "all", or a list of kinds as in the typed copy: "P0", "Pt", "Cc" ... or "P*" for every P kind
loose_text  True keeps writing that is not the manuscript's own (kind Lx and page f116v), False leaves it out
spaces      "split" (an unsure space is a space) or "join" (it is not)
give        "words" (the loader's own pages) or "places" (the same shape with no word in it)

ink(...) gives the places of words on the photographs, from Ryan Allen's Voynich glyph map (CC BY 4.0,
ryanallen.com/voynich), without that map's own reading of the words.
"""
import csv
import hashlib
from dataclasses import dataclass, field

import loader
import runlog
from loader import IT, ROOT, ZL

LOG = ROOT / "logs/reads.log"
LOG_COLUMNS = ("time", "run", "script", "script_fingerprint", "plan_or_reason", "purpose", "pages_asked", "copy",
               "line_kinds", "loose_text", "spaces", "gives", "pages_returned")
COPIES = {"ZL3b": ZL, "IT2a": IT}
INK = ROOT.parent / "voynich-gaps/open/words.tsv"      # open leaves only; kept outside this repository
INK_FINGERPRINT = "665b893688e6feaa43169b1e58fe6a199008941a98429a7295910d9b5935a9b1"                            # the map is remade by its owner: refuse any other copy
TRUST = ("owner-traced", "owner-answered", "auto-placed", "auto-checked", "auto")


@dataclass
class PlaceLine:
    """A line without its words. No field here may ever hold typed text."""
    name: str            # f1r.12
    page: str
    number: str
    kind: str
    tag: str             # the raw tag, f1r.12,+P0
    row_mark: str        # @ + * = & ~ / ! (see model/TABLES.md)
    count: int           # words, under the reading of unsure spaces that was asked for
    gaps: list           # as in the loader
    marks: list          # "-" for <->, "~" for <~>, "" where no drawing breaks the text
    hands: list          # scribe, one per word
    other_readings: list  # one per word: True if the typist gave more than one reading
    starts_paragraph: bool
    ends_paragraph: bool


@dataclass
class PlacePage:
    name: str
    leaf: str
    quire: str
    bifolio: str
    section: str
    language: str
    hand: str
    lines: list = field(default_factory=list)


def _why(purpose, why):
    """Check the purpose and return the text for the log."""
    if purpose not in runlog.KINDS:
        raise ValueError(f"purpose must be one of {runlog.KINDS}")
    if purpose in ("test", "lookup"):
        path = runlog.relative(runlog._plan_path(why))
        run = runlog.current()
        if purpose == "test" and not (run and run.record["kind"] == "test" and run.record["plan"] == path):
            raise PermissionError("open a run for this plan first: runlog.start(kind='test', plan=...)")
        return path
    why = runlog.clean(why or "")
    if len(why) < 15:
        raise ValueError("give a written reason of 15 letters or more")
    return why


def _note(why, purpose, pages, copy, line_kinds, loose_text, spaces, gives, returned):
    run = runlog.current()
    name, print_ = runlog.script()
    asked = pages if isinstance(pages, str) else ",".join(pages)
    kinds = line_kinds if isinstance(line_kinds, str) else ",".join(line_kinds)
    row = (runlog.now().isoformat(timespec="seconds"), run.name if run else "no run", name, print_, why, purpose,
           asked, copy, kinds, "in" if loose_text else "out", spaces, gives, str(returned))
    LOG.parent.mkdir(exist_ok=True)
    new = not LOG.exists()
    with LOG.open("a", encoding="utf-8", newline="\n") as log:
        log.write(("\t".join(LOG_COLUMNS) + "\n" if new else "") + "\t".join(row) + "\n")


def _load(purpose, why, pages, copy, line_kinds, loose_text, spaces):
    if copy not in COPIES:
        raise ValueError(f"copy must be one of {tuple(COPIES)}")
    if type(loose_text) is not bool:
        raise ValueError("loose_text must be True or False")
    if spaces not in ("split", "join"):
        raise ValueError("spaces must be 'split' or 'join'")
    if line_kinds != "all" and (isinstance(line_kinds, str) or not line_kinds
                                or not all(len(k) == 2 for k in line_kinds)):
        raise ValueError("line_kinds must be 'all' or a list such as ['P0', 'P1'] or ['P*']")
    if not loose_text and "Lx" in line_kinds:
        raise ValueError("kind Lx is loose text: ask for loose_text=True")
    if isinstance(pages, str):
        if pages not in ("open", "heldback", "all"):
            raise ValueError("pages must be 'open', 'heldback', 'all' or a list of page names")
        which = pages
    else:
        pages = list(pages)
        if not pages:
            raise ValueError("the list of pages is empty")
        held = loader.held_back_leaves()
        which = "all" if any(loader.leaf_of(p) in held for p in pages) else "open"
    reason = None if which == "open" else f"book.py, {purpose}: {why}"
    got = loader.load(path=COPIES[copy], commas=spaces, which=which, reason=reason, extras=loose_text)
    if not isinstance(pages, str):
        lost = set(pages) - {p.name for p in got}
        if lost:
            raise ValueError(f"not in this copy, or left out as loose text: {sorted(lost)}")
        got = [p for p in got if p.name in pages]
    if line_kinds != "all":
        for p in got:
            p.lines = [l for l in p.lines if l.kind in line_kinds or l.kind[0] + "*" in line_kinds]
    return got


def read(*, purpose, why, pages, copy, line_kinds, loose_text, spaces, give):
    """See the top of this file. Returns a list of pages."""
    if give not in ("words", "places"):
        raise ValueError("give must be 'words' or 'places'")
    why = _why(purpose, why)
    got = _load(purpose, why, pages, copy, line_kinds, loose_text, spaces)
    _note(why, purpose, pages, copy, line_kinds, loose_text, spaces, give, len(got))
    if give == "words":
        return got
    return [PlacePage(p.name, p.leaf, p.quire, p.bifolio, p.section, p.language, p.hand,
                      [PlaceLine(f"{l.page}.{l.number}", l.page, l.number, l.kind, l.tag, l.row_mark, len(l.words),
                                 l.gaps, l.marks, l.hands, l.other_readings, l.starts_paragraph, l.ends_paragraph)
                       for l in p.lines])
            for p in got]


def source(copy):
    """Name, version and fingerprint of a typed copy, for a list of inputs. Reads no text."""
    return {"name": COPIES[copy].name, "version": copy, "fingerprint": runlog.fingerprint(COPIES[copy])}


@dataclass
class InkPlace:
    """Where one word of the outside map sits on a photograph. No field here may ever hold typed text."""
    word: str            # f1r.12.w3, the typed copy's smallest piece; f1r.12.w3-4 where the map joins pieces; "" if none
    map_word_id: str     # the map's own number for it
    match: str           # "same" (line, place and word agree), "differs" (the word does not), "none" (no such place)
    trust: str           # the map's own level, one of TRUST
    page: str
    map_image: str       # the map's name for the photograph
    box: tuple           # x0, y0, x1, y1 of the word's box; () if the map gives none
    ink_box: tuple       # x0, y0, x1, y1 of its traced ink
    map_holdout: str     # yes = kept out of the map maker's own training. Not our held-back pages


def _box(row, name):
    cells = [row[f"{name}_{c}"] for c in ("x0", "y0", "x1", "y1")]
    return tuple(int(float(c)) for c in cells) if all(cells) else ()


def ink(*, purpose, why, pages, copy, line_kinds, loose_text, trust):
    """Word places from the outside map, matched to the typed copy on line name, word place and the word itself.

    trust: "all" or a list from TRUST. The map numbers words with unsure spaces joined; names are given in pieces.
    """
    if trust != "all" and (isinstance(trust, str) or not trust or set(trust) - set(TRUST)):
        raise ValueError(f"trust must be 'all' or a list from {TRUST}")
    if copy != "ZL3b":
        raise ValueError("the map follows ZL3b only")
    why = _why(purpose, why)
    blob = INK.read_bytes()
    if hashlib.sha256(blob).hexdigest() != INK_FINGERPRINT:
        raise ValueError("the outside map is not the copy this project fixed")
    joined = _load(purpose, why, pages, copy, line_kinds, loose_text, "join")
    pieces = _load(purpose, why, pages, copy, line_kinds, loose_text, "split")
    place, lines, names = {}, set(), {p.name for p in joined}
    for a, b in zip(joined, pieces, strict=True):
        for l, s in zip(a.lines, b.lines, strict=True):
            line, at = f"{l.page}.{l.number}", 0
            lines.add(line)
            for n, word in enumerate(l.words, 1):
                first, text = at + 1, ""
                while text != word:
                    text += s.words[at]
                    at += 1
                    assert word.startswith(text), line
                place[line, n] = (word, f"{line}.w{first}" + (f"-{at}" if at > first else ""))
            assert at == len(s.words), line
    out = []
    for row in csv.DictReader(blob.decode("utf-8").splitlines(), delimiter="\t"):
        if row["page"] not in names or (trust != "all" and row["trust"] not in trust):
            continue
        if row["locus"] not in lines and (line_kinds != "all" or not loose_text):
            continue                       # a line of a kind that was not asked for
        word, name = place.get((row["locus"], int(row["word"])), (None, ""))
        theirs = loader.RARE.sub(lambda m: chr(0xE000 + int(m.group(1))), row["reading"].replace(" ", "").replace("+", ""))
        out.append(InkPlace(name, row["word_id"], "none" if word is None else "same" if word == theirs else "differs",
                            row["trust"], row["page"], row["image"], _box(row, "box"), _box(row, "ink"), row["held_out"]))
    _note(why, purpose, pages, copy, line_kinds, loose_text, "join",
          "ink places, trust " + (trust if isinstance(trust, str) else ",".join(trust)), len(names))
    return out


def ink_source():
    return {"name": "Voynich glyph map, words.tsv (open leaves only)", "version": "snapshot of 22 November 2026",
            "fingerprint": runlog.fingerprint(INK)}
