"""Round 65: ONE run of the frozen key search (src/round63_keysearch3.py) on the manuscript, with its controls. Rehearsed on made-up books.

    python -X utf8 -I src/round65_run.py pages                                  # the set-aside third of each style, and its fingerprint
    python -X utf8 -I src/round65_run.py --made-up rehearse [--workers N] [--tries T]   # cut-down rehearsal on three stand-ins -> work/par/r65/
    python -X utf8 -I src/round65_run.py --made-up show                         # the rehearsal's verdicts again
    python -X utf8 -I src/round65_run.py --made-up time                         # one search of one stand-in copy with the full settings, timed
    python -X utf8 -I src/round65_run.py --real [--workers N]                   # the one real run. Refuses unless both plans are published

What it does (ROUND65-PLAN.md says it in plain words):
  * the text -> the book the search wants (to_book): paragraph lines of every page in the page list the search was built on
    (data/outside/fakebooks/layout.json, the same list every made-up book uses); the search itself drops the first word of each paragraph;
  * the set-aside third of each style: round63_keysearch3.aside_pages with this round's start number. It hangs on the page list alone, so the
    same pages are set aside for both typed copies and for every control, and `pages` needs no reading of the text;
  * the search: round63_keysearch3.search_book3, imported and unchanged, with its frozen settings (SET), 24 readings, no clock;
  * controls made from the text itself, each searched the same way: words shuffled inside each line; empty copies that keep neighbours
    (round63_keysearch3.chain); Latin planted at a half and at a quarter in line-shuffled copies, by round63_keysearch3.by_class with the
    text as its source (the scribe's cut, middle and ending, or the whole word), so every planted word is a word of the text; and the found
    table with its letters dealt again among its speaking parts, judged on the set-aside pages only (no new search);
  * verdicts per style, fixed in verdict() below; outside checks for any table found: round67_margin.check_table on 49v and 66r, and a figure
    for the line of 116v (how many of its word pieces the table makes speak).

The real path never prints, logs or saves a word of the manuscript, letters read out of it, or the table. The table lives in memory only,
for the dealt-again tables, the margin check and the 116v figure; its fingerprint is saved, so a second search can show it is the same.
The manuscript is read only inside real_stage(), through src/book.py.
"""
import hashlib
import json
import math
import os
import random
import sys
import time
from collections import Counter
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import round63_keysearch as ks  # noqa: E402
import round63_keysearch2 as ks2  # noqa: E402
import round63_keysearch3 as k3  # noqa: E402
import round66_keypages as r66  # noqa: E402   the margin columns and their lines
import round67_margin as r67  # noqa: E402    test B, the check of a table against the margin columns

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "work/par/r65"                     # rehearsal
REAL = ROOT / "results/round65"                 # the real run
PLAN, REPEAT_PLAN = "ROUND65-PLAN.md", "ROUND65-REPEAT-PLAN.md"
SEED = 20261265
ASIDE_SEED = f"round 65 set-aside pages {SEED}"
MARK = 0.25                                     # work/par/r63/keysearch3b/MARK-RULE-2.txt, from 100 no-message books, after a false alarm on +0.20
THROWN = 0.40                                   # share of words too rare to judge, over which the answer is "cannot tell"
COUNTS = {"shuffled": 20, "chain": 20, "half": 12, "quarter": 12, "dealt": 200}
FOUND = 10                                      # planted Latin found in at least this many of 12 at each size, for a "nothing"
SPEAK = {"half": .5, "quarter": .25}
RULES = {"scribe": "core", "whole word": "word"}  # how a plant is spelt: the scribe's cut (middle and ending) or the whole word
MARGIN_PAGE = {"A": "49v", "B": "66r"}          # each margin column is checked with the table of its page's style
LINE_116V = ("f116v", "3")
LIMIT = 90 * 60                                 # seconds one copy may take; then its process is ended, as if it had died
TURNS = 2                                       # a copy whose process died or ran out of time gets one more, in a fresh process
KEY_116V = "116v line 3, whole line: counts only"
READS_MAIN = dict(pages="all", copy="ZL3b", line_kinds="all", loose_text=True, spaces="split", give="words")
READS_REPEAT = dict(pages="all", copy="IT2a", line_kinds=["P*"], loose_text=False, spaces="split", give="words")
#      the main read asks for every kind of line and for loose writing only so that 116v line 3 comes through the same door in the same run
#      (one plan, one set of read settings). Only paragraph lines of pages in the page list are searched; 116v is never searched.
STANDINS = {"latin half": "k3_dev_last_core_half_latin_91580", "latin quarter": "k3_dev_last_core_quarter_latin_91610",
            "no message": "k3_dev_1_empty_make4_none_90131"}
REHEARSAL_COUNTS = {"shuffled": 2, "chain": 2, "half": 2, "quarter": 2, "dealt": 200}


# ---------------------------------------------------------------- the text and the book the search wants

def paragraph_lines():
    """[(page name, line number, style, its first word is dropped, the page list marks a paragraph start)] for every line the search reads,
    as round63_keysearch.words_by_page walks them (it also drops the first word of a page's first paragraph line)."""
    out = []
    for p in ks.LAYOUT:
        fresh = True
        for l in p["lines"]:
            if l["count"] and l["kind"][0] == "P":
                out.append((p["name"], str(l["number"]), p["language"] or "A", bool(l["starts"]) or fresh, bool(l["starts"])))
                fresh = False
    return out


