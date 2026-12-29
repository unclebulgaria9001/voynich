"""The word model: how each word of the open pages behaves, on twelve sides, and which words stand beside it. A description, not a test and not a reading.

    python -I src/word_weights.py       # -> weights/word_weights.csv, weights/links.json; then src/word_page.py makes the page

No typed word is saved: a word is only a number, 1 for the commonest. Each side compares the word with what chance would give, as a power of two: +1 is twice as often as chance, -1 is half as often.
A word with few uses is pulled towards 0, by adding PULL to both counts, so that a rare word cannot look special by luck.
Nobody knows where sentences begin or end in this book, so lines and paragraphs stand in for them.
"""
import csv
import json
import math
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import book  # noqa: E402
import runlog  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LEAST, MAPPED, SEEN, OVER = 5, 150, 5, 3        # words used 5 times or more are listed; the 150 commonest are on the map of neighbours
PULL, SHUFFLES, WHY = 3, 20, "how each word behaves on twelve sides, for a table of weights; a description, not a test"
SIDES = [("common", "How common", "uses in 1,000 words; 0 is once in 1,000, each step doubles"),
         ("line start", "Opens a line", "against its share of all words"),
         ("line end", "Closes a line", "against its share of all words"),
         ("paragraph start", "Opens a paragraph", "against its share of all words"),
         ("label", "Stands beside a drawing", "labels, against its share of all words"),
         ("clumped", "Keeps to a few pages", "pages it should be on by chance, over pages it is on, inside its writing style"),
         ("comes back", "Comes back soon", "again within the next 10 words, against the same page shuffled"),
         ("partner", "Has a favourite next word", "its commonest next word, against the same page shuffled"),
         ("mixes", "Mixes with many next words", "different words after it, against the same page shuffled"),
         ("style A", "Belongs to writing style A", "above 0 leans to A, under 0 leans to B"),
         ("section", "Belongs to one part of the book", "the part it leans to most, inside its writing style"),
         ("family", "Has look-alikes", "different words one sign away; each step doubles")]


def lift(seen, chance):
    return round(max(-4, min(4, math.log2((seen + PULL) / (chance + PULL)))), 2)


def near(words):
    at = defaultdict(set)
    for w in words:
        for i in range(len(w)):
            at[w[:i] + "*" + w[i + 1:]].add(w)
            at[w[:i] + "+" + w[i:]].add(w)
        at[w + "+"].add(w)
    out = {}
    for w in words:
        got = set()
        for i in range(len(w)):
            got |= at[w[:i] + "*" + w[i + 1:]]                                           # one letter changed
            if w[:i] + w[i + 1:] in words:
                got.add(w[:i] + w[i + 1:])                                               # one letter less
        for i in range(len(w) + 1):
            for x in at.get(w[:i] + "*" + w[i:], ()):                                    # one letter more
                got.add(x)
        out[w] = len(got - {w})
    return out


def weigh(pages):
    """pages: [(name, style, section, [(is label, opens a paragraph, words)])]. Returns {word: {side: weight, ...}}."""
    rng = random.Random(49)
    n, start, end, para, lab, plain = (Counter() for _ in range(6))
    on, style_n, sec_n, page_n = defaultdict(Counter), defaultdict(Counter), defaultdict(Counter), Counter()
    lines = paras = 0
    in_line, in_para = Counter(), Counter()
    for name, style, sec, ls in pages:
        seen_para = set()
        for label, opens, ws in ls:
            for w in ws:
                n[w] += 1
                on[w][name] += 1
                style_n[style][w] += 1
                sec_n[style, sec][w] += 1
                page_n[name] += 1
            if label:
                lab.update(ws)
                continue
            plain.update(ws)
            start[ws[0]] += 1
            end[ws[-1]] += 1
            lines += 1
            in_line.update(set(ws))
            if opens:
                para[ws[0]] += 1
                paras += 1
                seen_para = set()
            in_para.update(set(ws) - seen_para)
            seen_para |= set(ws)
    total, text = sum(n.values()), sum(plain.values())
    page_style = {name: style for name, style, *_ in pages}
    style_total = {s: sum(c.values()) for s, c in style_n.items()}
    sec_total = {k: sum(c.values()) for k, c in sec_n.items()}

    def runs(ps):
        back, follow = Counter(), defaultdict(Counter)
        for ls in ps:
            flat = [w for ws in ls for w in ws]
            for i, w in enumerate(flat):
                back[w] += w in flat[i + 1:i + 11]
            for ws in ls:
                for a, b in zip(ws, ws[1:]):
                    follow[a][b] += 1
        return back, {w: c.most_common(1)[0][1] for w, c in follow.items()}, {w: len(c) for w, c in follow.items()}
    texts = [[ws for label, _, ws in ls if not label] for *_, ls in pages]
    back, best, mix = runs(texts)
    back0, best0, mix0 = Counter(), Counter(), Counter()
    for _ in range(SHUFFLES):
        mixed = []
        for ls in texts:
            flat = [w for ws in ls for w in ws]
            rng.shuffle(flat)
            it = iter(flat)
            mixed.append([[next(it) for _ in ws] for ws in ls])
        b, f, m = runs(mixed)
        back0.update(b)
        best0.update(f)
        mix0.update(m)
    family, out = near(set(n)), {}
    for w, c in n.items():
        spread = sum(1 - (1 - page_n[p] / style_total[s]) ** style_n[s][w] for p, s in page_style.items())
        secs = {k: lift(sec_n[k][w], style_n[k[0]][w] * sec_total[k] / style_total[k[0]]) for k in sec_n if sec_n[k][w]}
        top = max(secs, key=lambda k: (secs[k], k))
        both = style_n["A"][w] + style_n["B"][w]
        ea = both * style_total["A"] / (style_total["A"] + style_total["B"])
        out[w] = {"uses": c, "in 100 lines": round(100 * in_line[w] / lines, 2), "in 100 paragraphs": round(100 * in_para[w] / paras, 2),
                  "common": round(math.log2(1000 * c / total), 2), "line start": lift(start[w], plain[w] * lines / text), "line end": lift(end[w], plain[w] * lines / text),
                  "paragraph start": lift(para[w], plain[w] * paras / text), "label": lift(lab[w], c * sum(lab.values()) / total),
                  "clumped": round(math.log2((spread + PULL) / (len(on[w]) + PULL)), 2), "comes back": lift(back[w], back0[w] / SHUFFLES),
                  "partner": lift(best.get(w, 0), best0[w] / SHUFFLES), "mixes": lift(mix.get(w, 0), mix0[w] / SHUFFLES), "style A": round(lift(style_n["A"][w], ea) - lift(style_n["B"][w], both - ea), 2),
                  "section": secs[top], "part it leans to": top[1], "family": round(math.log2(1 + family[w]), 2)}
    return out


