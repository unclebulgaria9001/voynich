"""The word model: how each word of the open pages behaves, on twelve sides, and which words stand beside it. A description, not a test and not a reading.

    python -I src/word_weights.py       # -> weights/word_weights.csv, weights/model.json; then src/word_page.py makes the page

weights/model.json is written for an AI to read first: it explains itself, and gives every doubtful pair of words two branches, one word or two.

No typed word is saved: a word is only a number, 1 for the commonest. Each side compares the word with what chance would give, as a power of two: +1 is twice as often as chance, -1 is half as often.
A word with few uses is pulled towards 0, by adding PULL to both counts, so that a rare word cannot look special by luck.
Nobody knows where sentences begin or end in this book, so lines and paragraphs stand in for them.
"""
import csv
import json
import math
import random
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import book  # noqa: E402
import runlog  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LEAST, MAPPED, SEEN, OVER, PAIR, NARROW = 5, 150, 5, 3, 3, .2        # words used 5 times or more are listed; the 150 commonest are on the map of neighbours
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


def beside(lines, top):
    """Links between the words in `top`: {(first word, next word): (times seen, times by chance)}. lines: [(page, [words])], "?" is a gap.

    Chance is worked out inside each page, so that two words do not look like friends only because they share pages. A link is kept when the pair
    is seen SEEN times or more, and by OVER steps more than chance. A step is the square root of the chance count, plus one."""
    top, seen, chance = set(top), Counter(), Counter()
    first, second, n = defaultdict(Counter), defaultdict(Counter), Counter()
    for page, ws in lines:
        for x, y in zip(ws, ws[1:]):
            if "?" in (x, y):
                continue
            n[page] += 1
            if x in top:
                first[page][x] += 1
            if y in top:
                second[page][y] += 1
            if x in top and y in top:
                seen[x, y] += 1
    for page in n:
        for x, a in first[page].items():
            for y, b in second[page].items():
                chance[x, y] += a * b / n[page]
    return {k: (c, chance[k]) for k, c in seen.items() if c >= SEEN and steps(c, chance[k]) >= OVER}, seen, chance


def steps(seen, chance):
    return (seen - chance) / math.sqrt(chance + 1)


def shuffled(lines, rng):
    """The same lines with the words dealt out again inside each page."""
    pile = defaultdict(list)
    for page, ws in lines:
        pile[page] += ws
    for ws in pile.values():
        rng.shuffle(ws)
    return [(page, [pile[page].pop() for _ in ws]) for page, ws in lines]


def one_or_two(lines, wide, unsure, order):
    """For every pair of listed words whose joined form is also a word: what speaks for one word split by a loose space, and what for two words.

    lines: [(page, [words])]; wide, unsure: beside lines, the width of each space less the middle width of its page (or None), and whether the typist was unsure of it.
    Three signs of one word: "together" (side by side OVER steps more than chance), "narrow" (middle width NARROW under the page's, from 5 spaces or more),
    "unsure" (the typist doubted a quarter of the spaces or more, and at least 2). Two or three signs lean to one word. No sign, with 5 widths or more, leans to two."""
    listed, uses = set(order), Counter(w for _, ws in lines for w in ws)
    _, seen, chance = beside(lines, listed)
    gaps, doubt = defaultdict(list), Counter()
    for (_, ws), g, u in zip(lines, wide, unsure):
        for x, y, a, b in zip(ws, ws[1:], g, u):
            if a is not None:
                gaps[x, y].append(a)
            doubt[x, y] += b
    out = []
    for (x, y), c in seen.items():
        if c < PAIR or x + y not in uses:
            continue
        g = gaps[x, y]
        middle = statistics.median(g) if len(g) >= 5 else None
        signs = [n for n, yes in (("together", c >= SEEN and steps(c, chance[x, y]) >= OVER), ("narrow", middle is not None and middle <= -NARROW), ("unsure", doubt[x, y] >= max(2, c / 4))) if yes]
        leans = "one" if len(signs) > 1 else "two" if not signs and middle is not None else "cannot tell"
        out.append((x, y, uses[x + y], c, round(chance[x, y], 1), doubt[x, y], len(g), None if middle is None else round(middle, 2), signs, leans))
    return out


def merged(lines, pairs):
    """The one-word branch: each pair that leans to one word is written as one word wherever it stands side by side."""
    out = []
    for page, ws in lines:
        new = []
        for w in ws:
            if new and (new[-1], w) in pairs:
                new[-1] += w
            else:
                new.append(w)
        out.append((page, new))
    return out