def text_of_madeup(d):
    """A made-up book as 'a text', the same shape real_stage() makes from the door: {pages: {name: style}, rows: [(page, line, kind, opens, words)]}."""
    book = {(p, str(l)): ws for p, l, ws in d["lines"]}
    rows = [(p["name"], str(l["number"]), l["kind"], bool(l["starts"]), list(book[p["name"], str(l["number"])]))
            for p in ks.LAYOUT for l in p["lines"] if (p["name"], str(l["number"])) in book]
    return {"pages": {p["name"]: p["language"] or "A" for p in ks.LAYOUT}, "rows": rows}


def to_book(text):
    """'A text' -> (the book dict search_book3 wants, how well the text fits the page list: counts only). Paragraph lines only."""
    have = {(p, str(n)): ws for p, n, kind, _o, ws in text["rows"] if kind[:1] == "P"}
    opens = {(p, str(n)): o for p, n, kind, o, _ws in text["rows"] if kind[:1] == "P"}
    lines, fit, used = [], Counter(), set()
    for name, number, _style, _first, starts in paragraph_lines():
        ws = have.get((name, number))
        used.add((name, number))
        if ws is None:
            fit["paragraph lines of the page list not in the text"] += 1
            ws = []
        elif opens[name, number] != starts:
            fit["lines where the text and the page list disagree on a paragraph start"] += 1
        lines.append([name, number, list(ws)])
    fit["paragraph lines of the text not in the page list"] = sum(k not in used for k in have)
    fit["pages whose style differs from the page list"] = sum(text["pages"].get(p["name"], p["language"] or "A") != (p["language"] or "A") for p in ks.LAYOUT)
    fit["words in the searched lines"] = sum(len(ws) for _p, _l, ws in lines)
    return {"seed": SEED, "how": {"maker": "the text"}, "lines": lines}, dict(fit)


def aside():
    """The set-aside third: page numbers in the page list, a third of each style's pages with running text, drawn by this round's start number."""
    return k3.aside_pages(None, seed=ASIDE_SEED)


def aside_list():
    """[(page name, style)] in page-list order, and its fingerprint."""
    got = sorted(aside())
    names = [(ks.LAYOUT[i]["name"], ks.LAYOUT[i]["language"] or "A") for i in got]
    return names, hashlib.sha256("\n".join(f"{n} {s}" for n, s in names).encode()).hexdigest()


def pages():
    names, mark = aside_list()
    every = {s: sum(1 for p in ks.LAYOUT if (p["language"] or "A") == s and any(l["count"] and l["kind"][0] == "P" for l in p["lines"])) for s in "AB"}
    for s in "AB":
        mine = [n for n, t in names if t == s]
        print(f"style {s}: {len(mine)} of {every[s]} pages with running text set aside: {' '.join(mine)}")
    print(f"start number: {SEED} (draw: round63_keysearch3.aside_pages(None, seed='{ASIDE_SEED}'))")
    print(f"fingerprint of the list (sha256 of 'page style' lines in page order): {mark}")
    print("pages with no style in the page list count as style A, as in the frozen search and in every made-up book")
    return names, mark


# ---------------------------------------------------------------- the controls

def opening():
    return {(p, n): o for p, n, _s, o, _st in paragraph_lines()}


def shuffled(book, label):
    """The words of each line shuffled. The first word of a paragraph stays (the search drops it), so the searched words are the same words."""
    rng, first = random.Random(f"round 65 shuffled {SEED} {label}"), opening()
    out = []
    for p, n, ws in book["lines"]:
        keep = 1 if first.get((p, str(n))) and ws else 0
        rest = list(ws[keep:])
        rng.shuffle(rest)
        out.append([p, n, ws[:keep] + rest])
    return {**book, "how": {"maker": f"shuffled {label}"}, "lines": out}


def chained(book, i):
    """An empty copy that keeps neighbours: round63_keysearch3.chain, made from the text."""
    d = k3.chain(book, f"round 65 {SEED} {i}", "the text")
    return {**d, "seed": SEED}


def planted(book, size, rule, i):
    """Latin planted in a line-shuffled copy by round63_keysearch3.by_class, with the copy itself as the source book (its words are the only stock).
    -> book with its table, or {"failed": error type} when it cannot be made (counted as "not made"; never raises)."""
    import round46_make4 as m4
    base = shuffled(book, f"plant base {size} {rule} {i}")
    src = {(p, str(n)): ws for p, n, ws in base["lines"]}
    real, m4.write = m4.write, lambda seed: {k: list(v) for k, v in src.items()}
    try:
        return k3.by_class(k3.number(f"round 65 plant {SEED} {size} {rule} {i}") % 10 ** 9, "latin", RULES[rule], SPEAK[size])
    except (ValueError, StopIteration, IndexError) as e:         # as round63_keysearch3.write catches for its own books
        return {"failed": type(e).__name__}
    finally:
        m4.write = real


