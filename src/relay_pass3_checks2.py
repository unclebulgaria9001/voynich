"""Relay pass 3, second quick checks: rare single signs, g-final words, leaf 67 panels by kind of text."""
import json, sys
from collections import Counter, defaultdict
sys.path.insert(0, "src")
from loader import load, glyphs
pages = load(); out = {}
rare = defaultdict(Counter)
for p in pages:
    for l in p.lines:
        for w in l.words:
            for ch in w:
                if ch == "x" or ch == "v" or ord(ch) >= 0xE000: rare[("U+%04X" % ord(ch)) if ord(ch) > 127 else ch][p.name] += 1
out["rare_sign_pages"] = {k: dict(v) for k, v in rare.items() if k in ("x", "v") or any(n in v for n in ("f57v", "f66r"))}
P = {p.name: p for p in pages}
def share(ws, f): return [sum(f(w) for w in ws), len(ws)]
out["leaf67_e_by_kind"] = {n: {k: share([w for l in P[n].lines if l.kind == k for w in l.words if w], lambda w: "e" in w) for k in sorted(set(l.kind for l in P[n].lines))} for n in ("f67r1", "f67r2", "f67v1", "f67v2")}
order = [p.name for p in pages]; mine = order[order.index("f57v"):order.index("f73v") + 1]
gw = [(n, l.kind, w) for n in mine for l in P[n].lines for w in l.words if w.endswith("g") and len(w) > 1]
out["g_final_words_mine"] = {"n": len(gw), "by_kind": dict(Counter(k[:1] for n, k, w in gw)), "total_words_by_kind": dict(Counter(l.kind[:1] for n in mine for l in P[n].lines for w in l.words if w))}
allw = [(l.kind[:1], w) for p in pages for l in p.lines for w in l.words if w]
out["g_final_book"] = {k: share([w for kk, w in allw if kk == k], lambda w: w.endswith("g") and len(w) > 1) for k in "PLCR"}
# y-initial words on 67r2 against other wheel pages
out["y_start"] = {n: share([w for l in P[n].lines for w in l.words if w], lambda w: w.startswith("y")) for n in mine}
# zodiac: 'ed' by page and by kind
out["zodiac_ed"] = {n: {k: share([w for l in P[n].lines if l.kind == k for w in l.words if w], lambda w: "ed" in w) for k in ("Cc", "Lz")} for n in mine if P[n].section == "zodiac"}
json.dump(out, open("results/relay_pass3_checks2.json", "w"), indent=1); print(json.dumps(out))
