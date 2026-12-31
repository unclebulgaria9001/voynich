"""Round 65, a dry run of the whole real path on a made-up book: real() itself, start to finish. Reads nothing of the manuscript.

    python -X utf8 -I tests/round65_dryrun.py FOLDER WORKERS plain|kill       # FOLDER: an empty folder for plans, records and results

The door and the recorder are stand-in modules put in place before real() asks for them, so the real ones are never loaded. They keep the
real ones' rules: a published plan, one run for each plan, only the read settings declared at the start, the door's page and line fields.
kill: ends worker processes on purpose. The main copy, one empty copy and the repeat copy once each; another empty copy every time.
"""
import hashlib
import json
import random
import sys
import threading
import time
import types
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.dont_write_bytecode = True
import round63_keysearch3 as k3  # noqa: E402
import round65_run as r65  # noqa: E402

COUNTS = {"shuffled": 2, "chain": 1, "half": 2, "quarter": 2, "dealt": 5}
SMALL = {**k3.SET, "sizes": (40,), "tries": 3, "parts sizes": (100,), "parts tries": 1}
LOOSE = ["qozzloose", "zzmichiton"]                                 # words that stand nowhere but in the loose lines
KILLS = {"main_00.json": 1, "chain_00.json": 1, "repeat.json": 1, "shuffled_00.json": 99}


@dataclass
class Line:                                                         # the fields of loader.Line (tests/test_round65.py compares them)
    page: str
    number: str
    kind: str
    words: list
    gaps: list
    section: str
    language: str
    hand: str
    starts_paragraph: bool = False
    ends_paragraph: bool = False
    hands: list = field(default_factory=list)
    tag: str = ""
    row_mark: str = ""
    marks: list = field(default_factory=list)
    other_readings: list = field(default_factory=list)


@dataclass
class Page:
    name: str
    leaf: str
    quire: str
    bifolio: str
    section: str
    language: str
    hand: str
    lines: list = field(default_factory=list)


def stand_in(copy):
    d = r65.standin(r65.STANDINS["latin half"])
    bare, _text, margin, _line = r65.madeup_pieces(d)
    return (bare if copy == "ZL3b" else k3.typist(bare, .02)), margin


def door_pages(copy, line_kinds, loose_text):
    """A made-up book as the door gives a typed copy, with 49v, loose lines and 116v, cut down by the settings asked for."""
    d, margin = stand_in(copy)
    words, pages = {(p, str(n)): ws for p, n, ws in d["lines"]}, []

    def line(p, number, kind, ws, starts=False):
        return Line(p.name, number, kind, list(ws), ["."] * max(0, len(ws) - 1), p.section, p.language, p.hand, starts, False, [p.hand] * len(ws))
    for q in r65.ks.LAYOUT:
        p = Page(*(q[k] for k in ("name", "leaf", "quire", "bifolio", "section", "language", "hand")))
        p.lines = [line(p, str(l["number"]), l["kind"], words[q["name"], str(l["number"])], bool(l["starts"])) for l in q["lines"] if (q["name"], str(l["number"])) in words]
        if p.name == "f1r":
            p.lines.append(line(p, "99", "Lx", LOOSE))
        pages.append(p)
    p = Page("f49v", "f49", "G", "1", "herbal", "A", "1")
    p.lines = [line(p, str(i), "P0", ws, i == 1) for i, ws in enumerate(margin["49v"], 1)]
    pages.append(p)
    p = Page("f116v", "f116", "T", "1", "", "", "")
    p.lines = [line(p, "1", "Lx", LOOSE), line(p, "3", "Lx", [*margin["49v"][0][:2], *LOOSE])]
    pages.append(p)
    if not loose_text:
        pages = [p for p in pages if p.name != "f116v"]
    for p in pages:
        p.lines = [l for l in p.lines if (loose_text or l.kind != "Lx") and (line_kinds == "all" or l.kind in line_kinds or l.kind[0] + "*" in line_kinds)]
    return pages


def words_shown():
    """Every word the dry run's door can give out, both copies."""
    return {w for copy in ("ZL3b", "IT2a") for p in door_pages(copy, "all", True) for l in p.lines for w in l.words}


