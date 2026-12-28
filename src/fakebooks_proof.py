"""Round 29, step 2: prove the scoring program on known books only.

    cd C:/projects/voynich
    python -I src/fakebooks_proof.py            # -> results/round29_proof.json

1. The wrapper gives the recorded values on the recorded made-up books of the two held-back plans. Those books are open
   pages dealt out again, so their pages are read here through src/book.py (open pages only).
2. The two known books give the values on record for them (the Latin book: line starts; our line maker: the tie).
3. The page shape is the one the held-back runs measured: same pairs, paragraphs, recipe words and sheets.
4. The checks can fail: books with every word shuffled.
5. Which checks can be asked of a maker that wrote only part of the book, seen on our line maker cut to those pages.
No outside maker's book is opened. The lock is tried and must hold.
"""
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fakebooks_score as fs  # noqa: E402
import heldback2_core as h2  # noqa: E402
import heldback2_fake as f2  # noqa: E402
import heldback_fake as f1  # noqa: E402
import heldback_run as h1  # noqa: E402
import line_make2 as lm  # noqa: E402
import verbose_run as vr  # noqa: E402
from fakebooks_read import OUTSIDE, as_pages, load_book, split  # noqa: E402
from loader import ROOT, Line, Page, glyphs, held_back_leaves  # noqa: E402

RES = ROOT / "results"
WHY = "Round 29 proof: remake the recorded made-up books of the held-back plans from open pages"


def read(name):
    return json.loads((RES / name).read_text(encoding="utf-8"))


def close(a, b, eps=1e-9):
    return a == b or (a is not None and b is not None and abs(a - b) <= eps)


def give_pages(pages):
    """Hand the open pages to the two old programs, so that they do not load any themselves."""
    f1._OPEN = pages
    held = held_back_leaves()
    assert not any(p.leaf in held for p in pages)
    by_leaf, groups = defaultdict(list), defaultdict(list)
    for p in pages:
        by_leaf[p.leaf].append(p)
    for leaf, ps in by_leaf.items():
        labels = [(h2.group(p.section), p.language or "none") for p in ps]
        groups[max(sorted(set(labels)), key=labels.count)].append(leaf)
    f2._CACHE.update(pages=pages, table=h2.read_table(f2.TSV), facts=h2.leaf_facts(pages, glyphs), by_leaf=by_leaf,
                     groups=groups)


def recorded_books():
    out = {}
    # The set is dealt from the page names on record. (heldback_fake.fake_set breaks ties by the order of a Python set,
    # which changes from one start of Python to the next, so the same seed does not always give the same pages.)
    rec = read("heldback_fake_1.json")
    by_name = {p.name: p for p in f1.open_pages()}
    pages, was = [by_name[d["page"]] for d in rec["pages"]], rec["primary"]
    now = {"P3": h1.stat_linestarts(pages, h1.SHUFFLES, h1.rng_for("P3")),
           "P4": h1.stat_pagetail(pages, h1.SHUFFLES, h1.rng_for("P4"))}
    for k, r in now.items():
        out[f"first plan, made-up set 1, {k}"] = {"recorded": was[k]["value"], "now": r["value"],
                                                  "p recorded": was[k]["p"], "p now": r["p"],
                                                  "same": close(r["value"], was[k]["value"]) and close(r["p"], was[k]["p"])}
    for mode, seed in (("power", 3), ("null", 103)):
        rec = read(f"heldback2_fake_{mode}_{seed}.json")["results"]
        fresh, ref, table, late, _ = f2.build(seed, mode)
        keep, h2.LATE_SHEETS = h2.LATE_SHEETS, late
        got = h2.run_all(fresh, ref, table, glyphs, fs.SHUFFLES, fs.SEED2 + seed, tests=list(rec))
        h2.LATE_SHEETS = keep
        for t, r in got.items():
            out[f"second plan, {mode} set {seed}, {t}"] = {
                "recorded": rec[t]["statistic"], "now": r["statistic"], "p recorded": rec[t]["p"], "p now": r["p"],
                "same": close(r["statistic"], rec[t]["statistic"]) and close(r["p"], rec[t]["p"])}
    return h1.jsonable(out)


