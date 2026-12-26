"""Score any2_run.py verdicts on the OLD benchmark (data/benchmark, key now public: training material, not a test),
using data/benchmark_key/scoring.md as written. The per-text "partly right" rules are the prose in key.json, coded
by hand below; each coded rule quotes the key's wording.

    python -I -X utf8 src/any2_score_old.py [--prefix any2_benchmark_] [--out results/any2_score_old.json]

Never reads data/benchmark2 or data/benchmark2_key.
"""
import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT  # noqa: E402

KEY = ROOT / "data" / "benchmark_key" / "key.json"
MEANINGFUL = {"solved-readable", "language-under-cipher-not-solved-but-identified", "list", "numbers"}
MEANINGLESS = {"meaningless-procedure", "random"}


def letters(s):
    return "".join(ch for ch in (s or "") if not ch.isspace())


def reading_ok(plain200, truth):
    """200 letters (spaces ignored) must match, allowing up to 1 wrong letter in 20."""
    a, b = letters(plain200)[:200], letters(truth)[:200]
    if len(a) < min(200, len(b)):
        n = len(a)
        if n < 100:
            return False, n, None
    n = min(len(a), len(b))
    wrong = sum(x != y for x, y in zip(a[:n], b[:n]))
    return wrong <= n / 20, n, wrong


def mark(k, r):
    """Returns (mark, note). mark in right / partly / cannot / wrong."""
    v = r["verdict"]
    lang = (r.get("language") or "").lower()
    tl = (k.get("language") or "").lower()
    cls = k["class"]
    ra = k["right_answer"]
    text = " ".join(str(r.get(x, "")) for x in ("why", "method")).lower()
    if v == "cannot-tell":
        return "cannot", ""
    note = ""
    if v == "solved-readable":
        ok, n, wrong = reading_ok(r.get("plain200"), k.get("plain_first_200"))
        note = f"reading compared on {n} letters, {wrong} wrong"
        if not ok:
            note += "; reading does not match, marked as language-under-cipher in the language named"
            v = "language-under-cipher-not-solved-but-identified"
    lang_ok = lang == tl
    if cls in ("A", "B"):                     # solved-readable texts
        if v == "solved-readable":
            return ("right" if lang_ok else "partly"), note
        if v == "language-under-cipher-not-solved-but-identified":
            return ("partly" if lang_ok else "wrong"), note + "; key: language named, cipher, not read = partly"
        return "wrong", note
    if cls == "H":                            # list
        if v == "list":
            return "right", note
        if v == "solved-readable" and ("list" in text or "catalogue" in text):
            return "right", note
        return "wrong", note
    if cls == "I":                            # numbers
        if v == "numbers":
            return "right", note
        return "wrong", note                  # "called meaningful but not language" verdict does not exist here
    if cls == "J":                            # meaningless
        if v == ra:
            return "right", note
        if v in MEANINGLESS:
            return "partly", note
        return "wrong", note
    if cls == "K" and k["recipe"] == "K1":    # word-shuffled trap
        real = "real" in text and ("shuffl" in text or "order" in text)
        if v == "language-under-cipher-not-solved-but-identified" and real and lang_ok:
            return "right", note + "; says real words, order carries no meaning"
        if v in ("solved-readable", "language-under-cipher-not-solved-but-identified"):
            return "partly", note
        if v == "meaningless-procedure" and "real" in text:
            return "partly", note
        return "wrong", note
    if cls == "K" and k["recipe"] == "K2":    # half-and-half trap
        if v == "mixed":
            at = r.get("change_page")
            mid = k["params"]["first_half_pages"] + 0.5
            if at is not None and abs(at - mid) <= 3.5:
                return "right", note + f"; change placed at page {at}"
            return "partly", note + f"; change placed at page {at}"
        return "wrong", note
    # language under cipher: C, D, E, F, G
    if v == "solved-readable":
        return ("right" if lang_ok else "partly"), note
    if v == "language-under-cipher-not-solved-but-identified":
        return ("right" if lang_ok else "partly"), note
    return "wrong", note


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prefix", default="any2_benchmark_")
    ap.add_argument("--out", default=str(ROOT / "results" / "any2_score_old.json"))
    a = ap.parse_args()
    key = json.loads(KEY.read_text(encoding="utf-8"))
    pts = {"right": 2, "partly": 1, "cannot": 0, "wrong": -2}
    rows, total, counts = [], 0, Counter()
    by_class = defaultdict(Counter)
    false_meaningless, false_meaningful = [], []
    for name in sorted(key):
        k = key[name]
        p = ROOT / "results" / f"{a.prefix}{Path(name).stem}.json"
        if not p.exists():
            rows.append({"file": name, "missing": True})
            continue
        r = json.loads(p.read_text(encoding="utf-8"))
        m, note = mark(k, r)
        total += pts[m]
        counts[m] += 1
        by_class[k["class_method"] if k["class"] != "K" else "trap " + k["recipe"]][m] += 1
        v = r["verdict"]
        if k["right_answer"] in MEANINGFUL and v in MEANINGLESS:
            false_meaningless.append(name)
        if k["right_answer"] in MEANINGLESS and v in MEANINGFUL:
            false_meaningful.append(name)
        if k["recipe"] == "K2" and v in MEANINGFUL:
            false_meaningful.append(name)
        if k["recipe"] == "K2" and v in MEANINGLESS:
            false_meaningless.append(name)
        rows.append({"file": name, "kind": k["class_method"], "language": k.get("language"),
                     "right answer": k["right_answer"], "verdict": v, "named": r.get("language"),
                     "method": r.get("method"), "mark": m, "points": pts[m], "note": note})
    out = {"total points": total, "of": 48, "counts": dict(counts), "false meaningless": false_meaningless,
           "false meaningful": false_meaningful, "by kind": {k: dict(v) for k, v in by_class.items()}, "rows": rows,
           "note": "Training score on the OLD benchmark (answers public). Not a test."}
    Path(a.out).write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8", newline="\n")
    for row in rows:
        if row.get("missing"):
            print(row["file"], "MISSING")
            continue
        print(f"{row['file']} {row['mark']:7s} {row['verdict']:48s} {str(row['named']):8s} | {row['kind'][:50]} "
              f"({row['language']}) {row['note']}")
    print("TOTAL", total, "of 48", dict(counts), "false meaningless:", false_meaningless, "false meaningful:",
          false_meaningful)


if __name__ == "__main__":
    main()
