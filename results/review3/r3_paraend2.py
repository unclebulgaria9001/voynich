"""REVIEW3 exploratory: does the shortage of full last lines depend on how the break could be seen?
Counts only. Unplanned, exploratory, not a finding."""
import sys, collections, statistics as st
sys.path.insert(0, "C:/projects/voynich/src")
from loader import load, glyphs
pages = load(which="all", reason="REVIEW3: last-line fill by position on page and next opener (counts only)")
def lw(l): return sum(len(glyphs(w)) for w in l.words) + max(len(l.words)-1, 0)
gal = lambda w: glyphs(w)[0] in ("p", "f", "cph", "cfh")
rows = []
for p in pages:
    units, cur = [], []
    for l in [l for l in p.lines if l.kind[0] == "P" and l.words]:
        cur.append(l)
        if l.ends_paragraph:
            units.append(cur); cur = []
    for i, c in enumerate(units):
        if len(c) < 3: continue
        med = st.median(lw(l) for l in c[:-1])
        fill = lw(c[-1]) / med
        last_on_page = (i == len(units) - 1) and not cur
        nxt = None if i == len(units) - 1 else gal(units[i+1][0].words[0])
        rows.append(dict(sec=p.section, fill=fill, k=len(c[-1].words), kind=c[-1].kind, last=last_on_page, nxt=nxt, n=len(c)))
def show(name, rs):
    n = len(rs)
    if not n: print(name, "none"); return
    print(f"{name}: n={n} one-word={sum(r['k']==1 for r in rs)} ({sum(r['k']==1 for r in rs)/n:.3f}) "
          f"two-word={sum(r['k']==2 for r in rs)/n:.3f} full>=0.9={sum(r['fill']>=0.9 for r in rs)} ({sum(r['fill']>=0.9 for r in rs)/n:.3f}) "
          f"fill<0.2={sum(r['fill']<0.2 for r in rs)/n:.3f} mean fill={sum(r['fill'] for r in rs)/n:.3f} "
          f"fifths={[round(sum(min(int(r['fill']*5),5)==k for r in rs)/n,2) for k in range(6)]}")
show("all", rows)
show("last paragraph on its page (end is certain)", [r for r in rows if r["last"]])
show("not last; next paragraph opens with p/f", [r for r in rows if r["nxt"] is True])
show("not last; next paragraph opens with another sign", [r for r in rows if r["nxt"] is False])
show("ordinary last line (kind P0) only", [r for r in rows if r["kind"] == "P0"])
show("last line typed as title/centred/right (Pt, Pc, Pr)", [r for r in rows if r["kind"] in ("Pt","Pc","Pr")])
for s in ("herbal", "stars", "balneological"):
    show(s + " last on page", [r for r in rows if r["last"] and r["sec"] == s])
    show(s + " not last", [r for r in rows if not r["last"] and r["sec"] == s])
# 2-line units for the record
