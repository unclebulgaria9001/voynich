"""Round 36, the message finder. One question: is there a message in this text?

    cd voynich
    python -I src/round36_finder.py score LIST.json OUT.jsonl     every score for a list of [name, path] (8 processes)
    python -I src/round36_finder.py shuffled                      the price of the bank: 100 training books, shuffled
    python -I src/round36_finder.py judge                         leave-out tests on the open training books
    python -I src/round36_finder.py teach                         sets the limits on all training books -> limits.json
    python -I src/round36_finder.py more                          the taught finder on extra books (round36_finder_more.py)
    python -I src/round36_finder.py freeze                        fingerprints of the program and the limits -> frozen.json
    python -I src/round36_finder.py sealed                        scores the sealed books once -> sealed_answers.json

The scores are in src/round36_finder_order.py and src/round36_finder_channels.py. Two ways of looking make the answer, and a
third place is left open:
  running text      does the order of words 2, 3 and 4 apart hold on pages not learned from? (the next word is left out, because
                    a writer with no message may fit each word to the last one)
  hidden channels   a fixed bank of streams (first words of lines, first signs, long or short words ...). The best one counts
  key search        EMPTY. A place for the score of the key-search engine in engine/: put {book: score} in
                    results/round36_finder/key_search.json (0 +- 1 for no message) and add "key search" to WAYS.
What is learned from the training books: only how high each score goes in books with no message, and two limits. No weights are
learned from message books, so the finder cannot learn their look.
The price of the many channels is paid twice over: the best of the whole bank is set against the best of the whole bank in books
with no message, and in books whose words were shuffled inside their page and place in the line. The higher limit counts.
Never reads the sealed answers. Reads no page of the manuscript.
"""
import hashlib
import json
import os
import sys
import time
from collections import Counter, defaultdict
from multiprocessing import Pool
from pathlib import Path

for _k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import numpy as np  # noqa: E402

import round36_finder_channels as C  # noqa: E402
import round36_finder_habits as H  # noqa: E402
import round36_finder_order as O  # noqa: E402
import round36_finder_text as T  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results/round36_finder"
TRAIN, SEALED = ROOT / "data/round36/training", ROOT / "data/round36/sealed"
OPEN_ANSWERS = ROOT / "data/round36/training_answers/answers.jsonl"
PROGRAMS = ("round36_finder.py", "round36_finder_text.py", "round36_finder_order.py", "round36_finder_channels.py", "round36_finder_habits.py", "round36_dress.py")
WAYS = ("running text", "hidden channels")
RUNNING = {"groups 2": 1, "words 2": 1, "pieces 2": 1, "near": 1, "groups 3": .5, "words 3": .5, "pieces 3": .5}


# ------------------------------------------------------------------------------------------------ scoring books
def score_book(job):
    name, path = job
    t = time.time()
    pages, book = T.load(path)
    return all_scores(pages, book) | {"book": name, "surface": H.surface(book), "habits": H.habits(pages, book), "seconds": round(time.time() - t, 1)}


def all_scores(pages, book):
    b = O.Book(pages, book)
    return b.scores() | {"channels": C.Channels(b).scores()}


def score_all(jobs, out, workers=8):
    with Pool(workers) as pool, open(out, "w", encoding="utf-8", newline="\n") as f:
        for s in pool.imap(score_book, jobs, chunksize=1):
            f.write(json.dumps(s) + "\n")
            f.flush()


def shuffled_book(n):
    """A training book with its words dealt again among the same places in the line of the same page."""
    pages, book = T.load(TRAIN / f"train_{n:03d}.tsv")
    rng = np.random.default_rng(n)
    for p in book:
        spots = defaultdict(list)
        for x in p:
            for j in range(len(x)):
                spots["last" if j == len(x) - 1 else j].append((x, j))
        for v in spots.values():
            w = [x[j] for x, j in v]
            for (x, j), k in zip(v, rng.permutation(len(w))):
                x[j] = w[k]
    return all_scores(pages, book) | {"book": f"train_{n:03d}"}


def shuffled():
    with Pool(8) as pool:
        got = pool.map(shuffled_book, range(2, 401, 4), chunksize=1)
    (OUT / "shuffled_scores.jsonl").write_text("".join(json.dumps(s) + "\n" for s in got), encoding="utf-8", newline="\n")


