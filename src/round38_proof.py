"""Round 38, the proof: the frozen finder on books that arrive as the manuscript does, typed twice, with gaps.

    python -I src/round38_proof.py 0          # about two hours with 1 process; writes results/round38/books_0.jsonl
    python -I src/round38_proof.py 1          # the same on other books: the rule was chosen on set 0 and is checked on set 1
    python -I src/round38_proof.py summary    # writes results/round38/proof.json

Two sets of about 160 of the 480 sealed books of Round 36 (every third one), whose answers are open since the finder was graded. Each is typed by two
typists who make mistakes (the typist of Round 34: 3 signs, 3 spaces and 3 paragraph marks in 100). Then 1 word in 100 is made
unreadable and the 4 sealed leaves are taken out. No page of the manuscript is read. Nothing in the finder is changed.
"""
import json
import random
import sys
from collections import Counter, defaultdict
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import round34_books as rb  # noqa: E402
import round36_finder as fd  # noqa: E402
import round38_core as core  # noqa: E402

ROOT = fd.ROOT
OUT, BOOKS = ROOT / "results/round38/proof.json", [ROOT / f"results/round38/books_{k}.jsonl" for k in (0, 1)]
RATES, UNREAD = (.03, .03, .03), .01
WORKERS = 1


def copy(name, typist):
    rows = (fd.SEALED / f"{name}.tsv").read_text(encoding="utf-8").splitlines()
    pages = rb.typed({(a, b): c.split(" ") for a, b, c in (r.split("\t") for r in rows)}, RATES, f"{name} {typist}")
    rng = random.Random(f"unreadable {name}")
    for p in pages:
        for l in p.lines:
            l.words = ["?" if rng.random() < UNREAD else w for w in l.words]
    return pages


def one(name):
    return {"book": name, "copies": [core.look(copy(name, t), f"{name} {t}") for t in ("first", "second")]}


def truth():
    return {a["book"]: a for a in fd.read_lines(ROOT / "data/round36_answers/answers.jsonl")}


def make(part):
    # every third book of each kind, so that all kinds are there. Part 1 starts at the second book
    kinds = defaultdict(list)
    for b, a in sorted(truth().items()):
        kinds[fd.label(a)].append(b)
    names = [b for bs in kinds.values() for b in bs[part::3]]
    done = [g["book"] for g in fd.read_lines(BOOKS[part])] if BOOKS[part].exists() else []
    assert done == names[:len(done)], "the saved books are not the start of this list"
    with Pool(WORKERS) as pool, BOOKS[part].open("a", encoding="utf-8", newline="\n") as f:       # carries on after a stop
        for k, got in enumerate(pool.imap(one, names[len(done):]), len(done)):
            f.write(json.dumps(got) + "\n")
            f.flush()
            if k % 20 == 0:
                print(k, "of", len(names), flush=True)


def summary(part):
    ans, clean = truth(), {g["book"]: g for g in json.loads((fd.OUT / "sealed_answers.json").read_text(encoding="utf-8"))}
    got, kinds = fd.read_lines(BOOKS[part]), defaultdict(Counter)
    total = {True: Counter(), False: Counter()}
    alike, wrong = 0, []
    for g in got:
        a, v = ans[g["book"]], core.together(*g["copies"])
        kinds[("message: " if a["message"] else "no message: ") + fd.label(a)][v] += 1
        total[a["message"]][v] += 1
        alike += g["copies"][0]["answer"] == g["copies"][1]["answer"]
        if (v == "lead") != a["message"] and v != "cannot tell":
            wrong.append([fd.label(a), v, *[(c["score from"], c["score"], c["best channel"]) for c in g["copies"]]])
    out = {"books": len(got), "with a message": dict(total[True]), "with no message": dict(total[False]),
           "both copies get the same answer": alike, "one clean copy, same books": {str(m): dict(Counter(clean[g["book"]]["answer"] for g in got if ans[g["book"]]["message"] == m)) for m in (True, False)},  "kinds": {k: dict(v) for k, v in sorted(kinds.items())}, "wrong": wrong,
           "flagged as unlike the training books": sum(any(c["outside what I was trained on"] for c in g["copies"]) for g in got),
           "area, first copy": fd.area([g["copies"][0]["score"] for g in got if ans[g["book"]]["message"]], [g["copies"][0]["score"] for g in got if not ans[g["book"]]["message"]])}
    return out


if __name__ == "__main__":
    if sys.argv[1] == "summary":
        both = {"set 0, the rule was chosen here": summary(0), "set 1, checked here": summary(1)}
        OUT.write_text(json.dumps(both, indent=1) + "\n", encoding="utf-8", newline="\n")
        print(json.dumps(both, indent=1))
    else:
        make(int(sys.argv[1]))
