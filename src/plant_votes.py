"""Who agrees on which plant? Counts separate groups of people, page by page. No word of the manuscript is used.

    python -I src/plant_votes.py        # data/plants/votes.csv and PLANT-NAMES.md

A group is a person, or people who worked together. Someone who passes on another's name adds no vote. AI guesses are left out.
Two websites that also claim to read the text are shown apart: the word may have helped them pick the plant.
Ethel Voynich and Theodore Petersen, both working before 1960, share many unusual names, so "voices" counts those two as one.
The four sealed leaves are left out.
"""
import csv
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEALED = re.compile(r"f(8|48|49|51)[rv]")
SAME = {"Tamus": "Dioscorea", "Imperatoria": "Peucedanum", "Chrysantemum": "Tanacetum", "Talictrum": "Thalictrum", "Hylotelephium": "Sedum",
        "Phedimus": "Sedum", "Staphysagria": "Delphinium", "Rorippa": "Nasturtium"}
AMERICAN = {"Helianthus", "Cobaea", "Psacalium", "Lantana", "Philodendron", "Spigelia", "Medeola"}
GROUPS = (("Theodore Petersen", ("Petersen(voynich.nu)", "Petersen-quoted", "citing-Theodore Petersen")), ("Ethel Voynich", ("ELV-",)),
          ("Edith Sherwood", ("Sherwood",)), ("Finnish biologist", ("FinnishBiologist", "BaxBlog-FinnishBiologist")),
          ("Ellie Velinska", ("Velinska2013", "Velinska-via", "citing-Ellie Velinska")), ("Dana Scott", ("DanaScott",)),
          ("Tucker, Talbert and Janick", ("TuckerTalbert", "TuckerJanick")), ("Hugh O'Neill", ("ONeill",)), ("Stephen Bax", ("Bax2014",)),
          ("a commenter at Cipher Mysteries", ("MarcoP-via",)), ("another commenter at Cipher Mysteries", ("Peter-via",)),
          ("a commenter on Stephen Bax's blog", ("BaxBlog-commenter",)))
PASSED_ON = ("Velinska2013-citing", "JKPetersen-citing", "JKPetersen-comment", "EvidenceLedger", "NinjaCurated")
KEYED = {"Vatne": """f1v Ranunculus f2r Eupatorium f2v Nymphaea f3r Asplenium f3v Aconitum f4r Reseda f4v Pulsatilla f5r Paris f5v Anemone f6r Vicia
 f6v Ricinus f7r Plantago f7v Erigeron f9r Brassica f9v Viola f10r Centaurea f10v Symphytum f11r Verbena f11v Ajuga f13r Petasites f14r Rumex
 f14v Levisticum f15r Cnicus f15v Verbascum f16r Artemisia f16v Eryngium f17r Agrostemma f17v Smilax f18r Aster f18v Apium f19r Polemonium
 f19v Valeriana f20r Thymus f20v Gentiana f21r Polygonum f21v Sedum f22r Pulmonaria f22v Lactuca f23r Sambucus f23v Aquilegia f24r Hieracium
 f24v Anchusa f25r Marrubium f26r Scrophularia f26v Veronica f27r Eruca f27v Nasturtium f28r Heliotropium f28v Osmunda f29r Dipsacus
 f29v Cynoglossum f30r Delphinium f30v Solanum f31v Scandix f32r Clematis f33r Mandragora f33v Peucedanum f34r Succisa f35r Helleborus
 f35v Quercus f36r Ecballium f36v Alchemilla f37r Centaurium f37v Salvia f38v Arctium f39r Inula f39v Sium f40r Lavandula f40v Sempervivum
 f41r Thalictrum f41v Oenanthe f42r Maianthemum f43r Asparagus f43v Stachys f44r Tanacetum f44v Pedicularis f45r Atriplex f45v Sedum
 f46r Ranunculus f46v Chrysanthemum f47r Laurus f47v Gentianella f50r Pimpinella f52r Menyanthes f52v Peucedanum f53r Ilex f53v Calendula
 f54r Carduus f54v Convolvulus f55r Delphinium f55v Salix f56r Lilium f56v Lithospermum f57r Geranium f65r Heracleum f65v Plantago
 f66v Geranium f87r Centaurea f90r1 Centaurea f90r2 Pimpinella f90v1 Urtica f93r Tanacetum f93v Lathyrus f94r Glechoma f94v Limonium
 f95r1 Saponaria f95r2 Pulicaria f95v2 Filipendula f95v1 Geranium f96r Daucus f96v Dioscorea""",
         "voynichdoc": """f10r Orchis f4v Glycyrrhiza f4r Thymus f20v Centaurea f38r Dracunculus f32r Cichorium f28r Rubus f27v Papaver f9v Viola
 f53r Helleborus f5v Peganum f14v Cupressus f3v Delphinium f25v Gentiana f1v Verbascum f2v Nelumbo f11v Plantago f5r Anacyclus f2r Senna"""}


