"""Round 67: is the margin sign on 49v and 66r the answer for its line, a worked example? Proved on made-up pages first.

    python -X utf8 -I src/round67_margin.py --made-up SET          # SET = dev or proof -> work/par/r67/SET.jsonl (restart safe, one process)
    python -X utf8 -I src/round67_margin.py --made-up show SET     # planted cases found, false alarms -> work/par/r67/SET.json
    python -X utf8 -I src/round67_margin.py --real                 # the one real run. Refuses unless ROUND67-PLAN.md is published

Test A (run on the manuscript): one word of each line (the first, the second or the last) carries a letter in one part of the word (a cut of
round63_keysearch3: core, ends, whole word, tail), and the margin sign names that letter. Then lines with the same margin sign share that part more
often than lines with other signs. Score: pairs of lines with the same margin sign and the same part. The 12 tries of a page (3 places x 4 cuts) are
put on one scale with shuffled columns, and the best of the 12 is compared with the best of the 12 in each shuffle. So the 12 tries are paid for.

Test B (a rule for later, never run here): if the key search returns a table, read the chosen word of each line with it. Do lines with the same
margin sign get the same letter more than in shuffled columns? check_table() below is that check; the plan fixes its marks.
"""
import gzip
import hashlib
import json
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
import round63_keysearch3 as k3  # noqa: E402
import round66_keypages as r66  # noqa: E402   the sequences, their lines, the made-up page helpers; nothing in it is changed or run here

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "work/par/r67"
PLAN = "ROUND67-PLAN.md"
SEED = 20261267
PLACES = ("first word", "second word", "last word")
CUTS = ("core", "ends", "word", "tail")
PAGES = ("49v", "66r")
P_MARK = 0.005             # test A, for each page: two pages, so about 1 chance in 100 of any false lead
POWER_MARK = 0.8           # "nothing" only where at least this share of the planted cases (one spelling a letter) was found
DEALS = 2999
B_MARK, B_LINES = 0.005, 8  # test B, for each page: chance mark, and at least this many lines agreeing beyond the first of each margin sign


def word_at(ws, place):
    if not ws or (place == "second word" and len(ws) < 2):
        return None
    return ws[{"first word": 0, "second word": 1, "last word": -1}[place]]


def parts(lines, place, cut):
    """The word part of each line at one place under one cut; None where the line has no such word."""
    return [None if (w := word_at(ws, place)) is None else k3.cut_of(w, cut) for ws in lines]


def same(xs):
    """Lines x lines: 1 where both lines have the same part (and have one at all), above the diagonal only."""
    n = len(xs)
    m = np.array([[i < j and xs[i] is not None and xs[i] == xs[j] for j in range(n)] for i in range(n)], dtype=float)
    return m


def onehot(labels):
    names = sorted(set(labels))
    return np.array([[x == y for y in names] for x in labels], dtype=float)


def deals(labels, k, g):
    """k shuffled columns, each as lines x signs."""
    H = onehot(labels)
    return np.stack([H[g.permutation(len(labels))] for _ in range(k)])


def test_a(lines, labels, rng):
    """-> chance that a shuffled column does as well, the shuffles made, and the best try."""
    tries = [(p, c) for p in PLACES for c in CUTS]
    M = np.stack([same(parts(lines, p, c)) for p, c in tries])                 # tries x lines x lines
    g = np.random.default_rng(rng.getrandbits(64))
    score = lambda D: np.einsum("dnk,tnm,dmk->dt", D, M, D)  # noqa: E731
    trial = score(deals(labels, 2000, g))
    mean, sd = trial.mean(0), trial.std(0)
    sd = np.where(sd < 1e-9, np.inf, sd)                                       # a try with no shared parts at all says nothing
    z = lambda D: ((score(D) - mean) / sd).max(1)  # noqa: E731
    real = (score(onehot(labels)[None]) - mean) / sd
    p, made = r66.early(float(real.max()), lambda k: z(deals(labels, k, g)), DEALS)
    return {"p": p, "deals": made, "best try": " / ".join(tries[int(real.argmax())])}


