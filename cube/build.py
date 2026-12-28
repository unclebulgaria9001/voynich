"""Puts the saved places (no words) into page.html and writes index.html. Reads no page of the book.

    python -X utf8 -I cube/build.py
"""
import json,collections
from pathlib import Path
HERE=Path(__file__).resolve().parent
R=str(HERE.parent/'results/round37')+'/'
t=json.load(open(R+'terrain.json')); p=json.load(open(R+'places.json')); assert [a[0] for a in t['pages']]==[a[0] for a in p['pages']]
pl=[w for w in p['words'] if w['kind']=='small plant']
for w in pl:
    for i,r,c in w['uses']: assert t['pages'][i][2][r][c] in 'pPjJ',(i,r,c)
jump=[]
for w in pl[:4]:
    c=collections.Counter(u[0] for u in w['uses']).most_common(1)[0][0]
    jump.append(dict(page=t['pages'][c][0],i=c,n=len(w['uses']),at=[u[1:] for u in w['uses'] if u[0]==c]))
ids=json.load(open(R+'threads.json'))['pages']; assert [[len(l) for l in a[1]] for a in ids]==[[len(l) for l in a[2]] for a in t['pages']]
pat=json.load(open(R+'patterns.json'))['pages']; assert [[len(l) for l in a[2]] for a in t['pages']]==[[len(l[1])//2 for l in a[1]] for a in pat]
own=json.load(open(R+'ownpage.json'))['pages']; assert [[len(l) for l in a[2]] for a in own]==[[len(l) for l in a[2]] for a in t['pages']]
x=json.dumps; h=open(HERE/'page.html',encoding='utf-8').read(); s=(',',':')
h=h.replace('/*DATA*/null',x({'pages':[[a[0],a[1],a[2]] for a in t['pages']]},separators=s)).replace('/*FOL*/null',x([w['uses'] for w in pl],separators=s)).replace('/*PAT*/null',x(pat,separators=s)).replace('/*OWN*/null',x(own,separators=s)).replace('/*IDS*/null',x([a[1] for a in ids],separators=s)).replace('/*JUMP*/null',x(jump,separators=s))
open(HERE/'index.html','w',encoding='utf-8',newline='\n').write(h); c=collections.Counter(''.join(''.join(a[2]) for a in t['pages'])); print(len(h),jump,sum(c[k] for k in 'pPlL'),sum(c[k] for k in '123'))