def read_lines(path):
    return [json.loads(x) for x in Path(path).read_text(encoding="utf-8").splitlines()]


# ------------------------------------------------------------------------------------------------ from scores to an answer
def running(s):
    return sum(w * s[k] for k, w in RUNNING.items()) / sum(RUNNING.values())


def usual(x, least=0.0):
    """Middle and spread, from the quarters, so that one odd book does not move them."""
    a, m, b = np.percentile(x, (25, 50, 75))
    return [float(m), max(least, float((b - a) / 1.349))]


def channels(s, bank):
    """Every channel in its own spreads above its own middle."""
    return {k: (s["channels"][k] - m) / d for k, (m, d) in bank.items()}


def ways(s, bank):
    got = {"running text": running(s), "hidden channels": max(channels(s, bank).values())}
    if "key search" in WAYS:
        got["key search"] = s["key search"]
    return got


def learn(empty, message, shuffled=()):
    """Lists of books' scores. How high each score goes with no message, and the two limits.
    shuffled: books whose words were shuffled inside page and place, searched with the same bank."""
    L = {"bank": {k: usual([s["channels"][k] for s in empty], .8) for k in empty[0]["channels"]}}
    E, M, S = ([ways(s, L["bank"]) for s in x] for x in (empty, message, shuffled))
    L["usual"] = {k: usual([w[k] for w in E]) for k in WAYS}
    e, m, h = (np.sort([total(w, L) for w in x]) for x in (E, M, S))
    # at most 1 in 20: the limits are put at 1 in 25 and 1 in 40, to leave some room for luck and for unknown kinds of words
    L["limit from no-message books"] = float(e[-1 - int(.04 * len(e))])
    L["limit from shuffled books"] = float(h[-1 - int(.04 * len(h))]) if len(h) else None
    L["message above"] = max(x for x in (L["limit from no-message books"], L["limit from shuffled books"]) if x is not None) + 1e-9
    L["no message below"] = min(float(m[int(.025 * len(m))]) - 1e-9, L["message above"])
    return L


def total(w, L):
    """The larger of the ways, each counted in its own spreads above its own middle."""
    return max((w[k] - L["usual"][k][0]) / L["usual"][k][1] for k in WAYS)


def answer(w, L):
    t = total(w, L)
    return "message" if t > L["message above"] else "no message" if t < L["no message below"] else "cannot tell"


def outside(habits, limits):
    """Habits in which a book lies outside all training books (with a tenth of their range to spare on both sides)."""
    return [k for k, (lo, hi) in limits.items() if not lo - .1 * (hi - lo) <= habits[k] <= hi + .1 * (hi - lo)]


# ------------------------------------------------------------------------------------------------ the simple-count baseline
def straight(X, y, Z, ridge=1.0):
    """Ridge logistic regression, in the style of src/round36_check.py: taught on X, y; scores for Z."""
    m, s = X.mean(0), X.std(0) + 1e-9
    A, B = np.c_[np.ones(len(X)), (X - m) / s], np.c_[np.ones(len(Z)), np.clip((Z - m) / s, -5, 5)]
    w, R = np.zeros(A.shape[1]), ridge * np.eye(A.shape[1])
    R[0, 0] = 1e-6
    for _ in range(30):
        p = 1 / (1 + np.exp(-np.clip(A @ w, -30, 30)))
        step = np.linalg.solve((A * (p * (1 - p))[:, None]).T @ A + R, A.T @ (y - p) - R @ w)
        w += step
        if abs(step).max() < 1e-6:
            break
    return B @ w


def area(yes, no):
    """How often a message book scores above a no-message book: 0.5 is chance, 1 is perfect."""
    yes, no = np.asarray(yes)[:, None], np.asarray(no)[None]
    return round(float((yes > no).mean() + .5 * (yes == no).mean()), 3)


# ------------------------------------------------------------------------------------------------ judging
def stock(a):
    """The kind of words a book is made of."""
    s = a.get("settings") or {}
    like = a.get("words like") or s.get("filler words like") or s.get("cover words like")
    if like is None:
        like = a["level"] if a["kind"] == "shortened or syllables" else "word code" if a["kind"] in ("message in filler", "set places or odd order") else a["kind"]
    return like


