"""Round 47, the proof on made-up line starts. No page of the manuscript is read.

    python -I src/round47_proof.py try        # the books the marks are set on
    python -I src/round47_proof.py check      # other seeds and other old texts
    python -I src/round47_proof.py summary    # results/round47/marks.json and proof.json

Marks, by rules fixed before the "try" books were summed up:
  lead   for each measure, the worst kind of writer with no message: 99.5 of 100 of its books stay under the mark
  low    2.5 of 100 books of the covered kinds fall under it, and it is never above the lead mark. A kind is covered when 9 in 10
         of its "try" books are a lead
"""
import json
import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round47_books as b  # noqa: E402
import round47_core as c  # noqa: E402

OUT = b.ROOT / "results/round47"
KINDS = {**{f"no message: {k}": v for k, v in b.NONE.items()}, **{f"fool: {k}": v for k, v in b.FOOLS.items()}, **{f"message: {k}": v for k, v in b.SOME.items()}}
MANY = {"no message": 200, "fool": 60, "message": 60}
READ = ("OVER", "ALL", *c.PAIRS)


def one(job):
    part, kind, i = job
    seed = [47, part == "check", list(KINDS).index(kind), i]
    rng = np.random.default_rng(seed)
    if kind.startswith("message"):
        s = b.message(b.TEXTS[part][i % 4], rng, **KINDS[kind])
    else:
        s = b.writer(rng, **KINDS[kind])
    return {"kind": kind, "i": i} | {k: round(v, 3) for k, v in c.look(s, np.random.default_rng([*seed, 1])).items()}


def make(part):
    jobs = [(part, k, i) for k in KINDS for i in range(MANY[k.split(":")[0]])]
    OUT.mkdir(parents=True, exist_ok=True)
    with Pool(3) as pool, (OUT / f"books_{part}.jsonl").open("x", encoding="utf-8", newline="\n") as f:
        for n, got in enumerate(pool.imap(one, jobs, chunksize=4)):
            f.write(json.dumps(got) + "\n")
            if n % 500 == 0:
                print(n, "of", len(jobs), flush=True)


def books(part):
    return [json.loads(l) for l in (OUT / f"books_{part}.jsonl").read_text(encoding="utf-8").splitlines()]


def summary():
    kinds = {k: [g for g in books("try") if g["kind"] == k] for k in KINDS}
    lead = {m: round(max(float(np.quantile([g[m] for g in v], .995)) for k, v in kinds.items() if k.startswith("no message")), 2) for m in READ}
    marks = {"lead": lead, "low": lead}
    marks["covered"] = [k for k, v in kinds.items() if k.startswith("message") and np.mean([c.verdict(g, marks) == "lead" for g in v]) >= .9]
    rows = [g for k in marks["covered"] for g in kinds[k] if not any(g[m] >= lead[m] for m in c.PAIRS)]
    marks["low"] = {m: round(min(lead[m], float(np.quantile([g[m] for g in rows], .025))), 2) for m in ("OVER", "ALL")} | {m: lead[m] for m in c.PAIRS}
    (OUT / "marks.json").write_text(json.dumps(marks, indent=1) + "\n", encoding="utf-8", newline="\n")
    out = {}
    for part in ("try", "check"):
        got = books(part)
        out[part] = {k: dict(Counter(c.verdict(g, marks) for g in got if g["kind"] == k)) | {m: [round(float(np.quantile([g[m] for g in got if g["kind"] == k], q)), 1) for q in (.05, .5, .95)] for m in READ}
                     for k in KINDS}
    (OUT / "proof.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(marks, indent=1))
    for k in KINDS:
        print(f"{k:75}", *[" / ".join(f"{out[p][k].get(v, 0):3}" for v in ("lead", "cannot tell", "nothing")) + f"  ALL {out[p][k]['ALL']}  |" for p in out])


if __name__ == "__main__":
    summary() if sys.argv[1] == "summary" else make(sys.argv[1])
