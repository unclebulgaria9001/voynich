"""Made-up text: words drawn alone, no order at all, two writing styles with different word rates. Scored by the project's own Round 51 code."""
import sys; sys.path.insert(0, "src")
import numpy as np, round51_trial as T
def book(seed,spread,order=True):
    r=np.random.default_rng(seed); V=2000; words=[f"{'qodcstky'[r.integers(8)]}{i}x{'ynlrsm'[r.integers(6)]}" for i in range(V)]
    p=1/np.arange(1,V+1); a=r.normal(0,1,(2,V)); out=[]
    for k in range(200):
        s=int(k>=70); q=p*np.exp(spread*a[s]); q/=q.sum(); w=r.choice(V,(20,9),p=q); out.append(("AB"[s],[[words[i] for i in l] for l in w]))
    return out
for sp in (0,.5,1,1.5):
    both=[T.score(book(s,sp))["alike"]["1500"] for s in range(6)]
    one=[T.score([p for p in book(s,sp) if p[0]=="B"])["alike"].get("1500") for s in range(6)]
    print("spread",sp,"both styles",both,"| one style alone",one)
