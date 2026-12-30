"""Round 63: the no-message part of the library, and the habits of every book in it. Made-up books only. Safe to stop and start again.

    python -X utf8 -I src/round63_measure.py empty                # 100 books by five no-message writers -> data/library63/e_*.json.gz
    python -X utf8 -I src/round63_measure.py habits K OF          # -> work/par/r63/library_habits_K.jsonl
"""
import gzip
import importlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parent.parent
LIB, OUT = ROOT / "data/library63", ROOT / "work/par/r63"

if __name__ == "__main__":
    if sys.argv[1] == "empty":
        for name in ("round46_make", "round46_make2", "round46_make3", "round46_make4", "round46_make5"):
            write = importlib.import_module(name).write
            for seed in range(68000, 68020):
                p = LIB / f"e_{name}_{seed}.json.gz"
                if not p.exists():
                    b = write(seed)
                    p.write_bytes(gzip.compress(json.dumps({"n": p.name, "group": "no message", "seed": seed, "how": {"writer": name}, "units": 0, "read back right": True,
                                                            "lines": [[a, l, ws] for (a, l), ws in b.items()]}).encode()))
    else:
        import round46_habits3 as h3
        k, of = int(sys.argv[2]), int(sys.argv[3])
        done = {json.loads(x)["file"] for q in OUT.glob("library_habits_*.jsonl") for x in q.read_text(encoding="utf-8").splitlines()}
        # start with the single changes and the empty books, then the mixes
        for i, p in enumerate(sorted(LIB.glob("*.json.gz"), key=lambda p: (0 if p.name < "0174" else 1 if p.name[0] == "e" else 2, p.name))):
            if i % of != k or p.name in done:
                continue
            b = json.loads(gzip.decompress(p.read_bytes()))
            if "failed" in b:
                continue
            row = {x: b[x] for x in ("group", "seed", "how", "units", "read back right")}
            row = {"file": p.name, **row, "habits": h3.habits({(a, l): ws for a, l, ws in b["lines"]})}
            with (OUT / f"library_habits_{k}.jsonl").open("a", encoding="utf-8", newline="") as f:
                f.write(json.dumps(row, ensure_ascii=False) + "\n")
