"""Round 48: how often would a low running-text score hide a message? Made-up books only.

    python -I src/round48_marks.py 0        # the set the mark is chosen on
    python -I src/round48_marks.py 1        # the set it is checked on
    python -I src/round48_marks.py proof    # both sets, with the marks -> results/round48/proof.json
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WAYS = ("as made", "copying", "twice the copying", "mistakes")
LOW, HIGH = .53, 2.536


def table(part):
    ans = {a["book"]: a for a in map(json.loads, (ROOT / "data/round36_answers/answers.jsonl").read_text(encoding="utf-8").splitlines())}
    out = defaultdict(list)
    for r in map(json.loads, (ROOT / f"results/round48/books_{part}.jsonl").read_text(encoding="utf-8").splitlines()):
        a = ans[r["book"]]
        kind = a["kind"]
        if a["message"]:
            kind += f", {a['level']}" if kind == "message in filler" else ""
        out[(a["message"], kind)].append(r)
    return out


def counts(books, low=LOW):
    return {w: {"low": sum(max(r[w]) < low for r in books), "high": sum(min(r[w]) > HIGH for r in books)} for w in WAYS}


PLAIN = ("list over lines", "message in filler, 1.0", "sign groups, spaces real", "word code")
PLAIN_MARK = 5.0                    # chosen on set 0 before set 1 was opened, like the two limits of the check below
HARD = WAYS[1:]


def proof():
    """Set 1 checks the marks chosen on set 0. A kind is one book typed twice, scored after copying, twice the copying, and mistakes."""
    sets, out = [table(0), table(1)], {"plain kinds": {}, "other kinds": {}, "empty books": {}}
    plain = [max(r[w]) for (m, k), v in sets[1].items() if is_plain(m, k) for r in v for w in HARD]
    out["set 1, plain kinds: scores"], out["set 1, plain kinds: under 5.0"] = len(plain), sum(x < PLAIN_MARK for x in plain)
    out["plain mark holds"] = sum(x < PLAIN_MARK for x in plain) <= len(plain) / 20
    for m, k in sorted({key for t in sets for key in t}, key=str):
        books = [r for t in sets for r in t.get((m, k), [])]
        got = [max(r[w]) for r in books for w in HARD]
        row = {"books": len(books), "under 0.53": sum(x < LOW for x in got), "under 5.0": sum(x < PLAIN_MARK for x in got), "of": len(got), "lowest": min(got), "highest": max(got)}
        if m:
            row["covered by 0.53"] = row["under 0.53"] <= len(got) / 10
        out["empty books" if not m else "plain kinds" if is_plain(m, k) else "other kinds"][k] = row
    return out


def is_plain(message, kind):
    return message and kind in PLAIN


if __name__ == "__main__":
    if sys.argv[1] == "proof":
        out = json.dumps(proof(), indent=1)
        (ROOT / "results/round48/proof.json").write_text(out + "\n", encoding="utf-8", newline="\n")
        raise SystemExit(print(out))
    t = table(int(sys.argv[1]))
    for (m, k), v in sorted(t.items(), key=str):
        c = counts(v)
        print("message" if m else "empty", "|", k, "|", len(v), "|", " | ".join(
            f"{w}: middle {sorted(sum(r[w]) / 2 for r in v)[len(v) // 2]:.1f} low {c[w]['low']} high {c[w]['high']}" for w in WAYS))
    for low in (.53, .3, 0, -.3):
        for m in (True, False):
            v = [r for (x, _), rs in t.items() if x == m for r in rs]
            print("mark", low, "message" if m else "empty", len(v), {w: c["low"] for w, c in counts(v, low).items()})