def beside(pages, top, joins):
    """Links between the words in `top`: [first word, next word, times seen, times by chance, 1 if the two also stand joined as one word].

    Chance is worked out inside each page, so that two words do not look like friends only because they share pages. A link is kept when the pair
    is seen SEEN times or more, and by OVER steps more than chance. "steps" are square roots of the chance count."""
    at, seen, chance = {w: i for i, w in enumerate(top)}, Counter(), Counter()
    for *_, ls in pages:
        first, second, n = Counter(), Counter(), 0
        for label, _, ws in ls:
            if label:
                continue
            for x, y in zip(ws, ws[1:]):
                n += 1
                if x in at:
                    first[x] += 1
                if y in at:
                    second[y] += 1
                if x in at and y in at:
                    seen[x, y] += 1
        for x, a in first.items():
            for y, b in second.items():
                chance[x, y] += a * b / n
    keep = [(x, y) for (x, y), c in seen.items() if c >= SEEN and c - chance[x, y] >= OVER * math.sqrt(chance[x, y] + 1)]
    return sorted([at[x] + 1, at[y] + 1, seen[x, y], round(chance[x, y], 1), int(joins(x, y))] for x, y in keep)


def shuffled(pages, rng):
    """The same pages with the words of the running text dealt out again inside each page."""
    out = []
    for name, style, sec, ls in pages:
        flat = [w for label, _, ws in ls if not label for w in ws]
        rng.shuffle(flat)
        it = iter(flat)
        out.append((name, style, sec, [(label, o, ws if label else [next(it) for _ in ws]) for label, o, ws in ls]))
    return out


def main():
    (ROOT / "weights").mkdir(exist_ok=True)
    with runlog.start(kind="exploration", reason=WHY, seed=49) as run:
        got = book.read(purpose="exploration", why=WHY, pages="open", copy="ZL3b", line_kinds="all", loose_text=False, spaces="split", give="words")
        pages = []
        for p in got:
            ls = [(l.kind[0] == "L", bool(l.starts_paragraph), [w for w in l.words if w and "?" not in w]) for l in p.lines]
            ls = [x for x in ls if x[2]]
            if ls:
                pages.append((p.name, p.language or "not known", p.section, ls))
        W = weigh(pages)
        order = [w for w in sorted(W, key=lambda w: (-W[w]["uses"], w)) if W[w]["uses"] >= LEAST]
        head = ["uses", "in 100 lines", "in 100 paragraphs"] + [s for s, *_ in SIDES] + ["part it leans to"]
        with run.result("weights/word_weights.csv").open("w", newline="", encoding="utf-8") as f:
            c = csv.writer(f, lineterminator=chr(10))
            c.writerow(["word number"] + head)
            for i, w in enumerate(order, 1):
                c.writerow([i] + [W[w][h] for h in head])
        top, joins, rng = order[:MAPPED], lambda x, y: x + y in W, random.Random(50)
        links = beside(pages, top, joins)
        luck = [len(beside(shuffled(pages, rng), top, joins)) for _ in range(SHUFFLES)]
        out = {"words in all": sum(x["uses"] for x in W.values()), "different words": len(W), "words listed": len(order), "words on the map": len(top), "pages": len(pages),
               "links by luck": round(sum(luck) / len(luck), 1), "links": links}
        with run.result("weights/links.json").open("w", encoding="utf-8", newline="") as f:
            json.dump(out, f, separators=(",", ":"))
        print({k: v for k, v in out.items() if k != "links"}, len(links), "links,", sum(x[4] for x in links), "of them also stand joined")


if __name__ == "__main__":
    main()
