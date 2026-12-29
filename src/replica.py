"""A MADE-UP copy of the manuscript: the same pages, lines and word counts, filled with invented remedies. It is not a reading.

    python -I src/replica.py build     # -> replica/book.json, replica/index.html
    python -I src/replica.py score     # -> replica/scores.json: loose spelling and many words for one thing, seen by the frozen finder?

The page shapes come from data/outside/fakebooks/layout.json, which holds no words. The manuscript is not read. Every page gets a plant,
a sky or a bath to talk about: the plant people agree on (data/plants/votes.csv) where there is one, else one picked by chance. The
sentences are built from replica/thesaurus.txt, so each word has three sides: what it means, which of its synonyms, how it is spelt.
"""
import csv
import json
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
HOME = ROOT / "replica"
LANGS = ("English", "Latin", "Italian", "German")
GENUS = {"Dioscorea": "black bryony", "Centaurea": "knapweed", "Viola": "wild pansy", "Nymphaea": "water lily", "Paris": "herb paris", "Plantago": "plantain",
         "Atropa": "nightshade", "Botrychium": "moonwort", "Cannabis": "hemp", "Polygonum": "knotgrass", "Tanacetum": "feverfew", "Prunella": "self heal",
         "Silene": "campion", "Ricinus": "castor", "Veronica": "speedwell", "Urtica": "nettle", "Nigella": "love in a mist", "Helleborus": "hellebore",
         "Aster": "aster", "Arum": "arum", "Solanum": "bittersweet", "Fumaria": "fumitory", "Petasites": "butterbur", "Sempervivum": "houseleek",
         "Eryngium": "sea holly", "Pulmonaria": "lungwort", "Aquilegia": "columbine", "Matricaria": "chamomile", "Potentilla": "cinquefoil",
         "Coriandrum": "coriander", "Daucus": "wild carrot"}
S = {"plant": ["the PLANT grow in the PLACE and in the PLACE", "it is LOOK and LOOK in all the PART", "the PART is LOOK and the PART is LOOK", "take the PART of the PLANT when it is LOOK",
               "DO the PART in STUFF and DO it with STUFF", "it heal the ILL of the BODY", "drink it COUNT in the SKY for the ILL", "lay it with cloth in the BODY for ILL",
               "the PLANT is SAY for BODY and for BODY", "not give it for the child or the woman when the ILL is great", "the PART with STUFF is SAY for ILL", "then strain it and give COUNT cup in the SKY"],
     "sky": ["the sun is in the sign of the SKY", "the moon is LOOK in the SKY and LOOK in the SKY", "COUNT star is in the heaven in the SKY", "when the star is LOOK take the PART of the PLANT", "it is SAY for the BODY in the SKY",
             "the SKY is LOOK and the SKY is LOOK", "not DO in the SKY when the moon is great"],
     "bath": ["the woman wash in the bath in the SKY", "the water is LOOK and LOOK", "it heal the ILL of the womb and of the BODY", "put PART of PLANT in the water and warm it", "then dry the skin with cloth and lay STUFF in the BODY",
              "wash the BODY COUNT in the SKY for ILL", "the bath is SAY for the BODY and for the BODY"],
     "recipe": ["take PART of PLANT and PART of PLANT and COUNT cup of STUFF", "DO all in the pot with STUFF", "then strain it and drink COUNT in the SKY for the ILL", "it heal the BODY and the ILL of the BODY",
                "take PART of PLANT with STUFF and DO it", "for the ILL of the BODY it is SAY", "mix it with STUFF and lay it in the BODY"]}
KIND = {"herbal": "plant", "stars": "recipe", "pharmaceutical": "recipe", "balneological": "bath", "text only": "recipe"}


def thesaurus():
    out, groups = {}, {}
    for r in (HOME / "thesaurus.txt").read_text(encoding="utf-8").splitlines():
        if r and r[0] != "#":
            c, g, *words = r.split("|")
            out[c] = [w.split("/") for w in words]
            groups.setdefault(g, []).append(c)
    out["put"] = out["lay"]
    return out, groups


