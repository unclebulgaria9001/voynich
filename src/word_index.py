"""Build a word list of the open pages: every distinct word, how often it occurs, and which pages it is on.

A reference table, not a test. Open pages only, through the loader; held-back leaves are never loaded.
Words are as typed in the transliteration the loader reads (EVA letters). No word is given a meaning.

    python -I src/word_index.py
"""
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from loader import held_back_leaves, load

pages = load()
held = held_back_leaves()
assert not any(p.leaf in held for p in pages)
order = {p.name: i for i, p in enumerate(pages)}
tot, lab, par = Counter(), Counter(), Counter()
by_page = defaultdict(Counter)
secs = defaultdict(set)
page_rows = []
for p in pages:
    n = nl = 0
    for l in p.lines:
        is_label = l.kind[:1] == "L"
        for w in l.words:
            if not w:
                continue
            tot[w] += 1
            (lab if is_label else par)[w] += 1
            by_page[w][p.name] += 1
            secs[w].add(p.section)
            n += 1
            nl += is_label
    page_rows.append((p.name, p.section, p.language or "", n, nl))
out = ROOT / "data" / "words"
with open(out / "word_index.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["word", "times_in_open_pages", "pages_it_is_on", "times_as_a_label", "times_in_other_text",
                "sections", "first_page", "pages_with_counts"])
    for word, n in sorted(tot.items(), key=lambda kv: (-kv[1], kv[0])):
        pg = sorted(by_page[word].items(), key=lambda kv: order[kv[0]])
        w.writerow([word, n, len(pg), lab[word], par[word], " ".join(sorted(secs[word])), pg[0][0],
                    " ".join(f"{a}:{b}" for a, b in pg)])
with open(out / "word_by_page.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["page", "section", "word", "times_on_this_page", "times_in_open_pages"])
    for p in pages:
        c = Counter(x for l in p.lines for x in l.words if x)
        for word, n in sorted(c.items(), key=lambda kv: (-kv[1], kv[0])):
            w.writerow([p.name, p.section, word, n, tot[word]])
with open(out / "pages.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["page", "section", "currier_language", "words", "label_words"])
    w.writerows(page_rows)
npages = Counter(len(v) for v in by_page.values())
stats = {
    "open pages": len(pages), "words": sum(tot.values()), "distinct words": len(tot),
    "distinct words seen once": sum(v == 1 for v in tot.values()),
    "distinct words on one page only": npages[1],
    "distinct words on 10 or more pages": sum(v for k, v in npages.items() if k >= 10),
    "distinct words in one section only": sum(len(s) == 1 for s in secs.values()),
    "distinct words only ever a label": sum(1 for x in tot if par[x] == 0),
    "sections": dict(Counter(p.section for p in pages)),
    "ten most common": [[a, b, len(by_page[a])] for a, b in tot.most_common(10)],
}
(out / "stats.json").write_text(json.dumps(stats, indent=1), encoding="utf-8")
print(json.dumps(stats, indent=1))
