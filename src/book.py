"""The door: the one way for a script to get the text of the manuscript, or the places of its words on a photograph.

    import book, runlog
    with runlog.start(kind="exploration", reason="why I am looking", seed=None):
        pages = book.read(purpose="exploration", why="why I am looking", pages="open", copy="ZL3b",
                          line_kinds=["P0", "P1"], loose_text=False, spaces="split", give="places")

Nothing has a default: every caller must choose. Each call adds a line to logs/reads.log. Every read needs an open
run of the same kind, started by a script that is a file in this repository.

purpose     "test"         planned; its run must be real=True and hold these same settings. A proof on made-up books
                           (real=False) gets nothing here
            "lookup"       named lines only: `pages` is a list of line names (f1r.12) that a published plan lists
            "exploration"  counted apart, never a finding. May read the whole book: the owner released every page on
                           28 December 2026. Each read is logged
            "build", "card"  places only; words go to src/model_build.py and src/cards.py alone
            "self-check"   tests/test_model.py alone
why         the plan file for a test or lookup; for the rest, a written reason
pages       "open", "heldback", "all", or a list of page names (line names for a lookup)
copy        "ZL3b" (Zandbergen-Landini) or "IT2a" (Takahashi)
line_kinds  "all", or a list of kinds as in the typed copy: "P0", "Pt", "Cc" ... or "P*" for every P kind
loose_text  True keeps writing that is not the manuscript's own (kind Lx and page f116v), False leaves it out
spaces      "split" (an unsure space is a space) or "join" (it is not)
give        "words" (the loader's own pages) or "places" (the same shape with no word in it; `count` is the number of
            words in the line under the `spaces` asked for, so ask twice to get both counts)

ink(...) gives the places of words on the photographs, from Ryan Allen's Voynich glyph map (CC BY 4.0,
ryanallen.com/voynich), without that map's own reading of the words.

Names that start with an underscore are the inside of the door. No script may use them (tests/test_one_door.py).
"""
import csv
import hashlib
import re
from dataclasses import dataclass, field

import loader as _loader
import runlog

COPIES = ("ZL3b", "IT2a")
TRUST = ("owner-traced", "owner-answered", "auto-placed", "auto-checked", "auto")
MAY_HAVE_WORDS = {"build": ("src/model_build.py", "src/cards.py"), "card": ("src/model_build.py", "src/cards.py"),
                  "self-check": ("tests/test_model.py",)}
# Typed words that are also plain English or a file ending: they may stand in a reason, a verdict or a table.
PLAIN = frozenset("in on of or to an as are for so do all key sheet far old fold pair day say told tail chain org "
                  "py rs cs lo das shea par".split())
_INK_FINGERPRINT = "665b893688e6feaa43169b1e58fe6a199008941a98429a7295910d9b5935a9b1"       # the map is remade by its owner: refuse any other copy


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


def _file(copy):
    return {"ZL3b": _loader.ZL, "IT2a": _loader.IT}[copy]


def _ink_file():
    return runlog.ROOT.parent / "voynich-gaps/open/words.tsv"      # open leaves only; kept outside this repository


def _allowed(purpose, why, settings):
    """Refuse the call, or return the text for the log."""
    if purpose not in runlog.KINDS:
        raise ValueError(f"purpose must be one of {runlog.KINDS}")
    script, run = runlog.script()[0], runlog.current()
    if script == "interactive" or script.startswith("<"):
        raise PermissionError("only a script that is a file in this repository may read")
    if not run or run.spare or run.record["kind"] != purpose:
        raise PermissionError(f"open a run of kind {purpose!r} first: runlog.start(...)")
    if purpose in ("test", "lookup"):
        plan = runlog.relative(runlog._plan_path(why))
        if run.record["plan"] != plan:
            raise PermissionError("the open run is for another plan")
        if purpose == "test" and not run.record["real"]:
            raise PermissionError("this run is real=False: it may use made-up books only, never the manuscript")
        if run.record["reads"] != {k: list(v) if isinstance(v, (list, tuple)) else v for k, v in settings.items()}:
            raise PermissionError("these are not the read settings declared when the run started")
        return plan
    if len(why or "") < 15:
        raise ValueError("give a written reason of 15 letters or more")
    may = MAY_HAVE_WORDS.get(purpose)
    if may and script not in may and (settings["give"] == "words" or purpose == "self-check"):
        raise PermissionError(f"purpose {purpose!r} gives this only to {may}")
    return mask(runlog.clean(why))


def _note(why, purpose, pages, copy, line_kinds, loose_text, spaces, gives, returned):
    run = runlog.current()
    name, print_ = runlog.script()

    def say(x):
        return x if isinstance(x, str) else ",".join(x)
    runlog.add_to_log((runlog.now().isoformat(timespec="seconds"),
                       "no run" if not run else "spare run" if run.spare else run.name, name, print_, why, purpose,
                       say(pages), copy, say(line_kinds), "in" if loose_text else "out", spaces, gives, returned))