def bare_pages(rows, language):
    """rows: per page [(starts a paragraph, [words])] -> Page objects."""
    out = []
    for i, page in enumerate(rows):
        ls = [Line(f"m{i}", str(n), "P0", list(ws), ["."] * (len(ws) - 1), "", language, "", bool(s))
              for n, (s, ws) in enumerate(page) if ws]
        out.append(Page(f"m{i}", f"m{i}", "", "", "", language, "", ls))
    return out


def known_books(open_pages):
    out = {}
    rec = read("linestarts_texts.json")["latin_1484_travel poured into the book's lines (B)"]
    shape = [[(l.starts_paragraph, len(l.words)) for l in p.lines if l.kind[0] == "P" and l.words]
             for p in open_pages if p.language == "B"]
    text = (ROOT / "data/compare/latin_1484_travel.txt").read_text(encoding="utf-8").split()
    for name, words in (("letters one by one, as in the record", [w.replace("h", "ħ") for w in text]),
                        ("ch and sh as one sign, as in the frozen check", text)):
        it = iter(words)
        got = h1.stat_linestarts(bare_pages([[(s, [next(it) for _ in range(n)]) for s, n in pg] for pg in shape], "B"),
                                 h1.SHUFFLES, h1.rng_for("P3"))
        out[f"Latin, line starts, {name}"] = {"recorded": rec, "now": {k: got[k] for k in (
            "value", "pairs", "seen share", "expected share", "95% range", "p")}}
    half = set(json.loads((ROOT / "data/tie_split.json").read_text(encoding="utf-8"))["explore"])
    pages = [p for p in open_pages if p.leaf in half and p.language == "B" and any(l.kind[0] == "P" and l.words for l in p.lines)]
    tables, best = lm.learn(pages), read("line2_fit_B.json")["best"]["setting"]
    vals = []
    for s in range(vr.SEEDS):
        made = lm.make(best, tables, tables["shape"], seed=60000 + s)
        got = vr.full_text(made, seed=s)                            # the measuring call behind the record
        vals.append((round(got["M3"], 4), round(got["M4"], 4)))
    rec = read("line2_full_explore_B.json")["measures"]
    out["our line maker, the tie inside a line"] = {"recorded, low to high": rec["M3"]["made, low to high"], "now": [a for a, _ in vals]}
    out["our line maker, the tie across a line end"] = {"recorded, low to high": rec["M4"]["made, low to high"], "now": [b for _, b in vals]}
    return h1.jsonable(out)


def one_word(pages):
    """Paragraphs of 3+ lines with an ordinary last line, and how many of those lines hold one word (word counts only)."""
    n = one = 0
    for p in pages:
        cur = []
        for l in [l for l in p.lines if l.kind[0] == "P" and l.count]:
            cur.append(l)
            if l.ends_paragraph:
                if len(cur) >= 3 and l.kind == "P0":
                    n, one = n + 1, one + (l.count == 1)
                cur = []
    return {"paragraphs": n, "one word": one}


def shuffled(maker, seed):
    pages = load_book(maker, seed)
    words = [w for p in pages for l in p.lines for w in l.words]
    random.Random(29).shuffle(words)
    it = iter(words)
    return as_pages({(p.name, l.number): [next(it) for _ in l.words] for p in pages for l in p.lines})


def short(got, part=False):
    real, out = fs.fresh_page_values(), {}
    for h, r in got.items():
        out[h] = {"answer": fs.answer(h, r, part, real), "value": r.get("value", r.get("effect")), "p": r.get("p")}
        if h == "H1a":
            out[h]["partner ranks"] = [f"{s['fresh']}+{s['partner']}: {s['partner rank']} of {s['k']}" for s in r["sheets"]]
        for k in ("pairs", "choices kept", "size"):
            if k in r:
                out[h][k] = r[k]
    return out


