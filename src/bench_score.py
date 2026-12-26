"""Check the "solved-readable" readings of the known-answer benchmark against the true text.

For every text the blind run called solved-readable, this decodes the test file with the
sign mapping in data/benchmark_key/key.json and counts how many 12-letter pieces of the run's
reading (results/bench_verdicts.json) are found in the true text. It writes one line per text.
Only texts with a one-sign-per-letter mapping can be decoded this way; for the others
(letters shuffled inside words, several signs per letter) it shows 0 pieces found, and those
readings were marked by the rules in scoring.md instead.

Run from the repository root:  python -I src/bench_score.py <output file>
The marks themselves follow data/benchmark_key/scoring.md; see BENCH-SCORE.md.
"""
import json,re,ast,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
k=json.load(open(ROOT/"data/benchmark_key/key.json",encoding="utf-8")); v={x["file"]:x for x in json.load(open(ROOT/"results/bench_verdicts.json",encoding="utf-8"))}
def norm(s): return re.sub(r"[^a-z\u05d0-\u05ea]","",(s or "").lower())
out=open(sys.argv[1],"w",encoding="utf-8")
for f in sorted(k):
    a=k[f]; b=v[f]
    if b["verdict"]!="solved-readable": continue
    try: par=ast.literal_eval(a["params"]) if isinstance(a["params"],str) else a["params"]
    except Exception as e: par={}
    mp=par.get("mapping") or {}
    inv={}
    for L,S in mp.items():
        for s in (S if isinstance(S,(list,tuple)) else [S]): inv[s]=L
    txt=open(ROOT/"data/benchmark/texts"/f,encoding="utf-8").read()
    dec=[]; i=0
    while i<len(txt):
        c=txt[i]
        if c in "qx" and i+1<len(txt): t=txt[i:i+2]; i+=2
        else: t=c; i+=1
        dec.append(inv.get(t," " if t.isspace() else "?"))
    true=norm("".join(dec)); g=norm(b.get("plain200"))
    chunks=[g[j:j+12] for j in range(0,max(1,len(g)-12),12)]
    hit=sum(1 for c in chunks if c and c in true)
    out.write("%s class %s keys=%s mapped=%d unknown=%.2f | reading chunks found in true text: %d of %d | runner: %s | true start: %s\n"%(f,a["class"],list(par)[:6],len(inv),dec.count("?")/max(1,len(dec)),hit,len(chunks),g[:60],true[:60]))
out.close()