def _fetch(purpose, why, pages, copy, line_kinds, loose_text, spaces, gives):
    """Load, log, and only then hand over. `why` has been through _allowed."""
    if copy not in COPIES:
        raise ValueError(f"copy must be one of {COPIES}")
    if type(loose_text) is not bool:
        raise ValueError("loose_text must be True or False")
    if spaces not in ("split", "join"):
        raise ValueError("spaces must be 'split' or 'join'")
    if line_kinds != "all" and (isinstance(line_kinds, str) or not line_kinds
                                or not all(len(k) == 2 for k in line_kinds)):
        raise ValueError("line_kinds must be 'all' or a list such as ['P0', 'P1'] or ['P*']")
    if not loose_text and "Lx" in line_kinds:
        raise ValueError("kind Lx is loose text: ask for loose_text=True")
    rows = wanted = None
    if purpose == "lookup":
        rows = check_rows(pages, (runlog.ROOT / why).read_text(encoding="utf-8"))
        wanted = {r.split(".")[0] for r in rows}
    elif not isinstance(pages, str):
        wanted = set(pages)
        if not wanted:
            raise ValueError("the list of pages is empty")
    elif pages not in ("open", "heldback", "all"):
        raise ValueError("pages must be 'open', 'heldback', 'all' or a list of page names")
    held = _loader.held_back_leaves()
    which = pages if wanted is None else "all" if any(_loader.leaf_of(p) in held for p in wanted) else "open"
    reason = None if which == "open" else f"book.py, {purpose}: {why}"
    got = _loader.load(path=_file(copy), commas=spaces, which=which, reason=reason, extras=loose_text)
    _note(why, purpose, pages, copy, line_kinds, loose_text, spaces, gives,
          len(got if wanted is None else [p for p in got if p.name in wanted]))
    if wanted is not None:
        lost = wanted - {p.name for p in got}
        if lost:
            raise ValueError(f"not in this copy, or left out as loose text: {sorted(lost)}")
        got = [p for p in got if p.name in wanted]
    for p in got:
        p.lines = [l for l in p.lines if (rows is None or f"{l.page}.{l.number}" in rows)
                   and (line_kinds == "all" or l.kind in line_kinds or l.kind[0] + "*" in line_kinds)]
    return got


def check_rows(rows, plan_text):
    """The set of line names, if each one stands in the plan by itself. A range such as f1r.3-5 names no line."""
    if isinstance(rows, str) or not rows or not all(re.fullmatch(r"f\w+\.\d+", r) for r in rows):
        raise ValueError("a lookup names its lines: pages=['f1r.12', ...]")
    missing = [r for r in rows if not re.search(rf"(?<![\w.]){re.escape(r)}(?!\w|\.\w|-\w)", plan_text)]
    if missing:
        raise PermissionError(f"the plan does not list {missing}")
    return set(rows)


def read(*, purpose, why, pages, copy, line_kinds, loose_text, spaces, give):
    """See the top of this file. Returns a list of pages."""
    if give not in ("words", "places"):
        raise ValueError("give must be 'words' or 'places'")
    why = _allowed(purpose, why, dict(pages=pages, copy=copy, line_kinds=line_kinds, loose_text=loose_text,
                                      spaces=spaces, give=give))
    got = _fetch(purpose, why, pages, copy, line_kinds, loose_text, spaces, give)
    if give == "words":
        return got
    return [PlacePage(p.name, p.leaf, p.quire, p.bifolio, p.section, p.language, p.hand,
                      [PlaceLine(f"{l.page}.{l.number}", l.page, l.number, l.kind, l.tag, l.row_mark, len(l.words),
                                 l.gaps, l.marks, l.hands, l.other_readings, l.starts_paragraph, l.ends_paragraph)
                       for l in p.lines])
            for p in got]


def _make_mask():
    typed = set()

    def mask(text):
        """The text with every typed word turned into <word>. Single letters are left alone.

        The first call in a program reads both typed copies, logged as "word check". No word is given out.
        """
        if not typed:
            for copy, spaces in (("ZL3b", "split"), ("ZL3b", "join"), ("IT2a", "split")):
                for p in _fetch("word check", "is there a typed word in a reason, verdict, command line or table", "all",
                                copy, "all", True, spaces, "nothing, only a check"):
                    typed.update(w for l in p.lines for w in l.words)

        def one(m):
            t = m.group()
            # Capitals of up to four letters are codes such as LM; longer ones are checked like any other word.
            low = t if t.isupper() and len(t) < 5 else t.lower()
            return "<word>" if len(t) > 1 and low in typed and low not in PLAIN else t
        return re.sub(r"[^\W_]+(?:'[^\W_]+)*", one, text)
    return mask


mask = _make_mask()


def source(copy):
    """Name, version and fingerprint of a typed copy, for a list of inputs. Gives no text."""
    return {"name": _file(copy).name, "version": copy, "fingerprint": runlog.fingerprint(_file(copy))}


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
    why = _allowed(purpose, why, dict(pages=pages, copy=copy, line_kinds=line_kinds, loose_text=loose_text,
                                      trust=trust, give="ink"))
    blob = _ink_file().read_bytes()
    if hashlib.sha256(blob).hexdigest() != _INK_FINGERPRINT:
        raise ValueError("the outside map is not the copy this project fixed")
    gives = "ink places, trust " + (trust if isinstance(trust, str) else ",".join(trust))
    joined = _fetch(purpose, why, pages, copy, line_kinds, loose_text, "join", gives)
    pieces = _fetch(purpose, why, pages, copy, line_kinds, loose_text, "split", gives)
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
        if row["locus"] not in lines and (purpose == "lookup" or line_kinds != "all" or not loose_text):
            continue                       # a line that was not asked for
        word, name = place.get((row["locus"], int(row["word"])), (None, ""))
        theirs = _loader.RARE.sub(lambda m: chr(0xE000 + int(m.group(1))),
                                  row["reading"].replace(" ", "").replace("+", ""))
        out.append(InkPlace(name, row["word_id"], "none" if word is None else "same" if word == theirs else "differs",
                            row["trust"], row["page"], row["image"], _box(row, "box"), _box(row, "ink"), row["held_out"]))
    return out


def ink_source():
    return {"name": "Voynich glyph map, words.tsv (open leaves only)", "version": "snapshot of 22 November 2026",
            "fingerprint": runlog.fingerprint(_ink_file())}
