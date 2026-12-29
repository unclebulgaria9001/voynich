"""Made-up text only: how the two-halves score grows with the number of word pairs used."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sim
for name, kw in (("true word habit", dict(order=3.)), ("all the habits at once, mild, no message", dict(sty=1., sec=.6, repeat=.02, family=.05, two_sign=.3, glue=.1, leaf=.6)), ("base writer with no tie at all", dict(one_sign=0.))):
    books = [sim.book(1000 + s, **kw) for s in range(3)]
    for level in (400, 1500, 3000, 6000):
        v = [sim.score(b, level=level)[0] for b in books]
        print(json.dumps({"writer": name, "pairs used in each half": level, "scores": [None if x is None else round(x, 3) for x in v]}), flush=True)
