"""Round 23 manuscript run: cut the manuscript's words with the dictionary tool and count groups per word.
Run ONCE, after ROUND23-PLAN.md is published. No solver, no language, no reading. Open pages only."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
import verbose_ms as MS
import sums_range as SR

LOW, HIGH = 3.86, 7.00          # groups per word: fixed in ROUND23-PLAN.md before this run
FILL = (0.15, 0.55); BITS = (2.56, 4.49)

if __name__ == "__main__":
    t = MS.texts(); out = []
    samples = [(f"{name}, words {a + 1} to {a + 1000}", t[name][a:a + 1000]) for name in ("manuscript, Currier A", "manuscript, Currier B") for a in (0, 1000)]
    samples += [(name + ", first 1,000 words", t[name][:1000]) for name in t if name.startswith("control")]
    for label, words in samples:
        ids = {}; w = [[ids.setdefault(g, 100 + len(ids)) for g in x] for x in words if x]
        f = SR.cut_and_measure(w); f["label"] = label; out.append(f)
        g = f["groups_per_word"]; where = "INSIDE" if LOW <= g <= HIGH else ("BELOW" if g < LOW else "ABOVE")
        print(f"{label:<52} | signs/word {f['signs_per_word']:.2f} | groups/word {g:.2f} {where} | signs/group {f['signs_per_group']:.2f} | distinct groups {f['groups_distinct']} | pair fill {f['pair_fill']:.3f} | next bits {f['next_bits']:.2f}", flush=True)
    json.dump(out, open(HERE.parent.parent / "results" / "round23_run.json", "w"), indent=1)