def agreeing(letters, labels):
    """Lines whose letter is the commonest letter of their margin sign, less one for each sign: a sign seen once adds nothing."""
    out = 0
    for x in set(labels):
        got = Counter(l for l, y in zip(letters, labels) if y == x and l)
        out += max(got.values()) - 1 if got else 0
    return out


def check_table(lines, labels, table, cut, rng):
    """Test B. table: {word part under the cut: letter}. Two comparisons, both must be passed: shuffled columns (does the margin go with the letters
    at all?) and the same table with its letters dealt again among its parts (do the letters themselves matter, or only that parts repeat?).
    -> both chances, the best place and its agreeing lines, and whether that is a lead by the marks fixed in the plan."""
    keys = list(table)
    read = lambda t, p: [t.get(x) if x is not None else None for x in parts(lines, p, cut)]  # noqa: E731
    real = [agreeing(read(table, p), labels) for p in PLACES]
    g = np.random.default_rng(rng.getrandbits(64))
    cols = lambda k: np.array([max(agreeing(read(table, p), [labels[i] for i in g.permutation(len(labels))]) for p in PLACES) for _ in range(k)])  # noqa: E731

    def dealt(k):
        out = []
        for _ in range(k):
            t = dict(zip(keys, [table[keys[i]] for i in g.permutation(len(keys))]))
            out.append(max(agreeing(read(t, p), labels) for p in PLACES))
        return np.array(out)
    p1, d1 = r66.early(float(max(real)), cols, DEALS)
    p2, d2 = r66.early(float(max(real)), dealt, DEALS)
    best = int(np.argmax(real))
    return {"p columns": p1, "p dealt letters": p2, "deals": [d1, d2], "place": PLACES[best], "agreeing lines": real[best],
            "lead": max(p1, p2) <= B_MARK and real[best] >= B_LINES}


# ---------------------------------------------------------------- made-up pages

def empty_book(seed):
    """As round66_keypages.empty_book, kept in this round's own folder."""
    path = OUT / "books" / f"{seed}.json.gz"
    if path.exists():
        return json.load(gzip.open(path))
    import round46_make4 as m4
    b = m4.write(seed)
    if seed % 3 == 2:
        d = k3.chain({"lines": [[p, l, ws] for (p, l), ws in b.items()]}, seed, "a no-message book")
        b = {(p, l): ws for p, l, ws in d["lines"]}
    rows = []
    for p in ks.LAYOUT:
        fresh = True
        for l in p["lines"]:
            if l["count"] and l["kind"][0] == "P":
                rows.append((p["name"], p["language"] or "A", b[p["name"], l["number"]], bool(l["starts"]) or fresh))
                fresh = False
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(f".{os.getpid()}")
    tmp.write_bytes(gzip.compress(json.dumps(rows).encode()))
    os.replace(tmp, path)
    return rows


def plant(rows, lines, labels, place, cut, spellings, rng):
    """Each margin sign gets a letter with 1, 2 or 3 spellings: word parts under the cut, from the commoner ones of the book. The word at the place in
    each line is swapped for a word of the same style that has one of its sign's spellings (the first spelling liked most). -> lines, table."""
    pool = {}
    for _p, s, ws, _o in rows:
        for w in ws:
            pool.setdefault(k3.cut_of(w, cut), []).append(w)
    common = [c for c, v in sorted(pool.items(), key=lambda t: -len(t[1])) if len(v) >= 8 and not c.startswith("-")][:80]
    signs = sorted(set(labels))
    picked = rng.sample(common, spellings * len(signs))
    spell = {x: picked[i * spellings:(i + 1) * spellings] for i, x in enumerate(signs)}
    letters = dict(zip(signs, rng.sample(ks.ALPHA, len(signs))))
    out = []
    for ws, x in zip(lines, labels):
        ws = list(ws)
        if word_at(ws, place) is not None:
            c = rng.choices(spell[x], [.8 ** i for i in range(spellings)])[0]
            ws[{"first word": 0, "second word": 1, "last word": -1}[place]] = rng.choice(pool[c])
        out.append(ws)
    return out, {c: letters[x] for x, cs in spell.items() for c in cs}


