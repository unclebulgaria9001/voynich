"""Round 30, far word pairs: the proof, on made-up and ordinary books only. Never the manuscript.

    python -I src/round30_proof.py check     # the fast figure equals src/pairs_core.py's, and old scores come out again
    python -I src/round30_proof.py score     # every proof book -> results/round30/books.jsonl
    python -I src/round30_proof.py known     # a published cousin of this figure, on the proof books -> results/round30/known.json
    python -I src/round30_proof.py table     # zones by kind and the marks, by results/round30/rule.txt -> results/round30/proof.json

It prints and stores numbers and the names of kinds and ordinary books. No word of any book.
"""
import json
import os
import sys
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import pairs_core  # noqa: E402
import pairs_texts as pt  # noqa: E402
import returns_texts as rt  # noqa: E402
import round30_books as rb  # noqa: E402
import round30_core as core  # noqa: E402
from loader import ROOT  # noqa: E402

OUT = ROOT / "results/round30"
ROWS, TABLE = OUT / "books.jsonl", OUT / "proof.json"
RATES = (0.005, 0.01, 0.02, 0.05)
RECIPES = ("french_1393_recipes_menagier.txt", "czech_1877_recipes_trivaldova.txt")

FAIR = ["skribe whole", "our line maker", "our line maker, taught by made-up books", "fixed copier", "Timm-Schinner-like copier",
        "words drawn by how common they are", "outside word chain text", "outside wheel text", "word-shuffled book"]
REAL = ["real book", "real book, sheet habits", "real book, sheet habits, written sheet by sheet"]
FITS = ["writer who fits each word to the last, best of 2", "writer who fits each word to the last, best of 4"]
CODE = "word-for-word code"


def books(need):
    return [f.name for f in sorted((ROOT / "data/compare").glob("*.txt"))
            if not f.name.endswith(".train.txt") and len(rt.book_words(f.name)) >= need]


def jobs():
    pages = rb.shape()
    need = sum(sum(p["line_lengths"]) for p in pages)
    long = books(need)
    out = []
    for i, b in enumerate(long):
        half = "set" if i % 2 == 0 else "check"
        for kind in (REAL + ["real book, 25% filler", "real book, 50% filler", "real book, 75% filler", CODE,
                             "word code, 3 codes for each word", "shorthand, always the same", "shorthand, free",
                             "letter cipher, 3 groups for each letter", "Naibbe-like cipher (our build)", "Naibbe-like cipher, new tables for each sheet", "word-shuffled book"]):
            out.append((kind, b, i + 1, half))
    for s in range(1, 21):
        half = "set" if s % 2 else "check"
        for kind in FAIR[:-1]:
            if kind != "our line maker" or s <= 5:
                out.append((kind, "", s, half))
        for r in RATES:
            out.append((f"fixed copier, far runs at {100 * r:g}%", "", s, half))
            out.append((f"skribe whole, far runs laid over at {100 * r:g}%", "", s, half))
        out.append(("fixed copier, pet phrases at 1%", "", s, half))
        for n in (2, 4):                             # added after the rule was written, to find what else could give a lead
            out.append((f"writer who fits each word to the last, best of {n}", "", s, half))
        out.append(("writer who fits whole words, best of 4", "", s, half))
        out.append(("recipe book", RECIPES[s % 2], s, half))
        out.append(("dictionary with glosses", "", s, half))
        out.append(("bare word list", "", s, half))
        out.append(("skribe odd (part of the pages)", "", s, half))
        out.append(("markelov (part of the pages)", "", s, half))
        if s <= 5:
            out.append(("Naibbe cipher (Pliny)", "", s, half))
    out.append(("published copying sample (short)", "", 1, "set"))
    for i, b in enumerate(sorted(set(books(7000)) - set(long))):
        out.append(("real book, short", b, i + 1, "set" if i % 2 == 0 else "check"))
    return out