LABEL = {"Lc": ("pot", "stuff"), "Lf": ("PLANT",), "Ls": ("star", "sky"), "Lz": ("day", "sky"), "Ln": ("woman", "body"), "Lt": ("water", "stuff")}


def ideas(seed=1, labels=False):
    """[(page, topic plant, picked by, [(line, starts paragraph, [concept, ...]), ...])]: what each word place is about, before any language.

    With labels=True the labels are filled too, and a remedy after a row of labelled plants uses those plants. Each line is then (kind, ...)."""
    rng, (_, groups) = random.Random(f"replica {seed}"), thesaurus()
    agreed = {}
    for r in csv.DictReader((ROOT / "data/plants/votes.csv").open(encoding="utf-8")):
        if int(r["voices"]) >= 2 and r["plant"] in GENUS:
            agreed.setdefault(r["page"], GENUS[r["plant"]])
    book = []
    for p in json.loads((ROOT / "data/outside/fakebooks/layout.json").read_text(encoding="utf-8"))["pages"]:
        lines = [l for l in p["lines"] if l["count"] and (l["kind"][0] == "P" or labels)]
        if not lines:
            continue
        kind, plant = KIND.get(p["section"], "sky"), agreed.get(p["name"]) or rng.choice(groups["plant"])
        near = {g: rng.sample(groups[g], min(k, len(groups[g]))) for g, k in (("ill", 3), ("body", 4), ("look", 5), ("part", 4), ("stuff", 4), ("place", 2), ("sky", 4), ("do", 5), ("say", 2), ("count", 3))}
        flow, out, row, open_row = [], [], [], False

        def sentence():
            for w in rng.choice(S[kind]).split():
                yield (plant if kind == "plant" or rng.random() < .3 else rng.choice(row or groups["plant"])) if w == "PLANT" else rng.choice(near[w.lower()]) if w.isupper() else w
        for l in lines:
            if labels and l["kind"][0] != "P":
                if l["kind"] == "Lf":
                    row, open_row = row if open_row else [], True
                    ws = [rng.choice(groups["plant"])]
                    row.append(ws[0])
                    ws += [rng.choice(groups["part"]) for _ in range(l["count"] - 1)]
                else:
                    first, more = LABEL.get(l["kind"], ("sign", "sky")) if l["count"] > 1 else (None, LABEL.get(l["kind"], ("sign", "sky"))[-1])
                    ws = ([first] if first else []) + [rng.choice(groups[more]) for _ in range(l["count"] - bool(first))]
                out.append((l["kind"], True, ws))
                continue
            open_row = False
            if l["starts"]:
                flow = []
            while len(flow) < l["count"]:
                flow += sentence()
            out.append((l["kind"] if labels else l["number"], bool(l["starts"]), flow[:l["count"]]))
            flow = flow[l["count"]:]
        book.append((p["name"], plant if kind == "plant" else kind, "people agree" if kind == "plant" and p["name"] in agreed else "picked by chance" if kind == "plant" else "topic", out))
    return book


SOUND = [("ph", "f"), ("ck", "k"), ("ee", "ea"), ("y", "i"), ("c", "k"), ("u", "v"), ("ae", "e"), ("ll", "l"), ("tt", "t"), ("i", "y"), ("th", "t"), ("s", "z"), ("e", "")]


def misspell(w, rng):
    can = [(a, b) for a, b in SOUND if a in w[1:]]
    if can:
        a, b = rng.choice(can)
        return w[0] + w[1:].replace(a, b, 1)
    k = rng.randrange(len(w))
    return w[:k] + w[k] + w[k:]


def physical():
    """page -> the facts of the object itself, from the page shapes: leaf, gathering, scribe, writing style."""
    ps = json.loads((ROOT / "data/outside/fakebooks/layout.json").read_text(encoding="utf-8"))["pages"]
    return {p["name"]: {"leaf": p["leaf"][1:], "gathering": p["quire"], "scribe": p["hand"], "style": p["language"]} for p in ps}