def widths(path=ROOT / "results/gaps_table.csv"):
    """{(word before, word after): width} for sure spaces; a word is named by page, line and place."""
    with open(path, encoding="utf-8", newline="") as f:
        return {(r["word_a"], r["word_b"]): float(r["width"]) for r in csv.DictReader(x for x in f if x[0] != "#") if r["kind"] == "sure space"}


def gaps_of(page, line, wide):
    """The width after each word but the last, or None. The widths count words with unsure spaces joined, so a "," does not start a new number."""
    n, got = 1, []
    for g in line.gaps:
        if g == ",":
            got.append(None)
            continue
        got.append(wide.get((f"{page}.{line.number}.w{n}", f"{page}.{line.number}.w{n + 1}")) if g == "." else None)
        n += 1
    return got


GUIDE = {
    "what": "A word model of the Voynich manuscript (Beinecke MS 408), written for an AI to read first. Nobody can read this book. No word here has a meaning, and none should be guessed from this file alone.",
    "ids": "A word is a number: 1 is the commonest typed word of the open pages. A joined word used under 5 times has no number and is written 'a+b'. The typed words are not in this file. To get them, run src/word_weights.py on the typed copy: the order is by uses, then by spelling.",
    "how sure": "This is a description made while exploring, not a test. AI made it. No person has checked it. The marks (SEEN, OVER, NARROW and the rest) were chosen by hand before the count.",
    "two branches": "Spaces in this book are not steady, so some pairs may be one word split by a loose space. 'one_or_two' lists each doubtful pair with the signs for one word. 'graphs' holds the graph of neighbours twice: 'two' takes every space as typed, 'one' joins the pairs that lean to one word. A claim about word order should hold in both. The 'one' graph has fewer links partly because of how it is made: standing together is one of the signs that gets a pair joined. So the drop is not evidence by itself.",
    "known trap": "On made-up books, close-set spaces could not tell a split word from two words the writer likes to put together. So 'one' means 'one word, or a favourite pair'. 35 of the 36 pairs that lean to one have the sign 'together', which a favourite pair gives too (../ROUND56-RESULT.md). See ROUND54-STOPPED.md.",
    "flair": "The last part of this file, 'flair', says which words open paragraphs, how their first letter is drawn, what each becomes without that letter, and what researchers think the flair could be. Every idea has its evidence for and against and a link. Every paragraph is in flair.json.",
    "links": "A link is an ordered pair: the first word, then the next word on the same line. 'chance' is worked out inside each page.",
    "good uses": ["pick word pairs to look at on the photographs", "check whether an idea about word order still works in the 'one' graph", "build made-up books that copy these figures, and see what any method says about them", "compare with a graph of a known book made the same way"],
    "bad uses": ["giving words meanings by matching this graph to a language: tried, and it failed between books (../WORD-GRAPH.md)", "treating a leaning as proof"],
    "done with this model": ["Round 51: the two halves have like graphs, cannot tell why", "Round 52: with the known habits out, nothing for word codes", "Round 53: a lead, pairs that also stand joined make most of what was left; split words or favourite pairs, we cannot tell", "Round 54: stopped, gap widths failed on made-up books", "Round 55: made-up books, word codes and lists would leave more word order than this; a thin or scattered message could hide", "Round 50: a word code in every other word, down the columns or in the first word of each line is ruled out in its plain form; leads for the choice of k or t (a small habit explains it) and for ordinary word order (reusing two words from the last 1,500 explains it, Round 58)", "Round 62: made-up books, a word code hiding Latin through the whole book does not look like this one (0 of 240)", "Round 59: one sign for one letter: nothing in five ways of cutting the signs (../ROUND59-RESULT.md)", "Round 60: no order between words two apart, beyond place, neighbours and set phrases"],
    "next": ["Round 63: a book that hides Latin, tuned to these figures (../ROUND63-START.md): a quarter to half of the words can carry a letter with most habits kept, partly built in", "Round 61: where in the book there is order", "../graph/tests_can_see.json says which made-up books each count catches",
             "the full order is in ../NEXT-ROUNDS.md and in about.rounds of ../graph/graph.json"],
    "hiding places": {"Every other word, down the columns, first word of each line": "ruled out, plain form only", "First signs of the lines": "nothing found", "Labels that come back in the text like names": "nothing found", "The whole text, one code word for each word": "unlikely", "Half of the book, the rest decoy": "open", "A quarter or a tenth of the book, the rest decoy": "open", "A whole word stands for each letter": "open", "Very loose word codes, or a language of about 300 words": "open", "Only the rare words": "open, not tested", "The order of the signs, with the spaces ignored": "open", "Small choices: k or t, fancy letters, gap widths": "mostly open", "Scrambled before it was written": "open"},
    "more": {"where a message could still be": "../HIDING-PLACES.md", "twelve sides of each word": "word_weights.csv", "every question, idea, finding and test, linked": "../graph/graph.json", "results behind this": ["../ROUND51-RESULT.md", "../ROUND52-RESULT.md", "../ROUND50-RESULT.md", "../ROUND58-RESULT.md", "../ROUND53-RESULT.md", "../ROUND54-STOPPED.md", "../GAPS.md"]},
    "credit": "Typed copy: Zandbergen and Landini, https://www.voynich.nu/transcr.html . Widths measured from: Ryan Allen, Voynich glyph map, https://ryanallen.com/voynich (CC BY 4.0).",
}