def label(a):
    s, k = a.get("settings") or {}, a["kind"]
    if k == "message in filler":
        return f"message in filler, {round(100 * a['level'])}%"
    if k == "shortened or syllables":
        return a["level"]
    if k == "set places or odd order":
        return "odd order" if a["level"] == "order" else f"set places, a word for {s['a word stands for']}"
    if k == "spelling choice":
        return f"spelling choice, every {s['every']}"
    return k


def table(rows):
    """rows: (answer entry, finder score, answer, baseline score). For each kind: against no-message books with the same words."""
    empty = [r for r in rows if not r[0]["message"]]
    out = {"message": {}, "no message": {}}
    groups = defaultdict(list)
    for r in rows:
        groups[r[0]["message"], label(r[0])].append(r)
    for (yes, k), rs in sorted(groups.items(), key=lambda x: (not x[0][0], x[0][1])):
        c = Counter(r[2] for r in rs)
        d = {"books": len(rs), "said message": c["message"], "said cannot tell": c["cannot tell"], "said no message": c["no message"]}
        if yes:
            # each book is set against the no-message books made of its own kind of words
            f, b, n = 0.0, 0.0, 0
            for r in rs:
                same = [e for e in empty if stock(e[0]) == stock(r[0])] or empty
                f += area([r[1]], [e[1] for e in same])
                b += area([r[3]], [e[3] for e in same])
            d |= {"finder, same words": round(f / len(rs), 3), "simple counts, same words": round(b / len(rs), 3),
                  "finder, all": area([r[1] for r in rs], [e[1] for e in empty])}
        out["message" if yes else "no message"][k] = d
    m = [r for r in rows if r[0]["message"]]
    out["all"] = {"finder": area([r[1] for r in m], [r[1] for r in empty]), "simple counts": area([r[3] for r in m], [r[3] for r in empty]),
                  "message books": len(m), "called message": sum(r[2] == "message" for r in m), "called no message": sum(r[2] == "no message" for r in m),
                  "no-message books": len(empty), "false alarms": sum(r[2] == "message" for r in empty),
                  "rightly called no message": sum(r[2] == "no message" for r in empty)}
    return out


def books():
    """The training books' scores with their answers."""
    ans = {a["book"]: a for a in read_lines(OPEN_ANSWERS)}
    got = read_lines(OUT / "training_scores.jsonl")
    for s in got:
        a = ans[s["book"]]
        s["answer"] = {k: a.get(k) for k in ("book", "kind", "message", "level", "text", "words like", "settings")}
    return got


def shuffled_books():
    return read_lines(OUT / "shuffled_scores.jsonl")


def leave_out(got, groups):
    """Every book is scored by a finder (and a baseline) taught without its group."""
    keys = sorted(got[0]["surface"])
    X, y = np.array([[s["surface"][k] for k in keys] for s in got]), np.array([float(s["answer"]["message"]) for s in got])
    G, S, rows = np.array(groups), shuffled_books(), []
    for g in sorted(set(groups)):
        test, rest = np.flatnonzero(G == g), np.flatnonzero(G != g)
        out = {got[i]["book"] for i in test}
        L = learn([got[i] for i in rest if not y[i]], [got[i] for i in rest if y[i]], [s for s in S if s["book"] not in out])
        base = straight(X[rest], y[rest], X[test])
        for i, b in zip(test, base):
            w = ways(got[i], L["bank"])
            rows.append((got[i]["answer"], total(w, L), answer(w, L), float(b)))
    return rows


def judge():
    got = books()
    texts = sorted({s["answer"]["text"] for s in got if s["answer"]["text"]})
    n, by_text = 0, []
    for s in got:                                       # books with no old text of their own are dealt out in turn
        t = s["answer"]["text"]
        if not t:
            t, n = texts[n % len(texts)], n + 1
        by_text.append(t)
    out = {"by plain text": table(leave_out(got, by_text)), "by word stock": table(leave_out(got, [stock(s["answer"]) for s in got]))}
    E, M = ([s for s in got if s["answer"]["message"] == yes] for yes in (False, True))
    L = learn(E, M, shuffled_books())
    single = {k: (lambda s, k=k: s[k]) for k in got[0] if isinstance(got[0][k], float) and k != "seconds"}
    single |= {"running text, all together": running, "hidden channels, the best": lambda s: ways(s, L["bank"])["hidden channels"]}
    out["each score alone, against all no-message books"] = {
        k: {kind: area([f(s) for s in M if label(s["answer"]) == kind], [f(s) for s in E]) for kind in sorted({label(s["answer"]) for s in M})}
        for k, f in single.items()}
    best = defaultdict(Counter)
    for s in M:
        r = result(s, L | {"habits": {}})
        if r["answer"] == "message" and r["score from"] == "hidden channels":
            best[label(s["answer"])][r["best channel"]] += 1
    out["best channel, message books found by a channel"] = {k: dict(v.most_common(4)) for k, v in best.items()}
    save("leave_out.json", out)