def chance_of_sheet_rule(sizes):
    """How often random leaves would pass "partner first or second on at least 5 of 7 sheets"."""
    dist = [1.0]
    for k in sizes:
        q = 2 / k
        dist = [(dist[i] if i < len(dist) else 0) * (1 - q) + (dist[i - 1] * q if i else 0) for i in range(len(dist) + 1)]
    need = -(-5 * len(sizes) // 7)
    return round(sum(dist[need:]), 4)


def main():
    import book
    import runlog
    fs.check_frozen()
    with runlog.start(kind="exploration", seed=fs.SEED2, reason=WHY) as run:
        opened = book.read(purpose="exploration", why=WHY, pages="open", copy="ZL3b", line_kinds="all", loose_text=False,
                           spaces="split", give="words")
        give_pages(opened)
        shape = book.read(purpose="exploration", why=WHY, pages="all", copy="ZL3b", line_kinds="all", loose_text=False,
                          spaces="split", give="places")            # line lengths only, for the count of last lines
        out = {"1 recorded made-up books": recorded_books(), "2 known books against their records": known_books(opened)}
        print("steps 1 and 2 done", flush=True)
        real = fs.fresh_page_values()
        latin = fs.measure(load_book("latin", 1), list(fs.HABITS))
        out["3 page shape"] = {
            "line pairs": [real["P3"]["pairs"], latin["P3"]["pairs"]],
            "Currier B paragraphs": [real["T7"]["size"], latin["T7"]["size"]],
            "recipe words": [real["T8"]["size"], latin["T8"]["size"]],
            "sheets": [[(s["fresh"], s["partner"], s["k"]) for s in x["H1a"]["sheets"]] for x in (real, latin)],
            "ordinary last lines, whole book, from line lengths": one_word(shape),
            "ordinary last lines, record against Latin in our page shape (sealed leaves left out)": [read("paraend/kinds.json")["paragraphs_of_3_or_more_lines_by_kind_of_last_line"]["P0 (ordinary)"],
                                    fs.last_lines(load_book("latin", 1))]}
        out["3 scores of known books"] = {"latin/1": fs.score("latin", 1)["answers"], "latin/1 values": short(latin)}
        for s in range(1, 6):
            r = fs.score("linemaker2", s)
            out["3 scores of known books"][f"linemaker2/{s}"] = short(r["checks"])
            out["3 scores of known books"][f"linemaker2/{s} last lines"] = r["last lines (copied with the page shape, no pass possible)"]
        print("step 3 done", flush=True)
        out["4 every word shuffled"] = {m: short(fs.measure(shuffled(m, 1), list(fs.HABITS))) for m in ("linemaker2", "latin")}
        cut = {"even leaves (skribe_odd)": lambda p: int(p.leaf[1:].split("-")[0]) % 2 == 0,
               "Currier A plant pages of scribe 1, without f1 and f8 (markelov)":
                   lambda p: (p.section, p.language, p.hand) == ("herbal", "A", "1") and p.leaf not in ("f1", "f8")}
        out["5 what can be asked of part of a book"] = {
            n: short(fs.measure([p for p in load_book("linemaker2", 1) if f(p)], list(fs.HABITS), True), True)
            for n, f in cut.items()}
        ks = [s["k"] for s in real["H1a"]["sheets"]]
        out["chance of passing the sheet rule by luck"] = {"7 sheets": chance_of_sheet_rule(ks),
                                                           "the 5 plant sheets": chance_of_sheet_rule(ks[:5])}
        locked = []
        for m in OUTSIDE:
            try:
                fs.score(m, 1)
            except PermissionError:
                locked.append(m)
        out["the lock held for"] = locked
        path = RES / "round29_proof.json"
        path.write_text(json.dumps(h1.jsonable(out), indent=1, ensure_ascii=False), encoding="utf-8", newline="\n")
        run.result(path)
        print(json.dumps(h1.jsonable(out), indent=1, ensure_ascii=True))


if __name__ == "__main__":
    main()
