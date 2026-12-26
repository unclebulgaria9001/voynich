"""Merge harvested plant identifications for the Voynich drawings into one table (data gathering only).

No word of the manuscript is given a meaning here. Each row is (folio, candidate plant, source).
Inputs: data/plants/raw/*.tsv (each has columns folio, scientific_name, common_name, source_short,
        source_url, source_confidence, note; tucker.tsv also has nahuatl_name).
Outputs: data/plants/candidates.tsv, results/plants_agreement.json, data/plants/unmapped.txt
Run: cd C:/projects/voynich && python -I src/plants_merge.py
"""
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from plants_norm import NORM, SYN, COMMON, STOP, AUTHORS

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "plants" / "raw"
OUT = ROOT / "data" / "plants" / "candidates.tsv"
RES = ROOT / "results" / "plants_agreement.json"
UNM = ROOT / "data" / "plants" / "unmapped.txt"

# Which sources count as independent "families" for agreement. Sources that only repeat another
# source (e.g. a blog quoting Sherwood) are tagged with the family of the person credited.
FAMILY_RULES = [
    (r"^Petersen|ELV-|Petersen-quoted", "Petersen-ELV-ONeill-Holm"),
    (r"Sherwood", "Sherwood"),
    (r"^Tucker", "Tucker"),
    (r"FinnishBiologist", "FinnishBiologist"),
    (r"DanaScott", "DanaScott"),
    (r"^Bax2014", "Bax"),
    (r"ONeill", "Petersen-ELV-ONeill-Holm"),
    (r"^JKPetersen", "JKPetersen"),
    (r"^Velinska2013$", "Velinska"),
    (r"Velinska", "Velinska"),
    (r"Ninja", "VoynichNinja"),
    (r"Reddit", "Reddit"),
    (r"BaxBlog-commenter", "BaxBlogCommenters"),
    (r"EvidenceLedger", "EvidenceLedger"),
    (r"Stolfi", "StolfiNotes"),
]
# Credits written inside a row that point back to another family (so a quote is not counted twice).
CREDIT_RULES = [
    (r"Sherwood", "Sherwood"),
    (r"Ethel Voynich|Petersen|O'Neill|ONeill", "Petersen-ELV-ONeill-Holm"),
    (r"Dana Scott", "DanaScott"),
    (r"Steve D", "SteveD"),
    (r"O'Donovan", "ODonovan"),
    (r"Finnish", "FinnishBiologist"),
    (r"Velinska|Ellie", "Velinska"),
    (r"Zandbergen", "Zandbergen"),
    (r"Novačna|Novacna", "Novacna"),
    (r"Mazars|Wiart", "MazarsWiart"),
    (r"Anoran|Atropa 2015|Linda|commenter", "BlogCommenters"),
    (r"Tucker", "Tucker"),
]
NEGATIVE = re.compile(r"reject|disagree|not likely|isn't|is not|probably not|doubt|weak|unlikely|ruled out|"
                      r"not a (very )?good|not similar|not much basis|wrong|not as confident|others come closer|"
                      r"closer matches exist|superficial|not completely|significant differences|don't think|"
                      r"isn't a match|not a perfect|less convincing|speculative", re.I)

# Sources that only collect other people's IDs; left out of the agreement count.
NOT_INDEPENDENT = {"EvidenceLedger"}

HERBAL_RANGES = [(1, 57), (65, 66), (87, 96)]


def norm_folio(f):
    f = f.strip()
    m = re.match(r"f?0*(\d+)([rv]\d?)(.*)", f)
    if not m:
        return f, ""
    base = "f" + m.group(1) + m.group(2)
    rest = m.group(3).strip()
    return base, rest


def section_of(folio):
    m = re.match(r"f(\d+)", folio)
    if not m:
        return "unknown"
    n = int(m.group(1))
    if n in (88, 89) or 99 <= n <= 102:
        return "pharmaceutical"
    for a, b in HERBAL_RANGES:
        if a <= n <= b:
            return "herbal"
    return "other"


def credit_of(src, note, conf):
    """The person a row says it is repeating, if any (so a quote is not counted as a new source)."""
    bits = []
    if "citing-" in src:
        bits.append(src.split("citing-", 1)[1])
    if "-via-" in src or "quoted" in src or "comment-by" in src:
        bits.append(src.split("-")[0] if "-via-" in src else src)
    m = re.search(r"credited on the page to:\s*(.*)", note)
    if m:
        bits.append(m.group(1))
    if re.search(r"follow|citing", conf):
        bits.append(conf)
    return " ".join(bits)


def family(src, credit_text):
    for pat, fam in CREDIT_RULES:
        if credit_text and re.search(pat, credit_text):
            return fam
    for pat, fam in FAMILY_RULES:
        if re.search(pat, src):
            return fam
    return src


TOKEN_SPLIT = re.compile(r";|,|\s/\s|\bor\b|\band\b|\?|\+|\[|\]|\(|\)|=")