def jobs(counts):
    out = [("main", 0)] + [("shuffled", i) for i in range(counts["shuffled"])] + [("chain", i) for i in range(counts["chain"])]
    for size in ("half", "quarter"):
        for rule in RULES:
            out += [(f"{size} {rule}", i) for i in range(counts[size] // 2)]
    return out


def file_of(job):
    return "repeat.json" if job[0] == "repeat" else f"{job[0].replace(' ', '_')}_{job[1]:02}.json"


# ---------------------------------------------------------------- the search, unchanged, with the found table kept in memory

def search(d, tools, how, keep=False):
    """round63_keysearch3.search_book3 as it is. keep: also hand back, in memory only, each style's found reading (word -> letters)."""
    kept, plain = {}, k3.search_style

    def spy(*a, **k):
        r, found = plain(*a, **k)
        kept[a[1]] = found
        return r, found
    if keep:
        k3.search_style = spy
    try:
        out = k3.search_book3(d, tools, how, aside=aside())
    finally:
        k3.search_style = plain
    return out, kept


def table_of(found):
    """The table inside a found reading: {word part: letter}, and the reading of a word into parts."""
    cells = dict(zip(found.__code__.co_freevars, (c.cell_contents for c in found.__closure__)))
    return cells["table"], cells["read"]


def fingerprint(table):
    return hashlib.sha256(json.dumps(sorted(table.items())).encode()).hexdigest()


def keyed(d, s, answer, table, how):
    """The found table as the judge's key, with the stream it is judged on."""
    view, order, way = answer.split()
    ids, fit, _w, names, _read, _out = k3.stream(k3.style_rows(d)[s], view, aside(), how, order)
    key = np.array([ks.IDX[table[c]] if c in table else ks.NL for c in names] + [ks.NL], dtype=np.int64)
    n_fit = np.bincount(ids[fit], minlength=len(names) + 1).astype(float)
    return key, ids[~fit], n_fit, way


def dealt_again(d, s, answer, table, how, tools, k):
    """The found table with its letters dealt again among its speaking parts, k times, judged on the set-aside pages only."""
    key, test, n_fit, way = keyed(d, s, answer, table, how)
    rng = np.random.default_rng(k3.number(f"round 65 dealt again {SEED} {s}"))
    at = np.flatnonzero(key[:-1] < ks.NL)
    out = []
    for _ in range(k):
        x = key.copy()
        x[at] = key[at][rng.permutation(len(at))]
        h = k3.held3(x, test, n_fit, tools.lp[way], how["misread"])
        out.append(-math.inf if h is None else h)
    own = k3.held3(key, test, n_fit, tools.lp[way], how["misread"])
    return out, own


def margin_check(s, answer, table, margin):
    """Round 67 test B on the margin column of this style's page. Never raises a verdict."""
    name, view = MARGIN_PAGE[s], answer.split()[0]
    lines = margin.get(name, [])
    if view == "parts":
        return {"checked": False, "why": "a reading in one or two learned pieces has no single word part for the margin check"}
    glued = sum(len(ws) > 0 and len(r66.signs(ws[0])) == 1 for ws in lines)
    if len(lines) != r66.LINES[name] or glued > len(lines) // 2:
        return {"checked": False, "why": "the page does not have the lines expected", "lines": len(lines)}
    at, labels = r66.beside(name, r66.SEQ[name])
    r = r67.check_table([lines[i] for i in at], labels, table, view, random.Random(f"round 65 margin {SEED} {name}"))
    one = max(Counter(table.values()).values()) == 1
    return {"checked": True, "page": name, **r, "can judge": not one,
            **({"why not": "one spelling for each letter: the plan says the check cannot judge such a table"} if one else {})}


def figure_116v(table, read, words):
    """How many word pieces of the line the table makes speak: two numbers, never a reading."""
    pieces = [c for w in words for c in read(w)]
    return {"words": len(words), "pieces": len(pieces), "pieces that speak": sum(c in table for c in pieces)}


# ---------------------------------------------------------------- one copy, in a worker

_W = {}


def worker_init(book, how, folder):
    _W.update(book=book, how=how, folder=Path(folder), tools=None)
    try:
        _W["tools"] = k3.Tools()
    except Exception as e:                                        # noqa: BLE001  a worker that cannot start fails its copies, it does not stop the pool
        _W["tools failed"] = type(e).__name__


def make(job):
    kind, i = job
    book = _W["book"]
    if kind in ("main", "repeat"):
        return book
    if kind == "shuffled":
        return shuffled(book, f"control {i}")
    if kind == "chain":
        return chained(book, i)
    size, rule = kind.split(" ", 1)
    return planted(book, size, rule, i)


def failed(error):
    """What a copy that failed leaves in its file: the kind of error only, never its message (it could hold a word)."""
    return {"failed": error, "styles": {}}


def one_copy(job):
    """Search one copy and save its result (scores, readings, counts; no words). For the main copy also hand back the found tables, in memory.
    Never raises: a copy that fails is saved as failed, with the kind of error only."""
    t, tables = time.time(), {}
    try:
        if _W.get("tools") is None:
            raise RuntimeError(_W.get("tools failed", "no tools"))
        d = make(job)
        if "failed" in d:
            r = failed(d["failed"])
        else:
            r, kept = search(d, _W["tools"], _W["how"], keep=job[0] == "main")
            if job[0] != "main" and "table" in d:
                r["planted"] = {"rule": job[0].split(" ", 1)[1], "speak": d["how"]["speak"], "letters": d["units"]}
            for s, found in kept.items():
                if found is not None:
                    table, _read = table_of(found)
                    r["styles"][s]["table fingerprint"] = fingerprint(table)
                    tables[s] = table                             # goes back to the main process in memory (a pipe), never to a file
    except Exception as e:                                        # noqa: BLE001
        r, tables = failed(type(e).__name__), {}
    r["copy"], r["seconds"] = list(job), round(time.time() - t, 1)
    try:
        path = _W["folder"] / file_of(job)
        tmp = path.with_suffix(f".{os.getpid()}.part")
        tmp.write_text(json.dumps(r), encoding="utf-8")
        os.replace(tmp, path)
    except Exception:                                             # noqa: BLE001  no file: load() counts the copy as failed
        pass
    return job, tables


def read_copy(folder, job):
    try:
        return json.loads((folder / file_of(job)).read_text(encoding="utf-8"))
    except Exception:                                             # noqa: BLE001
        return failed("missing")


def write_failed(folder, job, why):
    try:
        (folder / file_of(job)).write_text(json.dumps({**failed(why), "copy": list(job), "seconds": 0}), encoding="utf-8")
    except OSError:                                               # no file: read_copy() gives "missing", which counts as failed too
        pass


def child(conn, book, how, folder, job):
    """One copy in a process of its own."""
    worker_init(book, how, folder)
    conn.send(one_copy(job)[1])
    conn.close()


def run_jobs(todo, book, how, folder, workers):
    """Each copy in a process of its own, `workers` at a time. A process that dies or passes LIMIT is noticed and its copy tried once more, then
    saved as failed. The main and the repeat copy are also tried again after an ordinary error. A failed main copy ends the searching.
    workers=0: all in this process, for the self-checks. -> the main copy's tables, in memory."""
    tables = {}
    if workers < 1:
        worker_init(book, how, folder)
        for j in todo:
            tables.update(one_copy(j)[1])
            if j[0] == "main" and "failed" in read_copy(folder, j):
                break
        return tables
    import multiprocessing as mp
    from multiprocessing.connection import wait
    ctx, queue, live = mp.get_context("spawn"), [(j, 1) for j in todo], []
    try:
        while queue or live:
            while queue and len(live) < workers:
                job, turn = queue.pop(0)
                here = there = None
                try:
                    here, there = ctx.Pipe(duplex=False)
                    proc = ctx.Process(target=child, args=(there, book, how, str(folder), job), name=file_of(job), daemon=True)
                    proc.start()
                    live.append((job, turn, proc, here, time.monotonic()))
                except Exception as e:                            # noqa: BLE001  the process could not be started
                    if here:
                        here.close()
                    if turn < TURNS:
                        queue.insert(0, (job, turn + 1))
                    else:
                        write_failed(folder, job, f"worker not started ({type(e).__name__})")
                        print("failed", file_of(job), flush=True)
                        if job[0] == "main":
                            return {}
                finally:
                    if there:
                        there.close()
            wait([x for _j, _t, proc, here, _s in live for x in (proc.sentinel, here)], timeout=5)
            for one in list(live):
                job, turn, proc, here, start = one
                gone, late, got, why = not proc.is_alive(), time.monotonic() - start > LIMIT, None, None
                try:
                    if here.poll():
                        got = here.recv()
                except (EOFError, OSError):
                    why = "worker died"
                if got is None and why is None:
                    if not gone and not late:
                        continue
                    why = "worker died" if gone else "time limit"
                live.remove(one)
                if got is None:
                    proc.kill()
                proc.join(30)
                if proc.is_alive():
                    proc.kill()
                here.close()
                saved = read_copy(folder, job)
                if got is not None:
                    why = saved.get("failed") if job[0] in ("main", "repeat") or saved.get("failed") == "missing" else None
                elif job[0] != "main" and "failed" not in saved:  # it had finished and saved its result before it died
                    why = None
                if why is None:
                    tables.update(got or {})
                    print("done", file_of(job), flush=True)
                elif turn < TURNS:
                    print("again", file_of(job), why, flush=True)
                    queue.insert(0, (job, turn + 1))
                else:
                    write_failed(folder, job, why)
                    print("failed", file_of(job), why, flush=True)
                    if job[0] == "main":
                        return {}
    finally:
        for _j, _t, proc, _h, _s in live:
            proc.kill()
    return tables


def run_copies(book, how, folder, counts, workers):
    """Every copy not yet done (one file each, restart safe). The main copy is searched again when its table is needed and not in memory:
    the search is seeded, and the saved fingerprint shows the table is the same. -> (tables, why the main copy failed or None). Never raises."""
    folder.mkdir(parents=True, exist_ok=True)
    main = ("main", 0)
    before = read_copy(folder, main)
    (folder / file_of(main)).unlink(missing_ok=True)              # so that an old result can never stand in for a search that fails now
    todo = [j for j in jobs(counts) if not (folder / file_of(j)).exists()]
    tables = {}
    try:
        tables = run_jobs(todo, book, how, folder, workers)
    except Exception as e:                                        # noqa: BLE001  the copies not done have no file and count as failed
        print("searching stopped:", type(e).__name__, flush=True)
    now = read_copy(folder, main)
    if "failed" in now:
        return {}, now["failed"]
    if any("table fingerprint" in x and s not in tables for s, x in now["styles"].items()):
        return {}, "the main copy's table did not come back"
    if "failed" not in before and any(before["styles"].get(s, {}).get("table fingerprint") != x.get("table fingerprint") for s, x in now["styles"].items()):
        return {}, "the main copy's table is not the same as before"
    return tables, None


def load(folder, counts):
    return {j: read_copy(folder, j) for j in jobs(counts)}


# ---------------------------------------------------------------- verdicts

def harsh(x):
    """An empty copy's score: the highest set-aside score of its chosen key and of the best key of every one of its 24 readings."""
    vals = [x.get("held")] + [t.get("held of its best key") for t in x.get("tried", {}).values()]
    vals = [v for v in vals if v is not None]
    return max(vals) if vals else -math.inf


def held_of(x):
    return -math.inf if x is None or x.get("held") is None else x["held"]


def verdict(s, got, repeat, dealt, counts, mark=MARK, reasons=()):
    """One style. got: {job: result}; repeat: the second typed copy's result; dealt: set-aside scores of the dealt-again tables.
    A lead: (1) set-aside score >= mark, (2) above all empty copies, (3) above all dealt-again tables, (4) the second typed copy chooses the same
    reading and is over the mark too. Nothing: no lead, the text's own score under the mark, no empty copy over the mark, the planted Latin found
    in at least 10 of 12 at a half AND at a quarter. Cannot tell: anything else, and always when over 40 in 100 words are thrown out.
    Strict about failures: a failed empty copy counts as one over the mark and above the text, a failed plant as not found, and any of
    `reasons` (the second copy failed, no set-aside score, the table could not be checked) gives "cannot tell"."""
    reasons = list(reasons)
    main = got[("main", 0)]["styles"][s]
    held, answer = held_of(main), main["answer"]
    if answer != "no key" and main.get("held") is None:
        reasons.append("a table was found but the set-aside pages gave too few letters to judge it (under 50): no score")
    every = [got[j] for j in got if j[0] in ("shuffled", "chain")]
    bad = sum("failed" in x or s not in x["styles"] for x in every)
    empties = [x["styles"][s] for x in every if "failed" not in x and s in x["styles"]]
    e_harsh, e_chosen = [harsh(x) for x in empties], [held_of(x) for x in empties]
    top = math.inf if bad else max(e_harsh, default=-math.inf)
    if bad:
        reasons.append(f"{bad} empty copies failed; each counts as over the mark")
    thrown = main["thrown out"]
    share = thrown[answer.split()[0]] if answer != "no key" else max(thrown.values())
    rep = repeat["styles"].get(s, {}) if repeat and "failed" not in repeat else {}
    tests = {"1 set-aside score at or over the mark": held >= mark, "2 above all empty copies": held > top,
             "3 above all dealt-again tables": bool(dealt) and held > max(dealt),
             "4 second typed copy: same reading, over the mark": bool(rep) and rep.get("answer") == answer and held_of(rep) >= mark}
    plants = {}
    for size in ("half", "quarter"):
        xs = [got[j] for j in got if j[0].startswith(size)]
        xs = [x if s in x.get("styles", {}) else {**x, "failed": x.get("failed", "no result")} for x in xs]
        found = [x["styles"].get(s, {}).get("answer") == x["styles"].get(s, {}).get("true answer") and held_of(x["styles"].get(s)) >= mark
                 and held_of(x["styles"].get(s)) > top for x in xs if "failed" not in x]
        plants[size] = {"found": sum(found), "of": len(xs), "not made": sum("failed" in x for x in xs),
                        "chosen reading right": sum(x["styles"].get(s, {}).get("answer") == x["styles"].get(s, {}).get("true answer") for x in xs if "failed" not in x),
                        "over the mark": sum(held_of(x["styles"].get(s)) >= mark for x in xs if "failed" not in x)}
    need = {size: math.ceil(FOUND * counts[size] / 12) for size in plants}
    lead = all(tests.values())
    nothing = not lead and held < mark and top < mark and all(plants[z]["found"] >= need[z] for z in plants)     # held < mark: our stricter reading
    say = "cannot tell" if share > THROWN or reasons else "lead" if lead else "nothing" if nothing else "cannot tell"
    lenient = None
    if answer == "no key":                                        # the same rule with only the readings that throw out 40 in 100 or fewer
        lenient = "cannot tell" if min(thrown.values()) > THROWN else "nothing" if nothing else "cannot tell"
    return {"verdict": say, "why cannot tell": reasons, "answer": answer, "set-aside score": None if held == -math.inf else held, "fit": main.get("fit"),
            "letters judged": main.get("held letters"), "speaking parts": main.get("speaking parts"), "table fingerprint": main.get("table fingerprint"),
            "thrown out, the answer": share, "thrown out, every cut": thrown, "lead tests": tests,
            "empty copies": {"count": len(every), "failed": bad, "highest (harsh: any of 24 readings)": round(max(e_harsh), 3) if e_harsh else None,
                             "highest (chosen key)": max([v for v in e_chosen if v > -math.inf], default=None),
                             "over the mark (harsh)": sum(v >= mark for v in e_harsh), "over the mark (chosen key)": sum(v >= mark for v in e_chosen)},
            "dealt again": {"count": len(dealt), "highest": round(max(dealt), 3) if dealt else None,
                            "as good or better": sum(v >= held for v in dealt) if dealt else None},
            "planted": plants, "planted needed for nothing": need,
            "second typed copy": {"answer": rep.get("answer"), "set-aside score": rep.get("held")} if rep else None,
            **({"verdict if a no-key answer were judged only by the readings it can judge": lenient} if lenient else {})}


# ---------------------------------------------------------------- one whole round (rehearsal and real run share it)

def outside(book, s, table, x, how, tools, counts, margin, line116):
    """For one style's found table, in memory: the dealt-again tables, the margin check, the 116v figure. -> (notes, dealt-again scores).
    Never raises; what fails is noted by the kind of error, and the verdict then says "cannot tell"."""
    out, dealt, answer = {}, [], x["answer"]
    if x.get("held") is None:
        out["no score"] = "under 50 letters judged on the set-aside pages: no dealt-again tables"
    else:
        try:
            got, own = dealt_again(book, s, answer, table, how, tools, counts["dealt"])
            if own is None or abs(round(own, 3) - x["held"]) > 1e-9:
                out["table check failed"] = "the table taken back does not give the search's score"
            else:
                dealt = got
        except Exception as e:                                    # noqa: BLE001
            out["dealt again failed"] = type(e).__name__
    try:
        out["margin check"] = margin_check(s, answer, table, margin)
    except Exception as e:                                        # noqa: BLE001
        out["margin check"] = {"checked": False, "failed": type(e).__name__}
    try:
        view, order, _way = answer.split()
        read = k3.stream(k3.style_rows(book)[s], view, aside(), how, order)[4]      # the same reading of a word into parts as in the search
        out[KEY_116V] = figure_116v(table, read, line116)
    except Exception as e:                                        # noqa: BLE001
        out[KEY_116V] = {"failed": type(e).__name__}
    return out, dealt


def stage_main(text, margin, line116, how, folder, counts, workers):
    """Main typed copy: every copy searched; then the dealt-again tables, the margin check and the 116v figure, with the table in memory only.
    -> summary (no words, no table). Never raises: a failure of the main copy is put in the summary as "main copy failed"."""
    names, mark = aside_list()
    summary = {"settings": how, "counts": counts, "mark": MARK, "set-aside pages": {"count": len(names), "fingerprint": mark},
               "code": marks_of_code(), "styles": {}, "dealt": {}}
    try:
        book, summary["text fit to the page list"] = to_book(text)
        tables, note = run_copies(book, how, folder, counts, workers)
        got = load(folder, counts)
        summary["failed copies"] = sorted(file_of(j) for j, x in got.items() if "failed" in x)
        if note:
            summary["main copy failed"] = note
            return summary
        tools = k3.Tools()
        for s, table in tables.items():
            summary["styles"][s], summary["dealt"][s] = outside(book, s, table, got[("main", 0)]["styles"][s], how, tools, counts, margin, line116)
        tables.clear()
    except Exception as e:                                        # noqa: BLE001
        summary["main copy failed"] = type(e).__name__
    return summary


def stage_repeat(text, how, folder, workers):
    """The second typed copy, searched once (once more if that fails). Never raises: a failure is saved as failed."""
    job = ("repeat", 0)
    try:
        folder.mkdir(parents=True, exist_ok=True)
        if "failed" in read_copy(folder, job):
            book, fit = to_book(text)
            run_jobs([job], book, how, folder, min(workers, 1))
            r = {**read_copy(folder, job), "text fit to the page list": fit}
            (folder / file_of(job)).write_text(json.dumps(r), encoding="utf-8")
        return read_copy(folder, job)
    except Exception as e:                                        # noqa: BLE001
        return failed(type(e).__name__)


def verdicts(summary, folder, repeat):
    """Both styles. Never raises: if the main copy or the second copy failed, or anything goes wrong here, the verdict is "cannot tell" with why."""
    if summary.get("main copy failed"):
        return {s: {"verdict": "cannot tell", "why cannot tell": [f"the main copy failed ({summary['main copy failed']}); the run ended there"]} for s in "AB"}
    out = {}
    for s in "AB":
        try:
            got = load(folder, summary["counts"])
            if s not in got[("main", 0)]["styles"]:
                out[s] = {"verdict": "cannot tell", "why cannot tell": ["the main copy has no result for this style"]}
                continue
            reasons = []
            if repeat is None or "failed" in repeat:
                reasons.append(f"the second typed copy failed ({(repeat or {}).get('failed', 'not searched')})")
            extra = summary["styles"].get(s, {})
            reasons += [f"{k}: {extra[k]}" for k in ("no score", "table check failed", "dealt again failed") if k in extra]
            out[s] = verdict(s, got, repeat, summary["dealt"].get(s, []), summary["counts"], reasons=reasons)
            out[s]["failed copies"] = summary.get("failed copies", [])
            out[s]["outside checks (never raise a verdict)"] = {k: v for k, v in extra.items() if k in ("margin check", KEY_116V)}
        except Exception as e:                                    # noqa: BLE001
            out[s] = {"verdict": "cannot tell", "why cannot tell": [f"the verdict could not be worked out ({type(e).__name__})"]}
    return out


# ---------------------------------------------------------------- rehearsal on made-up books

def standin(name):
    return ks2.load(sorted(k3.P.glob(f"{name}.json.gz"))[0])


def madeup_pieces(d):
    """A stand-in, stripped of everything its maker wrote down, as 'a text'; its margin pages; a made-up line in place of 116v line 3."""
    bare = {"seed": d["seed"], "lines": d["lines"]}
    text = text_of_madeup(bare)
    margin = {name: [ws for p, _n, kind, _o, ws in text["rows"] if p == "f" + name and kind[:1] == "P" and ws] for name in MARGIN_PAGE.values()}
    rows = [(p, text["pages"][p], ws, o) for p, _n, kind, o, ws in text["rows"] if kind[:1] == "P"]
    for name in margin:                                           # 49v is not in the page list, so made-up books have no such page:
        if len(margin[name]) != r66.LINES[name]:                  # a run of lines of the right style stands in, as in rounds 66 and 67
            margin[name] = r66.page_lines(rows, name, random.Random(f"round 65 made-up margin {name} {d['seed']}"))
    line116 = next(ws for p, n, kind, _o, ws in text["rows"] if (p, n) == ("f116r", "3"))
    return bare, text, margin, line116


def rehearse(workers=1, tries=None):
    how = dict(k3.SET)
    if tries:                                                     # cut down through the search's own settings argument; nothing else changes
        how.update(tries=tries, **{"parts tries": max(1, round(tries * k3.SET["parts tries"] / k3.SET["tries"]))})
    how = {k: list(v) if isinstance(v, tuple) else v for k, v in how.items()}
    report = {"cut down": tries is not None, "settings": how, "counts": REHEARSAL_COUNTS, "code": marks_of_code(), "stand-ins": {}}
    for label, name in STANDINS.items():
        d = standin(name)
        bare, text, margin, line116 = madeup_pieces(d)
        folder = OUT / "rehearsal" / label.replace(" ", "_")
        summary = stage_main(text, margin, line116, how, folder, REHEARSAL_COUNTS, workers)
        repeat = stage_repeat(text_of_madeup(k3.typist(bare, .02)), how, folder, workers)
        said = verdicts(summary, folder, repeat)
        truth = d.get("how", {})
        report["stand-ins"][label] = {"file": name, "true reading": f"{truth['carrier']} ltr forward" if "carrier" in truth else "no message",
                                      "verdicts": said, "seconds": sum(json.loads(p.read_text(encoding="utf-8")).get("seconds", 0) for p in folder.glob("*.json"))}
        (folder / "summary.json").write_text(json.dumps({k: v for k, v in summary.items() if k != "dealt"}, indent=1), encoding="utf-8")
    (OUT / "rehearsal.json").write_text(json.dumps(report, indent=1), encoding="utf-8")
    show()


def show():
    r = json.loads((OUT / "rehearsal.json").read_text(encoding="utf-8"))
    print("CUT DOWN" if r["cut down"] else "full settings", "| tries", r["settings"]["tries"], "| parts tries", r["settings"]["parts tries"], "| counts", r["counts"])
    for label, x in r["stand-ins"].items():
        print(f"{label} ({x['file']}; true: {x['true reading']}; {round(x['seconds'] / 60)} min)")
        for s, v in x["verdicts"].items():
            if "lead tests" not in v:
                print(f"   {s}: {v['verdict']} {v.get('why cannot tell')}")
                continue
            print(f"   {s}: {v['verdict']:11} answer {v['answer']:24} aside {v['set-aside score']} | thrown {v['thrown out, the answer']} | "
                  f"tests {[int(t) for t in v['lead tests'].values()]} | empty top {v['empty copies']['highest (harsh: any of 24 readings)']} "
                  f"| dealt top {v['dealt again']['highest']} | failed copies {len(v.get('failed copies', []))} | why {v['why cannot tell']} | planted half {v['planted']['half']['found']}/{v['planted']['half']['of']} "
                  f"quarter {v['planted']['quarter']['found']}/{v['planted']['quarter']['of']} | repeat {v['second typed copy']}")


def time_one():
    """One search of one stand-in copy with the full frozen settings."""
    bare, text, _m, _l = madeup_pieces(standin(STANDINS["no message"]))
    book, _fit = to_book(text)
    t = time.time()
    r, _ = search(book, k3.Tools(), k3.SET)
    print(f"one full search: {round(time.time() - t)} seconds; by style:", {s: round(sum(v["seconds"] for v in x["tried"].values())) for s, x in r["styles"].items()})


# ---------------------------------------------------------------- the real run

def marks_of_code():
    h = lambda f: hashlib.sha256(Path(f).read_bytes()).hexdigest()  # noqa: E731
    return {"this program": h(__file__), "the search (python)": h(k3.__file__), "the search (rust)": h(k3.RUST), "the margin check": h(r67.__file__)}


def problems():
    """Why the real run may not start. Empty when it may."""
    bad = []
    marks, (_names, aside_mark) = marks_of_code(), aside_list()
    for plan, plan_id, must in ((PLAN, "ROUND65", [*marks.values(), aside_mark]), (REPEAT_PLAN, "ROUND65-REPEAT", [marks["this program"]])):
        path = ROOT / plan
        if not path.is_file():
            bad.append(f"{plan} is not there: the plan must be published first")
            continue
        text = path.read_text(encoding="utf-8")
        bad += [f"{plan} does not hold the line '{w}'" for w in ("Status: published", f"Plan id: {plan_id}", f"Seed: {SEED}") if w not in text.splitlines()]
        bad += [f"{plan} does not hold the fingerprint {v[:12]}..." for v in must if v not in text]
    if (ROOT / PLAN).is_file() and (ROOT / REPEAT_PLAN).is_file():
        main = hashlib.sha256((ROOT / PLAN).read_bytes()).hexdigest()
        if main not in (ROOT / REPEAT_PLAN).read_text(encoding="utf-8"):
            bad.append(f"{REPEAT_PLAN} does not hold the fingerprint of {PLAN}")
    proof = OUT / "rehearsal.json"
    if not proof.is_file() or json.loads(proof.read_text(encoding="utf-8"))["code"] != marks:
        bad.append("the rehearsal on made-up books was not made with this program")
    return bad


def real_stage(plan, reads, take):
    """The only place the manuscript is read. take(pages) turns the door's pages into what the round needs, inside the open run."""
    import book
    import runlog
    with runlog.start(kind="test", plan=plan, seed=SEED, real=True, reads=reads) as run:
        got = take(book.read(purpose="test", why=plan, **reads), run)
    return got


def from_door(pages):
    """The door's pages -> 'a text', the margin pages, 116v line 3. Nothing is printed or saved."""
    text = {"pages": {p.name: p.language or "A" for p in pages},
            "rows": [(p.name, str(l.number), l.kind, bool(l.starts_paragraph), list(l.words)) for p in pages for l in p.lines]}
    margin = {name: [list(l.words) for p in pages if p.name == "f" + name for l in p.lines if l.kind[:1] == "P" and l.words] for name in MARGIN_PAGE.values()}
    line116 = next((list(l.words) for p in pages if p.name == LINE_116V[0] for l in p.lines if str(l.number) == LINE_116V[1]), [])
    return text, margin, line116


def save_result(run, path, obj):
    """Write a result file and name it to the run. Never overwrites: a name already taken gets -2, -3 ..."""
    k, target = 1, path
    while target.exists():
        k += 1
        target = path.with_name(f"{path.stem}-{k}{path.suffix}")
    target.parent.mkdir(parents=True, exist_ok=True)
    run.result(target)
    with target.open("x", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, indent=1)
    return target


def real(workers=3):
    bad = problems()
    if bad:
        raise SystemExit("refused: " + "; ".join(bad))
    how = {k: list(v) if isinstance(v, tuple) else v for k, v in k3.SET.items()}
    main_folder, summary_path = REAL / "zl3b", REAL / "zl3b-summary.json"

    def take_main(pages, run):
        try:
            text, margin, line116 = from_door(pages)
            del pages[:]
            summary = stage_main(text, margin, line116, how, main_folder, COUNTS, max(1, workers))
        except Exception as e:                                    # noqa: BLE001
            summary = {"main copy failed": type(e).__name__, "counts": COUNTS, "styles": {}, "dealt": {}}
        save_result(run, summary_path, summary)
        for p in sorted(main_folder.glob("*.json")):
            run.result(p)
        run.counted_tests, run.reported_figures = 0, len(jobs(COUNTS))
        if summary.get("main copy failed"):                       # the run ends here, and still says so
            said = verdicts(summary, main_folder, None)
            save_result(run, REAL / "verdicts.json", {"plans": [PLAN], "verdicts": said})
            run.counted_tests, run.verdicts = 2, {s: v["verdict"] for s, v in said.items()}
        return summary

    if not summary_path.exists():                                  # the main copy and every control, under ROUND65-PLAN.md
        real_stage(PLAN, READS_MAIN, take_main)
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    if summary.get("main copy failed"):
        print(json.dumps({s: "cannot tell" for s in "AB"}), "| the main copy failed:", summary["main copy failed"])
        return

    def take_repeat(pages, run):
        try:
            text, _m, _l = from_door(pages)
            del pages[:]
            repeat = stage_repeat(text, how, REAL / "it2a", max(1, workers))
        except Exception as e:                                    # noqa: BLE001
            repeat = failed(type(e).__name__)
        if (REAL / "it2a" / "repeat.json").exists():
            run.result(REAL / "it2a" / "repeat.json")
        said = verdicts(summary, main_folder, repeat)
        save_result(run, REAL / "verdicts.json", {"plans": [PLAN, REPEAT_PLAN], "verdicts": said})
        run.counted_tests, run.reported_figures = 2, 2 * 12
        run.verdicts = {s: v["verdict"] for s, v in said.items()}
        return run.verdicts

    print(json.dumps(real_stage(REPEAT_PLAN, READS_REPEAT, take_repeat), indent=1))


def option(a, name, default):
    return type(default)(a[a.index(name) + 1]) if name in a else default


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["pages"]:
        pages()
    elif a[:1] == ["--real"]:
        real(option(a, "--workers", 3))
    elif a[:2] == ["--made-up", "rehearse"]:
        rehearse(option(a, "--workers", 1), option(a, "--tries", 0) or None)
    elif a[:2] == ["--made-up", "show"]:
        show()
    elif a[:2] == ["--made-up", "time"]:
        time_one()
    else:
        raise SystemExit(__doc__)