def build():
    words, groups = thesaurus()
    rng, pages, facts = random.Random("the look of the replica"), [], physical()
    for name, topic, why, lines in ideas(labels=True):
        pages.append({"page": name, "about": topic, "why": why, **facts[name], "lines": [[int(s), k] + [[c, rng.randrange(6), int(rng.random() < .2)] for c in cs] for k, s, cs in lines]})
    spell = {}
    for c, by in words.items():
        spell[c] = [[[w, misspell(w, random.Random(w))] for w in ws] for ws in by]
    data = {"made up": "Invented text in the shape of the manuscript's pages. Not a reading.", "languages": LANGS, "groups": groups, "words": spell, "pages": pages}
    (HOME / "book.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8", newline="")
    page = (HOME / "page.html").read_text(encoding="utf-8").replace("/*DATA*/", json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    (HOME / "index.html").write_text(page, encoding="utf-8", newline="")
    print(len(pages), "pages;", sum(len(l) - 2 for p in pages for l in p["lines"]), "words;", len(words), "ideas;", sum(p["why"] == "people agree" for p in pages), "agreed plants")


def in_code(book, synonyms, loose, seed, scribes=False):
    """Each synonym has its own made-up word, learned by heart. `loose`: the chance that a use comes out with one or two signs changed.
    `scribes`: each scribe has favourites, and uses one of their own two words for a thing 8 times in 10."""
    import round36_finder_text as T
    import round48_books as b
    rng = random.Random(f"code {seed} {synonyms} {loose}")
    bank = [w for w, _ in Counter(w for r in b.rows("book_001") for w in r[2]).most_common(3000) if len(w) > 1]      # a made-up book's words, not the manuscript's
    signs = sorted({s for w in bank for s in T.spell(w)})
    use, code, out = Counter(c for *_, ls in book for *_, cs in ls for c in cs), {}, []
    order, facts = iter(bank), physical()
    for c, _ in use.most_common():
        code[c] = [next(order) for _ in range(synonyms)]
    for name, *_, lines in book:
        for number, _, cs in lines:
            ws = []
            for c in cs:
                own = random.Random(f"{facts[name]['scribe']} {c} {seed}").sample(code[c], min(2, synonyms)) if scribes else code[c]
                w = rng.choice(own if rng.random() < .8 else code[c])
                if rng.random() < loose:
                    g = list(T.spell(w))
                    for _ in range(rng.choice((1, 1, 2))):
                        k = rng.randrange(len(g))
                        g[k:k + 1] = rng.choice(([rng.choice(signs)], [g[k], rng.choice(signs)], [] if len(g) > 2 else [g[k]]))
                    w = "".join(g)
                ws.append(w)
            out.append((name, number, ws))
    return out


def score():
    import round48_books as b
    got = []
    for syn, loose, scribes in [(*x, False) for x in ((1, 0), (4, 0), (1, .25), (4, .25), (1, .5), (4, .5), (12, .25), (12, .5), (4, .75), (12, .75))] + [(4, .25, True), (4, .5, True), (12, .25, True), (12, .5, True)]:
        row = {"words for each thing": syn, "spelt loosely": loose, "scribes have favourites": scribes, "scores": [], "different words": [], "used once": []}
        for seed in (1, 2, 3):
            book = b.changed(in_code(ideas(seed), syn, loose, seed, scribes), b.COPYING, 0, f"replica {seed}")
            n = Counter(w for r in book for w in r[2])
            row["scores"].append(b.running(b.typed(book, f"replica {seed}", "first")))
            row["different words"].append(len(n))
            row["used once"].append(round(sum(v == 1 for v in n.values()) / len(n), 3))
        got.append(row)
        print(row, flush=True)
    (HOME / "scores.json").write_text(json.dumps(got, indent=1), encoding="utf-8", newline="")


if __name__ == "__main__":
    {"build": build, "score": score}[sys.argv[1]]()