def make(kind, name, seed):
    """(pages, sheets, notes)"""
    pages = rb.shape()
    sheets = [p["sheet"] for p in pages]
    sizes = [sum(p["line_lengths"]) for p in pages]
    need = sum(sizes)
    note = {}

    def plain():
        return rb.pour(rb.stretch(name, need, 0.05), pages)
    if kind in ("skribe whole", "skribe odd (part of the pages)", "markelov (part of the pages)", "our line maker",
                "Naibbe cipher (Pliny)") or kind.startswith("skribe whole, far runs"):
        maker = {"skribe odd": "skribe_odd", "markelov (": "markelov", "our line m": "linemaker2", "Naibbe cip": "naibbe"}.get(
            kind[:10], "skribe_whole")
        made, sheets = rb.cut_book(rb.OLD if maker in ("linemaker2", "naibbe") else rb.NEW, maker, seed, pages)
        if "far runs" in kind:
            made, share = rb.plant_runs(made, seed, float(kind.split(" at ")[1][:-1]) / 100)
            note["share of words in copied runs"] = round(share, 4)
    elif kind == "our line maker, taught by made-up books":
        made, sheets = rb.taught_linemaker(pages, seed)
    elif kind == "real book" or kind == "real book, short":
        made = plain()
    elif kind == "real book, sheet habits":
        made = rt.plant_generic(plain(), sheets, 1.0, seed)[0]
    elif kind == "real book, sheet habits, written sheet by sheet":
        made = rt.plant_generic(rb.sheet_by_sheet(rb.stretch(name, need, 0.05), pages), sheets, 1.0, seed)[0]
    elif "% filler" in kind:
        made = pt.thin(plain(), int(kind.split()[2][:-1]) / 100, seed)
    elif kind == CODE:
        made = rb.word_code(plain(), seed, 1)
    elif kind == "word code, 3 codes for each word":
        made = rb.word_code(plain(), seed, 3)
    elif kind.startswith("shorthand"):
        made = rb.shorthand(plain(), seed, "free" in kind)
    elif kind.startswith("letter cipher"):
        made = rt.homophonic(plain(), seed)
    elif kind.startswith("Naibbe-like"):
        words = rt.book_words(name)
        made = rb.naibbe_like(words[len(words) // 20 if len(words) > 40000 else 0:], pages, seed, "new tables" in kind)
    elif kind == "word-shuffled book":
        made = rb.pour(rb.shuffled_words(rb.stretch(name, need, 0.05), seed), pages)
    elif kind == "recipe book":
        made = rb.pour(rb.stretch(name, need, (seed - 1) // 2 / 9), pages)
    elif kind in ("dictionary with glosses", "bare word list"):
        import lists_make
        entries = lists_make.glossary_all()
        words = [w for e in entries for w in (e if "gloss" in kind else e[:1])]
        at = int((seed - 1) / 19 * max(0, len(words) - need))
        made = rb.pour(words[at:at + need], pages)
    elif kind == "published copying sample (short)":
        text = (ROOT / "data/timm_schinner/generated_text.txt").read_text(encoding="utf-8")
        made = rb.pour([w for l in text.splitlines() if l.strip() and not l.startswith("#") for w in l.split()], pages)
    elif kind.startswith("fixed copier, pet"):
        made = rb.pet_phrases(pages, seed, 0.01)
    elif kind.startswith("writer who fits"):
        made = rb.fitting_writer(pages, seed, int(kind[-1]), "whole" in kind)
    elif kind.startswith("fixed copier"):
        made = rb.copier(pages, seed, float(kind.split(" at ")[1][:-1]) / 100 if " at " in kind else 0.0)
    elif kind == "Timm-Schinner-like copier":
        made = pt.ts_like(pages, seed)
    elif kind.startswith("words drawn"):
        made = rt.freqmatch(sizes, seed)
    elif kind.startswith("outside"):               # 20 starting places in one text of 200,000 words: about 7 do not overlap
        words = [w for p in rt.outside("markov" if "chain" in kind else "volvelle", [200000], 0) for w in p]
        at = int((seed - 1) / 19 * (len(words) - need))
        made = rb.pour(words[at:at + need], pages)
    else:
        raise ValueError(kind)
    return made, sheets[:len(made)], note


def work(job):
    kind, name, seed, half = job
    made, sheets, note = make(kind, name, seed)
    return {"kind": kind, "book": name, "seed": seed, "half": half, **note, **core.score(made, sheets)}


def score_all():
    """Score every book that is not in books.jsonl yet, so a stopped run can go on."""
    OUT.mkdir(parents=True, exist_ok=True)
    done = {(r["kind"], r["book"], r["seed"]) for r in map(json.loads, ROWS.read_text(encoding="utf-8").splitlines())} if ROWS.exists() else set()
    todo = [j for j in jobs() if j[:3] not in done]
    with Pool(12) as pool, ROWS.open("a", encoding="utf-8", newline="\n") as f:
        for i, row in enumerate(pool.imap(work, todo), 1):
            f.write(json.dumps(row) + "\n")
            f.flush()
            if i % 100 == 0:
                print(i, "of", len(todo), flush=True)
    print("books scored now:", len(todo), flush=True)


def check():
    import numpy as np
    pages = rb.shape()
    out = {}
    for kind, name in (("real book", "latin_1484_travel.txt"), ("skribe whole", ""), ("fixed copier", "")):
        made, sheets, _ = make(kind, name, 1)
        t, b = pairs_core.Text(made, sheets), core.Book(made, sheets)
        rng = np.random.default_rng(1)
        same = [pairs_core.figures(t)["tokens"] == b.count(b.word)]
        for _ in range(3):
            s = pairs_core.shuffle_class(t, rng)
            same.append(pairs_core.figures(t, s)["tokens"] == b.count(np.concatenate(s)))
        s = b.shuffled(rng)                         # the shuffle keeps each word on its page and each first and last sign in place
        ends = [(b.names[x][0], b.names[x][-1]) == (b.names[y][0], b.names[y][-1]) for x, y in zip(s, b.word)]
        kept = all(sorted(s[b.page == k]) == sorted(b.word[b.page == k]) for k in range(b.P))
        out[kind] = {"same count as pairs_core, of 4": sum(same), "shuffle keeps ends": all(ends), "shuffle keeps pages": bool(kept)}
    old = {r["name"]: r for r in map(json.loads, (ROOT / "results/pairs/proof_all.jsonl").read_text().splitlines())
           if r.get("maker") == "book" and "skipped" not in r}
    sizes, sheets, same, off = [sum(p["line_lengths"]) for p in pages], [p["sheet"] for p in pages], 0, []
    for name, r in old.items():
        b = core.Book(rt.book(name, sizes), sheets)
        got = core.against_shuffle(b, 1, 20, 1)
        same += got["count"] == r["tokens"]
        off.append(abs(got["shuffled count"] / r["tokens shuffle mean"] - 1))
    out["the first proof's real books"] = {"books": len(old), "same count": same, "shuffled count differs by at most": round(max(off), 4)}
    print(json.dumps(out, indent=1))
    (OUT / "check.json").write_text(json.dumps(out, indent=1), encoding="utf-8", newline="\n")


# ------------------------------------------------------------------------------------------------ zones and marks
def share(xs, test):
    return sum(map(test, xs)) / len(xs)


def table():
    rows = [json.loads(l) for l in ROWS.read_text(encoding="utf-8").splitlines()]
    by = defaultdict(lambda: {"set": [], "check": []})
    for r in rows:
        by[r["kind"]][r["half"]].append(r)

    def scores(kind, half=None, which="score"):
        return [r[which] for h in ("set", "check") if half in (None, h) for r in by[kind][h]]

    def reach(kinds, mark, half, which="score", most=0.05):          # kinds where more than 1 in 20 books reach the mark
        return [k for k in kinds if share(scores(k, half, which), lambda x: x >= mark) > most]

    def leads(kind, half, harder):
        return share([r for r in by[kind][half]], lambda r: r["score"] >= core.LEAD and r["harder score"] >= harder)
    harder = next(m for m in range(1, 99) if not reach(FAIR + FITS, m, "set", "harder score"))
    halves = {}
    for h in ("set", "check"):
        halves[h] = {
            "fair kinds that reach 12.4 in over 1 in 20 books": reach(FAIR, core.LEAD, h),
            "fitting writers that do": reach(FITS, core.LEAD, h),
            "fair kinds and fitting writers that lead on both marks in over 1 in 20": [k for k in FAIR + FITS if leads(k, h, harder) > 0.05],
            "real kinds that lead on both marks in under 19 in 20": [k for k in REAL if leads(k, h, harder) < 0.95],
            "fair kinds at 5.3 or less in under 19 in 20": [k for k in FAIR if share(scores(k, h), lambda x: x <= core.NOTHING) < 0.95],
            "real kinds or word codes at 5.3 or less in over 1 in 20": [k for k in REAL + [CODE] if share(scores(k, h), lambda x: x <= core.NOTHING) > 0.05]}
    kinds = {}
    for k in by:
        rs = by[k]["set"] + by[k]["check"]
        x, y, said = sorted(scores(k)), sorted(scores(k, which="harder score")), [core.verdict(r["score"], r["harder score"]) for r in rs]
        kinds[k] = {"books": len(rs), "words": [min(r["words"] for r in rs), max(r["words"] for r in rs)],
                    "score, lowest, middle, highest": [round(v, 1) for v in (x[0], x[len(x) // 2], x[-1])],
                    "harder score, lowest, middle, highest": [round(v, 1) for v in (y[0], y[len(y) // 2], y[-1])],
                    **{v: said.count(v) for v in ("nothing", "cannot tell", "lead")},
                    "at 12.4 or more on the first score": sum(v >= core.LEAD for v in x)}
        extra = [r["share of words in copied runs"] for r in rs if "share of words in copied runs" in r]
        if extra:
            kinds[k]["share of words in copied runs"] = round(sum(extra) / len(extra), 4)
    out = {"marks": {"nothing, at or below": core.NOTHING, "lead, at or above": core.LEAD, "harder mark in the program": core.HARDER,
                     "harder mark by the rule (set half)": harder}, "by half": halves, "kinds": kinds}
    TABLE.write_text(json.dumps(out, indent=1), encoding="utf-8", newline="\n")
    print(json.dumps({k: v for k, v in out.items() if k != "kinds"}, indent=1))
    for k, v in kinds.items():
        print(f"{k[:52]:52} n{v['books']:3} {v['score, lowest, middle, highest']} {v['harder score, lowest, middle, highest']}"
              f"  nothing {v['nothing']:2} cannot {v['cannot tell']:2} lead {v['lead']:2}  {v.get('share of words in copied runs', '')}")


# ------------------------------------------------------------------------------------------------ what is already known
KNOWN_KINDS = ("real book", "real book, 25% filler", "real book, 50% filler", "real book, 75% filler", "word-shuffled book",
               "Naibbe cipher (Pliny)", "Naibbe-like cipher (our build)", "letter cipher, 3 groups for each letter", "fixed copier",
               "fixed copier, far runs at 1%", "fixed copier, far runs at 2%", "fixed copier, far runs at 5%")


def cousin(job):
    """Measure M9 of src/measures.py (do pairs that share a line in one set of ten-page blocks share one in the others?)."""
    import numpy as np
    import measures
    kind, name, seed, _ = job
    made, _, _ = make(kind, name, seed)
    pages = []
    for words, p in zip(made, rb.shape(), strict=True):
        at, lines = 0, []
        for n in p["line_lengths"]:
            lines.append(words[at:at + n])
            at += n
        pages.append(lines)
    return {"kind": kind, "book": name, "seed": seed,
            "M9": round(float(measures.from_words(pages).m9(np.random.default_rng(1), 50)), 4)}


def known():
    todo = [j for j in jobs() if j[0] in KNOWN_KINDS and j[2] <= 29]
    with Pool(10) as pool:
        got = pool.map(cousin, todo, chunksize=1)
    scores = {(r["kind"], r["book"], r["seed"]): r["score"] for r in map(json.loads, ROWS.read_text(encoding="utf-8").splitlines())}
    for r in got:
        r["score"] = scores[r["kind"], r["book"], r["seed"]]
    kinds = {}
    for k in KNOWN_KINDS:
        x = sorted(r["M9"] for r in got if r["kind"] == k)
        kinds[k] = {"books": len(x), "M9 lowest, middle, highest": [x[0], x[len(x) // 2], x[-1]]}
    (OUT / "known.json").write_text(json.dumps({"kinds": kinds, "books": got}, indent=1), encoding="utf-8", newline="\n")
    print(json.dumps(kinds, indent=1))


if __name__ == "__main__":
    {"check": check, "known": known, "score": score_all, "table": table}[sys.argv[1]]()