def model(lines, wide, unsure, order):
    number, rng = {w: i for i, w in enumerate(order, 1)}, random.Random(50)
    pairs = sorted(one_or_two(lines, wide, unsure, order), key=lambda p: (number[p[0]], number[p[1]]))
    one = {p[:2] for p in pairs if p[-1] == "one"}
    names = {p[0] + p[1]: f"{number[p[0]]}+{number[p[1]]}" for p in reversed(pairs) if p[0] + p[1] not in number}
    name = lambda w: number.get(w) or names.get(w) or "not listed"  # noqa: E731
    graphs, uses = {}, Counter(w for _, ws in lines for w in ws)
    for branch, ls in (("two", lines), ("one", merged(lines, one))):
        top = [w for w, _ in sorted(Counter(w for _, ws in ls for w in ws if w != "?").items(), key=lambda x: (-x[1], x[0]))[:MAPPED]]
        got = beside(ls, top)[0]
        luck = [len(beside(shuffled(ls, rng), top)[0]) for _ in range(SHUFFLES)]
        rows = sorted(([name(x), name(y), c, round(e, 1), int(x + y in uses)] for (x, y), (c, e) in got.items()), key=lambda r: (-steps(r[2], r[3]), str(r)))
        graphs[branch] = {"words checked": len(top), "links by luck": round(sum(luck) / len(luck), 1), "columns": ["first", "next", "seen", "chance", "joined form is also a word"], "links": rows}
    lean = Counter(p[-1] for p in pairs)
    return {"guide": GUIDE, "marks": {"SEEN": SEEN, "OVER": OVER, "NARROW": NARROW, "PAIR": PAIR, "MAPPED": MAPPED},
            "one_or_two": {"leans": dict(sorted(lean.items())), "columns": ["first", "second", "joined word", "uses of the joined word", "times side by side", "chance", "times the typist was unsure of the space", "spaces measured",
                                                                        "middle width against its page, in small-letter heights (below 0 is narrower)", "signs of one word", "leans to"],
                           "pairs": [[number[p[0]], number[p[1]], name(p[0] + p[1])] + list(p[2:]) for p in pairs]}, "graphs": graphs}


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
        lines, wide, unsure, W2 = [], [], [], widths()
        page_middle = defaultdict(list)
        for (a, _), g in W2.items():
            page_middle[a.split(".")[0]].append(g)
        page_middle = {p: statistics.median(g) for p, g in page_middle.items()}
        for p in got:                                             # the running text only
            for l in p.lines:
                if l.kind[0] == "P" and l.words:
                    g = gaps_of(p.name, l, W2)
                    lines.append((p.name, ["?" if "?" in w else w for w in l.words]))
                    wide.append([None if x is None else x - page_middle[p.name] for x in g])
                    unsure.append([x == "," for x in l.gaps])
        out = {**model(lines, wide, unsure, order), "counts": {"words": sum(x["uses"] for x in W.values()), "different words": len(W), "words used 5 times or more": len(order), "pages": len(pages)}}
        text = json.dumps(out, ensure_ascii=False, indent=1)
        text = re.sub(r"\[\s+((?:[^\[\]{}]|\[[^\[\]{}]*\])*?)\s+\](?=,?\n)", lambda m: "[" + re.sub(r"\s*\n\s*", " ", m[1]).replace("[ ", "[").replace(" ]", "]") + "]", text)          # one row on one line
        assert json.loads(text) == out
        run.result("weights/model.json").write_text(text + chr(10), encoding="utf-8", newline="")
        print(out["counts"], out["one_or_two"]["leans"], {k: (len(g["links"]), sum(r[4] for r in g["links"]), g["links by luck"]) for k, g in out["graphs"].items()})


if __name__ == "__main__":
    main()
