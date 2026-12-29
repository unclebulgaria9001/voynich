"""Does the tool in plant_uses.py work, and how kind must the test be before it sees anything? Culpeper's herbal only.

own words: the use is read off the very words of the page (cannot fail if the tool works). rest of entry: the use is read off the rest of
the same entry, so the same author, but other words.
"""
import random
import re
from collections import Counter

import plant_uses as U

entries = []
for h, b in U.culpeper().items():
    v = re.findall(r"[a-z]+", re.split(r"virtues", b, maxsplit=1, flags=re.I)[1].lower())
    if len(v) >= 160:
        entries.append((v[:80], v[80:]))
print(len(entries), "entries")
for name, table in (("use", U.USES), ("doing word", U.DO)):
    for label, k in (("own words", 0), ("rest of entry", 1)):
        rates = [U.rate(" ".join(e[k]), table) for e in entries]
        usual = {t: sum(r[t] for r in rates) / len(rates) for t in table}
        kind = [max(table, key=lambda t: r[t] / usual[t]) for r in rates]
        for size in (44, len(entries)):
            rng, low = random.Random(4802), 0
            for _ in range(40):
                pick = rng.sample(range(len(entries)), size)
                low += U.test(U.alike([entries[i][0] for i in pick]), [kind[i] for i in pick], rng, 200) <= .05
            print(f"{name}, from {label}, {size} pages: seen in {low} of 40", dict(Counter(kind)) if size == 44 else "")