def column(name, how, rng):
    seq = r66.SEQ[name]
    if how == "shuffled column":
        seq = rng.sample(seq, len(seq))
    elif how == "list marker":                                                 # marks that count up through 12 marks and start again
        seq = [f"m{i % 12}" for i in range(len(seq))]
    elif how == "short cycle":
        seq = r66.cycle(name, rng)
    return r66.beside(name, seq)


def one(job):
    test, name, how, seed = job
    rng, rows = random.Random(f"round 67 {test} {name} {how} {seed}"), empty_book(seed)
    at, labels = column(name, "the column" if how.startswith(("spellings", "table")) else how, rng)
    lines = r66.page_lines(rows, name, rng)
    lines = [lines[i] for i in at]
    place, cut = rng.choice(PLACES), rng.choice(CUTS)
    table = None
    if how.startswith(("spellings", "table")):
        lines, table = plant(rows, lines, labels, place, cut, next((int(c) for c in how if c.isdigit()), 1), rng)
    lines = [r[2] for r in r66.slips([("", "", ws, False) for ws in lines], rng)]
    seen = r66.wrong(labels, rng)
    if test == "A":
        return {**test_a(lines, seen, rng), "planted": f"{place} / {cut}" if table else None}
    if table is None or how.endswith("random table"):                          # a table of the same size from parts of the book, letters by chance
        common = [c for c, _n in Counter(k3.cut_of(w, cut) for _p, _s, ws, _o in rows for w in ws).most_common(200)]
        table = dict(zip(rng.sample(common, max(len(table or {}), 30)), (rng.choice(ks.ALPHA) for _ in range(200))))
    if how.startswith("table"):                                                # the search would also give letters to many other parts
        extra = [c for c, _n in Counter(k3.cut_of(w, cut) for _p, _s, ws, _o in rows for w in ws).most_common(120) if c not in table]
        table = {**{c: rng.choice(ks.ALPHA) for c in extra[:60]}, **table}
    if how == "table, shuffled column":
        seen = rng.sample(seen, len(seen))
    return {**check_table(lines, seen, table, cut, rng), "planted": f"{place} / {cut}"}


NO_A = ("the column", "shuffled column", "list marker", "short cycle")


