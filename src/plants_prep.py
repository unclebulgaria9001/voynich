"""Turn two harvested plant-ID pages into tab-separated rows (data gathering only; no word meanings).

Inputs (text extracted from web pages, saved in data/plants/raw/):
  sh_all.txt    - Edith Sherwood's "The Voynich Botanical Plants" pages (one line per folio entry)
  velinska.txt  - Ellie Velinska's "The Voynich Manuscript: Plant ID List" blog post
Outputs: data/plants/raw/sherwood.tsv and data/plants/raw/velinska.tsv
Run: cd C:/projects/voynich && python -I src/plants_prep.py
"""
import html
import re
from pathlib import Path

RAW = Path(__file__).resolve().parent.parent / "data" / "plants" / "raw"
COLS = ["folio", "scientific_name", "common_name", "source_short", "source_url", "source_confidence", "note"]
SH_URL = "http://edithsherwood.com/voynich_botanical_plants/plant_list.php (read via web.archive.org copies, 2022-2025)"
VE_URL = "http://ellievelinska.blogspot.com/2013/07/the-voynich-manuscript-plant-id-list.html (read via web.archive.org copy 2020-01-11)"

# Sherwood entries whose first sentence has no "(Latin name)": set by hand from the same sentence.
SH_FIX = {
    "2v": ("Nymphoides", "floating heart"),
    "13r": ("Musa", "banana"),
    "16r": ("Cannabis sativa", "cannabis"),
    "16v": ("Chrysanthemum", "chrysanthemum"),
    "22v": ("Tulipa", "tulip"),
    "25r": ("Thymus serpyllum", "wild thyme"),
    "28v": ("Rhododendron", "rhododendron"),
    "31v": ("Valeriana officinalis", "valerian"),
    "34r": ("Anemone hortensis", ""),
    "52v": ("Polypodiopsida (fern, not identified)", "fern"),
    "55v": ("Brassica oleracea (cauliflower / broccoli)", "cauliflower or broccoli"),
}
# Second candidates Sherwood names inside the same entry.
SH_EXTRA = [
    ("2r", "Centaurea stoebe (C. biebersteinii)", "spotted knapweed", "could also be"),
    ("3r", "Codiaeum variegatum", "croton", "another possibility"),
    ("16v", "Achillea millefolium (red form)", "red yarrow", "could also be"),
    ("26v", "Cicer arietinum", "chickpea", "could also represent"),
]


def clean(s):
    return html.unescape(s).replace("\t", " ").strip()


def sherwood():
    rows = []
    for line in (RAW / "sh_all.txt").read_text(encoding="utf-8").splitlines():
        line = clean(line)
        m = re.match(r"Folio (\d+[rv])( (?:left|middle|right))?[,.]\s*(.*)", line)
        if not m:
            continue
        fol, pos, rest = m.group(1), (m.group(2) or "").strip(), m.group(3)
        key = fol
        if key in SH_FIX and not pos:
            sci, com = SH_FIX[key]
            conf = "unknown but may be" if key == "34r" else ""
        else:
            mm = re.match(r"(?:The )?([^()]+?)\s*\(([^)]+)\)", rest)
            if not mm:
                continue
            com, sci = mm.group(1).strip(" ,"), mm.group(2).strip()
            conf = ""
        folio = "f" + fol + (f" ({pos})" if pos else "")
        note = "Sherwood's own folio label" + ("; position as given" if pos else "")
        if fol[:2] in ("87", "89", "90", "93", "94", "95", "96") and len(fol) <= 3:
            note += "; foldout leaf: her numbering may not match the standard sub-page names (f90r1 etc.)"
        rows.append([folio, sci, com, "Sherwood2008", SH_URL, conf, note])
    for fol, sci, com, conf in SH_EXTRA:
        rows.append(["f" + fol, sci, com, "Sherwood2008", SH_URL, conf, "second candidate in the same entry"])
    return rows


def velinska():
    rows = []
    text = (RAW / "velinska.txt").read_text(encoding="utf-8")
    for line in text.splitlines():
        line = clean(line)
        m = re.match(r"Fol\.?\s?(\d+)\s?([rv])\s*(\(\d\))?\s*-?\s*(.*)", line)
        if not m or not m.group(4):
            continue
        fol = "f" + m.group(1) + m.group(2) + (" " + m.group(3) if m.group(3) else "")
        body = m.group(4)
        credit = ""
        cm = re.search(r"-\s*(?:id by\s*)?([^-]*)$", body)
        if " id by " in " " + body or "Hugh O'Neill" in body or "Ruby" in body:
            parts = re.split(r"\s+-\s*(?:id by\s*)?", body, maxsplit=1)
            if len(parts) == 2:
                body, credit = parts[0], parts[1].strip(" ,")
        mm = re.match(r"([^()]*?)\s*\(([^)]+)\)", body)
        if mm:
            com, sci = mm.group(1).strip(" -"), mm.group(2).strip()
        else:
            com, sci = body.strip(" -"), ""
        if not com and not sci:
            continue
        src = "Velinska2013" if not credit else "Velinska2013-citing"
        note = ("credited on the page to: " + credit) if credit else "blog author's own proposal"
        rows.append([fol, sci, com, src, VE_URL, "", note])
    # entries where one line credits two people: split by hand
    fixed = []
    for r in rows:
        if r[0] == "f4v" and r[2] == "Clematis":
            fixed.append(["f4v", "Clematis", "clematis", "Velinska2013-citing", VE_URL, "", "credited on the page to: Diane O'Donovan"])
            fixed.append(["f4v", "Clematis integrifolia", "solitary clematis", "Velinska2013-citing", VE_URL, "", "credited on the page to: Steve D"])
        elif r[0] == "f36r" and r[2] == "Geranium":
            fixed.append(["f36r", "Geranium", "cranesbill", "Velinska2013-citing", VE_URL, "", "credited on the page to: Ethel Voynich"])
            fixed.append(["f36r", "Geranium macrorrhizum", "zdravetz", "Velinska2013-citing", VE_URL, "", "credited on the page to: Steve D"])
        elif r[0] == "f16v" and r[2] == "Eringium":
            fixed.append(["f16v", "Eryngium", "sea holly", "Velinska2013-citing", VE_URL, "", "credited on the page to: Ethel Voynich; illustrated with E. alpinum"])
        elif r[0] == "f95r" and "Actaea" in r[1]:
            fixed.append(["f95r", "Actaea spicata", "baneberry", "Velinska2013", VE_URL, "", "genus Actaea credited on the page to Ethel Voynich; species is the blog author's"])
        else:
            fixed.append(r)
    return fixed


def write(name, rows):
    out = RAW / name
    with out.open("w", encoding="utf-8", newline="\n") as f:
        f.write("\t".join(COLS) + "\n")
        for r in rows:
            f.write("\t".join(x.replace("\t", " ") for x in r) + "\n")
    print(name, len(rows))


if __name__ == "__main__":
    write("sherwood.tsv", sherwood())
    write("velinska.tsv", velinska())