class Door:
    """Stand-ins for book.read and runlog.start, with the real ones' rules."""

    def __init__(self, top):
        self.top, self.open, self.runs, self.reads = top, None, [], []

    def start(self, *, kind, seed, plan=None, reason=None, real=False, reads=None):
        assert kind == "test" and real is True and seed == r65.SEED and reads and self.open is None
        assert "Status: published" in (self.top / plan).read_text(encoding="utf-8")
        assert plan not in [r.plan for r in self.runs], "a real run is already on record for this plan"
        door = self

        class Run:
            def __init__(self):
                self.plan, self.reads, self.files = plan, json.loads(json.dumps(reads)), []
                self.counted_tests = self.reported_figures = None
                self.verdicts, self.state = {}, "started"

            def result(self, path):
                Path(path).resolve().relative_to(door.top.resolve())
                self.files.append(Path(path))
                return Path(path)

            def __enter__(self):
                return self

            def __exit__(self, kind_, error, trace):
                self.state, door.open = "finished" if kind_ is None else "crashed", None
                assert kind_ is not None or all(p.is_file() for p in self.files)
                return False
        self.open = Run()
        self.runs.append(self.open)
        return self.open

    def read(self, *, purpose, why, pages, copy, line_kinds, loose_text, spaces, give):
        settings = dict(pages=pages, copy=copy, line_kinds=line_kinds, loose_text=loose_text, spaces=spaces, give=give)
        assert purpose == "test" and self.open and self.open.plan == why and self.open.reads == settings
        assert pages == "all" and spaces == "split" and give == "words"
        self.reads.append(copy)
        return door_pages(copy, line_kinds, loose_text)


def write_plans(top, drop=None, swap="(taken out)"):
    """Both plan files with every line and fingerprint they need; drop: one of those pieces is spoilt."""
    marks, aside = r65.marks_of_code(), r65.aside_list()[1]
    a = "\n".join(["# Made-up plan for a dry run", "Status: published", "Plan id: ROUND65", f"Seed: {r65.SEED}", *marks.values(), aside, ""])
    if drop and drop[0] == "main":
        a = a.replace(drop[1], swap)
    (top / r65.PLAN).write_text(a, encoding="utf-8", newline="\n")
    own = hashlib.sha256((top / r65.PLAN).read_bytes()).hexdigest()
    b = "\n".join(["# Made-up repeat plan for a dry run", "Status: published", "Plan id: ROUND65-REPEAT", f"Seed: {r65.SEED}", marks["this program"], own, ""])
    if drop and drop[0] == "repeat":
        b = b.replace(own if drop[1] == "the main plan" else drop[1], swap)
    (top / r65.REPEAT_PLAN).write_text(b, encoding="utf-8", newline="\n")


def refusals(top, door):
    """real() must refuse, before any run or read, for every spoilt line and fingerprint."""
    marks, aside = r65.marks_of_code(), r65.aside_list()[1]
    lines = ["Status: published", f"Seed: {r65.SEED}"]
    cases = [("main", x) for x in [*lines, "Plan id: ROUND65", *marks.values(), aside]]
    cases += [("repeat", x) for x in [*lines, "Plan id: ROUND65-REPEAT", marks["this program"], "the main plan"]]
    count = 0
    for case in [*cases, "no plan", "old rehearsal"]:
        write_plans(top, case if isinstance(case, tuple) else None)
        proof = top / "work" / "rehearsal.json"
        proof.write_text(json.dumps({"code": marks if case != "old rehearsal" else {}}), encoding="utf-8")
        if case == "no plan":
            (top / r65.PLAN).unlink()
        try:
            r65.real(1)
        except SystemExit as e:
            assert str(e).startswith("refused: "), e
            count += 1
    assert not door.runs and not door.reads and not (top / "results").exists()
    proof.write_text(json.dumps({"code": marks}), encoding="utf-8")
    write_plans(top)
    return [count, len(cases) + 2]


def killer(done):
    """Ends the worker processes named in KILLS three seconds after they start."""
    from multiprocessing import process
    seen, left = {}, dict(KILLS)
    while True:
        for p in list(process._children):
            if left.get(p.name) and time.time() - seen.setdefault(id(p), time.time()) > 3 and p.is_alive():
                p.kill()
                left[p.name] -= 1
                done.append(p.name)
        time.sleep(.1)


def main(top, workers, mode):
    (top / "work").mkdir(parents=True)
    r65.ROOT, r65.REAL, r65.OUT, r65.COUNTS, k3.SET = top, top / "results/round65", top / "work", COUNTS, SMALL
    assert "book" not in sys.modules and "runlog" not in sys.modules and "loader" not in sys.modules
    door = Door(top)
    sys.modules["book"], sys.modules["runlog"] = types.ModuleType("book"), types.ModuleType("runlog")
    sys.modules["book"].read, sys.modules["runlog"].start = door.read, door.start
    refused, killed = refusals(top, door), []
    if mode == "kill":
        threading.Thread(target=killer, args=(killed,), daemon=True).start()
    r65.real(workers)
    assert "loader" not in sys.modules
    (top / "dryrun.json").write_text(json.dumps({"refused": refused, "killed": killed, "reads": door.reads, "runs": [
        {"plan": r.plan, "state": r.state, "tests": r.counted_tests, "verdicts": r.verdicts, "files": [p.name for p in r.files]} for r in door.runs]}), encoding="utf-8")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve(), int(sys.argv[2]), sys.argv[3])