def more():
    """The finder, taught on the training books, on the extra books of src/round36_finder_more.py. Learns nothing."""
    L = json.loads((OUT / "limits.json").read_text(encoding="utf-8"))
    ans = {a["book"]: a for a in read_lines(ROOT / "work/round36f/more/answers.jsonl")}
    train, got = books(), read_lines(OUT / "more_scores.jsonl")
    keys = sorted(train[0]["surface"])
    X, Z = (np.array([[s["surface"][k] for k in keys] for s in g]) for g in (train, got))
    base = straight(X, np.array([float(s["answer"]["message"]) for s in train]), Z)
    rows = [(ans[s["book"]], total(ways(s, L["bank"]), L), answer(ways(s, L["bank"]), L), float(b)) for s, b in zip(got, base)]
    usual_kinds = [r for r in rows if r[0]["kind"] not in ("two words back", "place in line", "fitter with topics")]
    out = table(rows) | {"all, without the three new writers": table(usual_kinds)["all"]}
    out["books flagged as outside the training books"] = sum(bool(outside(s["habits"], L["habits"])) for s in got)
    save("more_books.json", out)


def save(name, d):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def teach():
    got = books()
    L = learn([s for s in got if not s["answer"]["message"]], [s for s in got if s["answer"]["message"]], shuffled_books())
    L["habits"] = {k: [min(s["habits"][k] for s in got), max(s["habits"][k] for s in got)] for k in got[0]["habits"]}
    save("limits.json", L)
    return L


def result(s, L):
    w, odd, c = ways(s, L["bank"]), outside(s["habits"], L["habits"]), channels(s, L["bank"])
    top = sorted(c, key=c.get, reverse=True)[:3]
    m, d = L["usual"]["hidden channels"]
    return {"book": s["book"], "answer": answer(w, L), "score": round(total(w, L), 3),
            "score from": max(WAYS, key=lambda k: (w[k] - L["usual"][k][0]) / L["usual"][k][1]),
            "best channel": top[0], "three best channels": {k: round((c[k] - m) / d, 2) for k in top},
            "outside what I was trained on": bool(odd), "habits outside": odd}


# ------------------------------------------------------------------------------------------------ freezing, and the sealed books
def prints():
    return {f"src/{p}": hashlib.sha256((ROOT / "src" / p).read_bytes()).hexdigest() for p in PROGRAMS} | \
        {"results/round36_finder/limits.json": hashlib.sha256((OUT / "limits.json").read_bytes()).hexdigest()}


def freeze():
    if (OUT / "frozen.json").exists():
        raise SystemExit("already frozen")
    save("frozen.json", {"what": "SHA-256 fingerprints of the finder and its limits, written before any sealed book was opened",
                         "time (UTC)": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()), "files": prints()})


def sealed():
    if (OUT / "sealed_answers.json").exists():
        raise SystemExit("the sealed books were scored already; once only")
    if json.loads((OUT / "frozen.json").read_text(encoding="utf-8"))["files"] != prints():
        raise SystemExit("the finder is not the frozen one")
    L = json.loads((OUT / "limits.json").read_text(encoding="utf-8"))
    raw = OUT / "sealed_scores.jsonl"
    score_all([[f"book_{n:03d}", str(SEALED / f"book_{n:03d}.tsv")] for n in range(1, 481)], raw)
    got = [result(s, L) for s in read_lines(raw)]
    save("sealed_answers.json", got)
    print(len(got), "books scored")


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "score":
        score_all(json.loads(Path(sys.argv[2]).read_text(encoding="utf-8")), sys.argv[3])
    else:
        {"shuffled": shuffled, "judge": judge, "teach": teach, "more": more, "freeze": freeze, "sealed": sealed}[what]()