def candidates(raw_sci, raw_common):
    """Return list of (accepted_name, common_en, how) for one raw cell."""
    out = []
    text = (raw_sci or "").strip()
    whole = re.sub(r"\s+", " ", text.lower()).strip(" ?+.")
    if whole in NORM:
        return [NORM[whole] + ("dict-whole",)] if NORM[whole][0] else []
    text = re.sub(r"\[(\w{1,2})\]", r"\1", text)          # Scam[m]onia -> Scammonia
    text = re.sub(r"\b(?:ex|in)\s+(?=[A-Z])", " ", text)
    text = re.sub(r"\b(?:var|f|subsp|ssp)\.\s+[a-z-]+", " ", text)   # drop infraspecific parts
    text = re.sub(r"\b(?:[A-Z]\.\s?){2,}", " ", text)                # author initials 'J. F.'
    text = re.sub(r"(?<=[a-z])\s+L\b\.?", " ", text)                 # 'contrajerva L.'
    text = re.sub(r"\b(?:probably\s+)?allied to\s+", " ", text)
    text = re.sub(r"\b[A-Z][a-z]{1,10}\.(?=\s|$|,|\)|&)", " ", text)   # Mill. Humb. Fr. etc.
    text = re.sub(r"\b(" + "|".join(AUTHORS) + r")\b\.?", " ", text)
    text = text.replace("&", " ")
    tokens = [t.strip(" .'\"-:") for t in TOKEN_SPLIT.split(text)]
    tokens = [re.sub(r"^(?:maybe|especially|possibly|probably|likely|closest|best match|matches|allied to|"
                     r"probably allied to|a guess:|a young|text spells|leaning|my|the|esp\.?)\s+", "", t, flags=re.I)
              for t in tokens if t]
    tokens = [t.strip(" .'\"-:") for t in tokens if t.strip(" .'\"-:")]
    genera = []
    i = 0
    while i < len(tokens):
        t = tokens[i]
        ab = re.match(r"^([A-Z])\.\s*([a-z][a-z-]+)$", t)
        if ab:
            g = next((x for x in genera if x[0] == ab.group(1)), None)
            if g:
                t = g + " " + ab.group(2)
        m2 = re.match(r"^([A-Z][a-z]+)\s+([A-Z][a-z-]+)$", t)        # 'Carlina Vulgaris' -> 'Carlina vulgaris'
        if m2 and m2.group(2) not in AUTHORS:
            t = m2.group(1) + " " + m2.group(2).lower()
        k = re.sub(r"\s+", " ", t.lower())
        if k in STOP:
            i += 1
            continue
        if k in NORM:
            if NORM[k][0]:
                out.append(NORM[k] + ("dict",))
                genera.append(NORM[k][0].split()[0])
        else:
            m = re.match(r"([A-Z][a-z]+)(?:\s+(?:x\s+)?([a-z][a-z-]+))?", t)
            if m and m.group(1).lower() not in STOP:
                g, e = m.group(1), m.group(2)
                if e in (None, "sp", "spp", "species", "var", "ssp", "subsp", "f", "l", "family"):
                    name = g
                else:
                    name = g + " " + e
                name = SYN.get(name, name)
                if name is None:
                    i += 1
                    continue
                genera.append(name.split()[0])
                out.append((name, COMMON.get(name, COMMON.get(name.split()[0], "")), "pattern"))
            else:
                out.append((None, t, "unmapped"))
        i += 1
    if not out and raw_common:
        k = raw_common.strip().lower()
        if k in NORM and NORM[k][0]:
            out.append(NORM[k] + ("dict-common",))
        else:
            out.append((None, raw_common, "unmapped"))
    # de-duplicate within the cell; drop a bare genus when a species of it is also given
    sp_genera = {c[0].split()[0] for c in out if c[0] and " " in c[0]}
    out = [c for c in out if not (c[0] and " " not in c[0] and c[0] in sp_genera)]
    seen, res = set(), []
    for c in out:
        key = (c[0] or c[1])
        if key not in seen:
            seen.add(key)
            res.append(c)
    return res


def load():
    rows = []
    for p in sorted(RAW.glob("*.tsv")):
        with p.open(encoding="utf-8") as f:
            rd = csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)
            for r in rd:
                if not r.get("folio") or r["folio"] == "folio":
                    continue
                r["_file"] = p.name
                rows.append(r)
    return rows