def group(name):
    for g, starts in GROUPS:
        for s in starts:
            if name.startswith(s) or (s.startswith("citing") and s in name):
                return g
    if name.startswith("JKPetersen-citing-Edith Sherwood"):
        return "Edith Sherwood"
    return None if name.startswith(PASSED_ON) else "Voynich Portal blog" if name.startswith("JKPetersen") else name


def votes():
    page, english = defaultdict(lambda: defaultdict(set)), defaultdict(lambda: defaultdict(int))
    for x in json.loads((ROOT / "data/plants/candidates_merged.json").read_text(encoding="utf-8")):
        name = "passed on" if x["source_short"].startswith("Velinska2013-citing") else x["source_short"]
        g = None if name == "passed on" else group(name)
        words = (x["scientific_name"] or "").replace("?", "").split()
        if x["source"] != "published" or x["section"] != "herbal" or not g or not words or SEALED.match(x["folio"]) or re.search(r"\bnot\b", x["source_confidence"] or ""):
            continue
        genus = SAME.get(words[0], words[0])
        page[x["folio"]][genus].add(g)
        if x["common_name_english"]:
            english[genus][x["common_name_english"]] += 1
    return page, english


def voices(who):
    return len({"early notes" if w in ("Ethel Voynich", "Theodore Petersen") else w for w in who})


def ranked():
    page, english = votes()
    keyed = {k: dict(zip(v.split()[::2], v.split()[1::2])) for k, v in KEYED.items()}
    out = []
    for f, names in page.items():
        everyone = set().union(*names.values())
        best = sorted(names.items(), key=lambda x: (-len(x[1]), x[0]))
        for genus, who in best:
            if len(who) >= 2:
                out.append({"page": f, "plant": genus, "english": max(english[genus], key=english[genus].get) if english[genus] else "", "voices": voices(who), "groups": len(who),
                            "named any plant": len(everyone), "who": "; ".join(sorted(who)), "also said by a site that claims to read the text":
                            "; ".join(k for k, v in keyed.items() if v.get(f) == genus), "american": genus in AMERICAN})
    out.sort(key=lambda r: (r["american"], -r["voices"], -r["groups"], -r["groups"] / r["named any plant"], int(re.search(r"\d+", r["page"])[0])))
    return out, page, keyed


if __name__ == "__main__":
    rows, page, keyed = ranked()
    with (ROOT / "data/plants/votes.csv").open("w", encoding="utf-8", newline="\n") as f:
        w = csv.DictWriter(f, rows[0], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    strong = [r for r in rows if r["voices"] >= 2 and not r["american"]]
    top = {r["page"] for r in strong}
    line = "| {} | {} | {} | {} | {} | {} | {} |".format
    keep = [line(n, r["page"], r["plant"] + (f" ({r['english']})" if r["english"] else ""), r["voices"], f"{r['groups']} of {r['named any plant']}", r["who"],
                 r["also said by a site that claims to read the text"] or "-") for n, r in enumerate(strong, 1)]
    same = {k: (sum(v[f] in page.get(f, {}) for f in v), len(v)) for k, v in keyed.items()}
    text = (ROOT / "data/plants/names_page.txt").read_text(encoding="utf-8")
    text = text.format(pages=len(page), agreed=len(top), rows=len(strong), three=len({r["page"] for r in strong if r["voices"] >= 3}),
                       early=sum(r["voices"] == 1 for r in rows), v=same["Vatne"], d=same["voynichdoc"], table="\n".join(keep))
    (ROOT / "PLANT-NAMES.md").write_text(text, encoding="utf-8", newline="\n")
    print(text)
