import sys
sys_ = __import__("sys"); sys_.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, "C:/projects/voynich/src")
from loader import load
pages = load()
want = sys.argv[1:]
byname = {p.name: p for p in pages}
if want == ["LIST"]:
    print(" ".join(f"{p.name}:{p.section[:3]}:{p.language}" for p in pages)); sys.exit()
for w in want:
    p = byname.get(w)
    if not p: print("==", w, "NOT OPEN/NOT FOUND"); continue
    print("==", p.name, p.section, p.language, "hand", p.hand)
    for l in p.lines:
        print(f"  {l.number:>4} {l.kind} {'P>' if l.starts_paragraph else '  '} {' '.join(l.words)}")