def main():
    rows = load()
    out, unmapped = [], defaultdict(int)
    for r in rows:
        src = (r.get("source_short") or "").strip()
        note_bits = []
        raw_sci, raw_com = r.get("scientific_name", ""), r.get("common_name", "")
        conf = (r.get("source_confidence") or "").strip()
        credit = (r.get("note") or "") + " " + src
        fam = family(src, credit_of(src, r.get("note") or "", conf))
        folios = [x for x in re.split(r"/", r["folio"]) if x.strip()]
        for fol_raw in folios:
            fol, pos = norm_folio(fol_raw)
            for name, common, how in candidates(raw_sci, raw_com):
                if name is None:
                    unmapped[common] += 1
                    continue
                nahu = (r.get("nahuatl_name") or "").strip()
                note = f"source wording: {raw_sci or raw_com}"
                if pos:
                    note += f"; position: {pos}"
                if r.get("note"):
                    note += f"; {r['note']}"
                if nahu:
                    note += f"; Nahuatl/label form given: {nahu}"
                out.append({
                    "folio": fol + (f" {pos}" if pos else ""),
                    "section": section_of(fol),
                    "scientific_name": name,
                    "common_name_english": common or raw_com,
                    "source_short": src,
                    "source_url": r.get("source_url", ""),
                    "source_confidence": conf,
                    "note": note.replace("\t", " ").replace("\n", " "),
                    "_family": fam,
                    "_fol": fol,
                    "_neg": bool(NEGATIVE.search(conf)),
                })
    # de-duplicate identical (folio, name, source)
    seen, final = set(), []
    for o in out:
        k = (o["folio"], o["scientific_name"], o["source_short"])
        if k in seen:
            continue
        seen.add(k)
        final.append(o)
    final.sort(key=lambda o: (int(re.match(r"f(\d+)", o["_fol"]).group(1)) if re.match(r"f(\d+)", o["_fol"]) else 999,
                              o["_fol"], o["scientific_name"], o["source_short"]))
    cols = ["folio", "section", "scientific_name", "common_name_english", "source_short", "source_url",
            "source_confidence", "note"]
    with OUT.open("w", encoding="utf-8", newline="\n") as f:
        f.write("\t".join(cols) + "\n")
        for o in final:
            f.write("\t".join(o[c] for c in cols) + "\n")
    UNM.write_text("\n".join(f"{v}\t{k}" for k, v in sorted(unmapped.items(), key=lambda x: -x[1])),
                   encoding="utf-8")

    # agreement: per folio, names/genera proposed (not rejected) by two or more independent families
    by_fol = defaultdict(list)
    for o in final:
        if o["_fol"].startswith("f"):
            by_fol[o["_fol"]].append(o)
    herbal_pages = set()
    for a, b in HERBAL_RANGES:
        for n in range(a, b + 1):
            if n not in (12, 88, 89, 91, 92):      # f12, f91, f92 are lost leaves; f88-f89 are pharmaceutical
                herbal_pages.update({f"f{n}r", f"f{n}v"})
    agree = {}
    for fol, lst in by_fol.items():
        sp, gen = defaultdict(set), defaultdict(set)
        for o in lst:
            if o["_neg"] or o["_family"] in NOT_INDEPENDENT:
                continue
            nm = o["scientific_name"]
            gen[nm.split()[0]].add(o["_family"])
            if " " in nm:
                sp[nm].add(o["_family"])
        s2 = {k: sorted(v) for k, v in sp.items() if len(v) >= 2}
        g2 = {k: sorted(v) for k, v in gen.items() if len(v) >= 2}
        if s2 or g2:
            agree[fol] = {"species": s2, "genus": g2}
    fol_all = sorted(by_fol)
    counts = {f: len(by_fol[f]) for f in fol_all}
    distinct = {f: len({o["scientific_name"] for o in by_fol[f]}) for f in fol_all}
    herbal_with = [f for f in fol_all if section_of(f) == "herbal"]
    res = {
        "rows": len(final),
        "distinct_candidate_names": len({o["scientific_name"] for o in final}),
        "folios_with_candidate": len(fol_all),
        "herbal_folios_with_candidate": len(herbal_with),
        "herbal_leaf_sides_with_candidate": len([p for p in herbal_pages if p in by_fol]),
        "herbal_leaf_sides_total": len(herbal_pages),
        "pharma_folios_with_candidate": len([f for f in fol_all if section_of(f) == "pharmaceutical"]),
        "mean_rows_per_folio": round(sum(counts.values()) / max(1, len(counts)), 2),
        "mean_distinct_names_per_folio": round(sum(distinct.values()) / max(1, len(distinct)), 2),
        "rows_by_source_family": dict(sorted(defaultdict(int, {k: sum(1 for o in final if o["_family"] == k)
                                                             for k in {o["_family"] for o in final}}).items())),
        "rows_marked_negative_by_source": sum(1 for o in final if o["_neg"]),
        "unmapped_tokens": sum(unmapped.values()),
        "agreement": agree,
        "per_folio_counts": counts,
        "per_folio_distinct": distinct,
        "herbal_leaf_sides_without_any_candidate": sorted(
            [p for p in herbal_pages if p not in by_fol],
            key=lambda x: (int(re.match(r"f(\d+)", x).group(1)), x)),
    }
    RES.write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k not in ("agreement", "per_folio_counts",
                                                                 "per_folio_distinct")}, indent=1))
    print("folios with agreement:", len(agree))


if __name__ == "__main__":
    main()
