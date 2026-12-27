"""Relay pass 1, second quick check: share of words containing EVA 'e' by gathering (quire). A lead only."""
import json, random, sys
sys.path.insert(0,"src")
from loader import load
random.seed(15)
r = json.load(open("results/relay_pass1_checks.json"))["rows"]
def q(n):
    k=int(n[1:-1]); return 1 if k<=8 else 2 if k<=16 else 3 if k<=24 else 4
g={1:[],2:[],3:[]}
for n,v in r.items():
    if n!="f1r" and q(n) in g: g[q(n)].append(v["e_any"])
out={"e_any_mean_by_quire":{k:[len(v),round(sum(v)/len(v),1),min(v),max(v)] for k,v in g.items()}}
obs=sum(g[1])/len(g[1])-sum(g[2])/len(g[2]); pool=g[1]+g[2]; n1=len(g[1]); c=0
for _ in range(50000):
    random.shuffle(pool); c+= (sum(pool[:n1])/n1-sum(pool[n1:])/len(g[2]))>=obs
out["perm_p_q1_vs_q2_pages"]=c/50000
# leaf-level shuffle (recto+verso kept together)
leaves={}
for n,v in r.items():
    if n!="f1r" and q(n) in (1,2): leaves.setdefault(n[:-1],[]).append(v["e_any"])
L=list(leaves.items()); lab=[q(k+"r") for k,_ in L]; c=0
def diff(lab):
    a=[x for (k,v),l in zip(L,lab) if l==1 for x in v]; b=[x for (k,v),l in zip(L,lab) if l==2 for x in v]; return sum(a)/len(a)-sum(b)/len(b)
o=diff(lab)
for _ in range(50000):
    random.shuffle(lab); c+= diff(lab)>=o
out["perm_p_q1_vs_q2_leaves"]=[len(L),c/50000]
# whole style-A herbal, e_any by quire number from folio number, for context
P=load(); ctx={}
for p in P:
    if p.section=="herbal":
        w=[x for l in p.lines if l.kind[:1]=="P" for x in l.words]
        if len(w)>=30:
            import re; k=int(re.match(r"f(\d+)",p.name).group(1)); qq=(k-1)//8+1
            ctx.setdefault((qq,p.language),[]).append(round(100*sum("e" in x for x in w)/len(w),1))
out["context_e_any_by_folio_block_and_style"]={f"{k[0]}{k[1]}":[len(v),round(sum(v)/len(v),1)] for k,v in sorted(ctx.items())}
# m-ending words: where in the whole open book are pages >=9 per 100
hi=[]
for p in P:
    w=[x for l in p.lines if l.kind[:1]=="P" for x in l.words]
    if len(w)>=40:
        m=100*sum(x.endswith("m") for x in w)/len(w)
        if m>=8: hi.append((p.name,p.section,p.language,round(m,1),len(w)))
out["m_end_pages_ge8"]=hi
json.dump(out,open("results/relay_pass1_checks2.json","w"),indent=1); print(json.dumps(out,indent=0))
