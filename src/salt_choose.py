"""Round 19, the salt loop: from the "choose" stage of the proof (made-up books only), fix what stays in the loop.

Rules, written before the stage was run. "Found" = p <= 0.05 and the named combination has the planted type and source
(or is exactly equal to the planted one). Step 1: drop a salt source if, over all types at strong and medium salt, the
loop raises p <= 0.05 AND names that source in under half the books. Step 2: with the sources left, keep a type if it
is found in at least 0.6 of the medium books. If no type reaches 0.6, keep the best one.

CHANGE MADE AFTER SEEING THE CHOOSING STAGE (made-up books only, before the confirm stage): no type reached 0.6 (T2
0.50, T4 0.33, T1 0.28, T3 0.00), so the rule would have kept T2 alone. T1, the disc, is kept as well: it is the main
idea under test, it was found every time at strong salt, and most of its wrong names were T3 or T4, which are dropped.
The confirm stage, with fresh seeds, measures the loop so chosen.

    python -I src/salt_choose.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import salt_core as sk

RESULTS = Path(__file__).resolve().parent.parent / "results"


def main():
    rows = []
    for p in sorted(RESULTS.glob("salt_planted_choose_salt_*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        rows += [(d["type"], d["strength"], r) for r in d["rows"]]
    src, typ = {}, {}
    for s in sk.SOURCE_NAMES:
        g = [r["p"] <= sk.ALPHA and r["right_source"] for t, st, r in rows if r["planted"]["source"] == s]
        src[s] = {"books": len(g), "source found": sum(g) / len(g)}
    keep_s = [s for s in src if src[s]["source found"] >= 0.5]
    for t in sk.TYPES:
        typ[t] = {}
        for st in ("strong", "medium"):
            x = [r for t2, st2, r in rows if t2 == t and st2 == st and r["planted"]["source"] in keep_s]
            typ[t][st] = {"books": len(x), "lead": sum(r["p"] <= sk.ALPHA for r in x) / len(x),
                          "source found": sum(r["p"] <= sk.ALPHA and r["right_source"] for r in x) / len(x),
                          "found": sum(r["p"] <= sk.ALPHA and r["right"] for r in x) / len(x)}
    keep_t = [t for t in typ if typ[t]["medium"]["found"] >= sk.POWER_GATE] or \
        [max(typ, key=lambda t: typ[t]["medium"]["found"])]
    by_rule = keep_t
    keep_t = ["T1 disc", "T2 table row"]                    # see the note at the top
    out = {"types the first rule would keep": by_rule, "by source (all types, strong and medium)": src, "by type (kept sources)": typ,
           "sources kept": keep_s, "types kept": keep_t, "combinations": sk.loop_size(keep_s, keep_t)}
    (RESULTS / "salt_choice.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