def jobs(which):
    base, n = {"dev": (99100, 6), "proof": (99300, 24)}[which]
    out = []
    for name in PAGES:
        for k in (1, 2, 3):
            out += [("A", name, f"spellings {k}", base + i) for i in range(n)]
            out += [("B", name, f"table, spellings {k}", base + i) for i in range(n // 2)]
        for how in NO_A:
            out += [("A", name, how, base + i) for i in range(n)]
        for how in ("table, shuffled column", "table, spellings 1, random table", "table, spellings 2, random table"):
            out += [("B", name, how, base + i) for i in range(n // 2)]
    return out


def made_up(which):
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"{which}.jsonl"
    done = {tuple(json.loads(x)["job"]) for x in path.read_text(encoding="utf-8").splitlines()} if path.exists() else set()
    with path.open("a", encoding="utf-8") as fh:
        for job in jobs(which):
            if job not in done:
                t = time.time()
                fh.write(json.dumps({"job": job, "got": one(job), "seconds": round(time.time() - t, 1)}) + "\n")
                fh.flush()


def is_yes(test, how):
    if test == "A":
        return how.startswith("spellings")
    if how == "table, spellings 1":                                            # one spelling: a table cannot be told from the same table dealt again
        return None
    return how.startswith("table, spellings") and not how.endswith("random table")


def found(test, x):
    return x["p"] <= P_MARK if test == "A" else x["lead"]


def show(which):
    got = {}
    for x in (OUT / f"{which}.jsonl").read_text(encoding="utf-8").splitlines():
        r = json.loads(x)
        got.setdefault(tuple(r["job"][:3]), []).append(r["got"])
    cases = []
    for (test, name, how), xs in sorted(got.items()):
        c = {"test": test, "page": name, "case": how, "planted": is_yes(test, how), "books": len(xs), "found": sum(found(test, x) for x in xs)}
        if test == "A" and c["planted"]:
            c["best try was the planted one, among those found"] = sum(found(test, x) and x["best try"] == x["planted"] for x in xs)
        cases.append(c)
        print(f"{test} {name} {how:34} { {True: 'yes', False: 'no ', None: '---'}[c['planted']] } found {c['found']} of {c['books']}")
    print("seconds", round(sum(json.loads(x)["seconds"] for x in (OUT / f"{which}.jsonl").read_text(encoding="utf-8").splitlines())))
    (OUT / f"{which}.json").write_text(json.dumps({"code": marks_of_code(), "cases": cases}, indent=1), encoding="utf-8")


# ---------------------------------------------------------------- the real run (test A only)

def marks_of_code():
    h = lambda f: hashlib.sha256(Path(f).read_text(encoding="utf-8").encode()).hexdigest()  # noqa: E731
    return {"this program": h(__file__), "round 66 program": h(r66.__file__), "word cuts": h(k3.__file__)}


def problems(plan=PLAN):
    path, proof = ROOT / plan, OUT / "proof.json"
    if not path.is_file():
        return [f"{plan} is not there: the plan must be published first"]
    text = path.read_text(encoding="utf-8")
    bad = [f"{plan} does not hold the line '{w}'" for w in ("Status: published", "Plan id: ROUND67", f"Seed: {SEED}") if w not in text.splitlines()]
    bad += [f"the fingerprint of {k} is not in {plan}" for k, v in marks_of_code().items() if v not in text]
    if not proof.is_file() or json.loads(proof.read_text(encoding="utf-8"))["code"] != marks_of_code():
        bad.append("the proof on made-up pages was not made with this program")
    return bad


def can_say_nothing(proof, name):
    c = [x for x in proof["cases"] if (x["test"], x["page"], x["case"]) == ("A", name, "spellings 1")]
    return bool(c) and c[0]["found"] >= POWER_MARK * c[0]["books"]


def verdict(r, able):
    if r["p"] is None:
        return "cannot tell"
    return "lead" if r["p"] <= P_MARK else "nothing" if able else "cannot tell"


def results(page, proof):
    out = {}
    for name in PAGES:
        lines = page.get(name, [])
        glued = sum(len(ws) > 0 and len(r66.signs(ws[0])) == 1 for ws in lines)
        if len(lines) != r66.LINES[name] or glued > len(lines) // 2:              # wrong number of lines, or the margin signs typed into the lines
            r = {"p": None, "lines": len(lines)}
        else:
            at, labels = r66.beside(name, r66.SEQ[name])
            r = test_a([lines[i] for i in at], labels, random.Random(f"round 67 real {SEED} {name}"))
        out[name] = {**r, "verdict": verdict(r, can_say_nothing(proof, name))}
    return out


def real():
    bad = problems()
    if bad:
        raise SystemExit("refused: " + "; ".join(bad))
    import book
    import runlog
    proof = json.loads((OUT / "proof.json").read_text(encoding="utf-8"))
    reads = dict(pages=["f49v", "f66r"], copy="ZL3b", line_kinds=["P*"], loose_text=False, spaces="split", give="words")
    with runlog.start(kind="test", plan=PLAN, seed=SEED, real=True, reads=reads) as run:
        page = {p.name.removeprefix("f"): [list(l.words) for l in p.lines if l.words] for p in book.read(purpose="test", why=PLAN, **reads)}
        got = results(page, proof)
        target = run.result("results/round67/margin.json")
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("x", encoding="utf-8", newline="\n") as f:
            json.dump({"plan": PLAN, "results": got}, f, indent=1)
        run.counted_tests, run.reported_figures, run.verdicts = 2, 6, {k: v["verdict"] for k, v in got.items()}
        print(json.dumps(run.verdicts, indent=1))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--real"]:
        real()
    elif a[:2] == ["--made-up", "show"] and len(a) == 3:
        show(a[2])
    elif a[:1] == ["--made-up"] and len(a) == 2:
        made_up(a[1])
    else:
        raise SystemExit(__doc__)
