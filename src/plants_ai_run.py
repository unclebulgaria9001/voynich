"""Merge the plant names three AI models gave from photographs of the open plant pages with the published
plant identifications, and measure how far the models agree (data gathering only; no word of the manuscript
is given a meaning).

Inputs:  data/plants/ai/{opus55,sonnet55,gemini31pro}/<page>.json   (model answers, one per page)
         data/plants/candidates.tsv, data/plants/names.tsv          (published table, made by plants_merge.py)
Outputs: data/plants/ai_candidates.json     per page, ranked candidates (AI and published) with old names
         data/plants/candidates_merged.json the published rows plus the AI rows, each with a "source" field
         results/plants_ai.json             parse log, name mapping, agreement numbers and shuffle baselines

Rules fixed BEFORE any agreement number was looked at:
  * A name is "species level" if it has a second word (Genus species); its genus is its first word.
  * Published rows the source itself rejected or doubted (the NEGATIVE pattern of plants_merge.py) are left out
    of every match and of the source count. They stay in candidates_merged.json unchanged.
  * Combined rank, per page, best first, sorted on this key (descending, ties by name):
      1. number of independent sources naming the exact name: each published source family counts 1
         (EvidenceLedger, which only repeats others, counts 0); the two Claude models (Opus 5.5 and Sonnet 5.5)
         together count 1, because they come from one maker; Gemini 3.1 Pro counts 1;
      2. number of AI models naming it (0-3);
      3. sum of AI confidences (high 3, medium 2, low 1);
      4. number of published rows (not rejected) naming it;
      5. best (smallest) position in any AI list, as a negative number.
  * A second rank, "rank_published_first", was added after the first run at the coordinator's request: every
    candidate in the published table comes before every AI-only one; inside each group the first rank's order holds.
  * Shuffle baselines: each model's answer lists are dealt to pages at random, each model independently,
    10,000 times, seed 20261226. The p-value is (number of shuffles at or above the real count + 1) / 10,001.

    python -I src/plants_ai_run.py
"""
import csv
import json
import random
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from plants_norm import SYN
from plants_merge import NEGATIVE, NOT_INDEPENDENT, credit_of, family, section_of

ROOT = Path(__file__).resolve().parent.parent
PL = ROOT / "data" / "plants"
AI = PL / "ai"
MODELS = ["opus55", "sonnet55", "gemini31pro"]
MODEL_FAMILY = {"opus55": "AI-Claude", "sonnet55": "AI-Claude", "gemini31pro": "AI-Gemini"}
CONF = {"high": 3, "medium": 2, "low": 1}
SEED = 20261226
N_SHUFFLE = 10000

# Extra name changes for names that only the AI answers use (accepted names as of 2026, general knowledge).
AI_SYN = {
    "Hieracium pilosella": "Pilosella officinarum",
    "Cynara scolymus": "Cynara cardunculus",
    "Leuzea conifera": "Rhaponticum coniferum",
}
# Names that are not a genus or species (a family, a larger group): listed, not mapped.
NOT_GENUS = re.compile(r"aceae$|opsida$|ales$|phyta$", re.I)
RECOG = re.compile(r"voynich|manuscript|codex|recogni[sz]|beinecke|published|identified by|as proposed", re.I)


def tidy(raw):
    """Model wording -> accepted name, or (None, reason)."""
    s = re.sub(r"\(.*?\)", "", raw or "").strip()
    s = re.sub(r"\b(species|spp?\.?|sp\.|L\.|agg\.)$", "", s).strip()
    s = re.sub(r"\s+", " ", s)
    if not s:
        return None, "empty"
    parts = s.split(" ")
    if NOT_GENUS.search(parts[0]):
        return None, "a family or larger group, not a genus"
    if not re.match(r"^[A-Z][a-z]+$", parts[0]):
        return None, "first word is not a genus"
    if len(parts) >= 2:
        if parts[1] in ("x", "×") and len(parts) >= 3:
            s = f"{parts[0]} x {parts[2].lower()}"
        elif re.match(r"^[a-z][a-z-]+$", parts[1]):
            s = f"{parts[0]} {parts[1]}"
        else:
            return None, "second word is not a species epithet"
    new = AI_SYN.get(s, SYN.get(s, s))
    if " " not in s and " " in new:     # never turn a genus-only answer into a species (SYN maps Carlina so)
        new = s
    return new, ""


def extract(text):
    """Parse one answer. Returns (dict, status). Falls back to pulling complete candidates out of cut-off text."""
    t = text.strip()
    t = re.sub(r"^```(?:json)?\s*", "", t)
    t = re.sub(r"\s*```\s*$", "", t)
    try:
        return json.loads(t), "ok" if t == text.strip() else "ok after removing a code fence"
    except json.JSONDecodeError:
        pass
    d = {"drawing": "", "candidates": []}
    m = re.search(r'"drawing"\s*:\s*"((?:[^"\\]|\\.)*)"', t)
    if m:
        d["drawing"] = m.group(1)
    for blk in re.split(r'(?=\{\s*"scientific_name")', t)[1:]:
        c = {}
        for k in ("scientific_name", "english", "confidence", "why"):
            mm = re.search(rf'"{k}"\s*:\s*"((?:[^"\\]|\\.)*)"', blk)
            if mm:
                c[k] = mm.group(1)
        pn = {}
        for lang in ("latin", "italian", "german"):
            mm = re.search(rf'"{lang}"\s*:\s*\[([^\]]*)\]', blk)
            if mm:
                pn[lang] = re.findall(r'"((?:[^"\\]|\\.)*)"', mm.group(1))
        c["period_names"] = pn
        if c.get("scientific_name") and c.get("confidence"):
            d["candidates"].append(c)
    return d, "cut off; kept the complete candidates only"


def load_ai():
    answers, log, unmapped, renamed = {}, [], [], []
    for m in MODELS:
        answers[m] = {}
        for f in sorted((AI / m).glob("*.json")):
            page = f.stem
            d, status = extract(f.read_text(encoding="utf-8"))
            cands = []
            for i, c in enumerate(d.get("candidates") or []):
                raw = (c.get("scientific_name") or "").strip()
                name, why_not = tidy(raw)
                if name is None:
                    unmapped.append({"model": m, "page": page, "wording": raw, "reason": why_not})
                    continue
                if name != raw:
                    renamed.append({"model": m, "page": page, "wording": raw, "mapped_to": name})
                conf = (c.get("confidence") or "").strip().lower()
                cands.append({"name": name, "wording": raw, "position": i + 1,
                              "confidence": conf if conf in CONF else "low",
                              "english": c.get("english", ""), "why": c.get("why", ""),
                              "period_names": c.get("period_names") or {}})
            text = (d.get("drawing") or "") + " " + " ".join(c["why"] for c in cands)
            answers[m][page] = {"drawing": d.get("drawing", ""), "candidates": cands,
                                "said_it_recognised": bool(RECOG.search(text))}
            log.append({"model": m, "page": page, "status": status, "n": len(cands)})
    return answers, log, unmapped, renamed


def load_published():
    rows = list(csv.DictReader((PL / "candidates.tsv").open(encoding="utf-8"), delimiter="\t"))
    by_page = defaultdict(list)
    for r in rows:
        m = re.match(r"(f\d+[rv])", r["folio"])
        neg = bool(NEGATIVE.search(r["source_confidence"]))
        fam = family(r["source_short"], credit_of(r["source_short"], r["note"], r["source_confidence"]))
        r2 = dict(r, _family=fam, _neg=neg)
        if m:
            by_page[m.group(1)].append(r2)
    return rows, by_page


def load_names():
    out = {}
    for r in csv.DictReader((PL / "names.tsv").open(encoding="utf-8"), delimiter="\t"):
        for nm in re.split(r",\s*", r["covers_in_candidates"]):
            nm = nm.strip()
            if nm and "(" not in nm:
                out.setdefault(nm, r)
        out.setdefault(r["candidate"], r)
    return out


_CACHE = {}


def sets(cands, top=False):
    """(species set, genus set) of a candidate list, or of its first entry only when top=True. Cached."""
    k = (id(cands), top)
    if k not in _CACHE:
        cs = cands[:1] if top else cands
        _CACHE[k] = ({c["name"] for c in cs if " " in c["name"]}, {c["name"].split()[0] for c in cs}, cands)
    return _CACHE[k][:2]


def shuffle_test(obs_fn, lists_by_model, pages, rng):
    """obs_fn(assign) -> count, where assign[m][page] is a list of candidates. Deal each model's lists to pages."""
    real = obs_fn({m: {p: lists_by_model[m][p] for p in pages} for m in lists_by_model})
    null = []
    for _ in range(N_SHUFFLE):
        assign = {}
        for m in lists_by_model:
            vals = [lists_by_model[m][p] for p in pages]
            rng.shuffle(vals)
            assign[m] = dict(zip(pages, vals))
        null.append(obs_fn(assign))
    null.sort()
    return {"real": real, "pages": len(pages), "shuffle_mean": round(sum(null) / len(null), 2),
            "shuffle_95th": null[int(0.95 * len(null))],
            "p": round((sum(1 for x in null if x >= real) + 1) / (len(null) + 1), 4)}


def main():
    rng = random.Random(SEED)
    answers, log, unmapped, renamed = load_ai()
    pub_rows, pub = load_published()
    names = load_names()
    pages_all = sorted({p for m in MODELS for p in answers[m]}, key=lambda x: (int(x[1:-1]), x))
    missing = {m: [p for p in pages_all if p not in answers[m]] for m in MODELS}

    # ---- per model summary
    per_model = {}
    for m in MODELS:
        a = answers[m]
        conf = defaultdict(int)
        for p in a:
            for c in a[p]["candidates"]:
                conf[c["confidence"]] += 1
        per_model[m] = {
            "pages_asked_and_answered": len(a),
            "pages_with_a_name": sum(1 for p in a if a[p]["candidates"]),
            "pages_empty": sum(1 for p in a if not a[p]["candidates"]),
            "names_given": sum(len(a[p]["candidates"]) for p in a),
            "species_level": sum(1 for p in a for c in a[p]["candidates"] if " " in c["name"]),
            "genus_only": sum(1 for p in a for c in a[p]["candidates"] if " " not in c["name"]),
            "confidence": dict(conf),
            "top_choice_confidence": dict(
                (k, sum(1 for p in a if a[p]["candidates"] and a[p]["candidates"][0]["confidence"] == k))
                for k in CONF),
            "answers_saying_they_recognised_the_manuscript": sum(1 for p in a if a[p]["said_it_recognised"]),
            "parse_problems": [x for x in log if x["model"] == m and x["status"] != "ok"],
        }

    lists = {m: {p: answers[m][p]["candidates"] for p in answers[m]} for m in MODELS}

    # ---- model-to-model agreement
    p3 = [p for p in pages_all if all(p in answers[m] for m in MODELS)]

    def k_share(level, k, top=False):
        def f(assign):
            n = 0
            for p in p3:
                cnt = defaultdict(int)
                for m in MODELS:
                    sp, ge = sets(assign[m][p], top)
                    for x in (sp if level == "species" else ge):
                        cnt[x] += 1
                if cnt and max(cnt.values()) >= k:
                    n += 1
            return n
        return f

    agree = {}
    for top in (False, True):
        for level in ("species", "genus"):
            for k in (2, 3):
                key = f"{'top_choice' if top else 'any_candidate'}_{level}_{k}_of_3"
                agree[key] = shuffle_test(k_share(level, k, top), lists, p3, rng)

    def pair_share(m1, m2, level, top=False):
        def f(assign):
            n = 0
            for p in assign[m1]:
                s1, g1 = sets(assign[m1][p], top)
                s2, g2 = sets(assign[m2][p], top)
                if (s1 & s2) if level == "species" else (g1 & g2):
                    n += 1
            return n
        return f

    pairs = {}
    for i, m1 in enumerate(MODELS):
        for m2 in MODELS[i + 1:]:
            pp = [p for p in pages_all if p in answers[m1] and p in answers[m2]]
            sub = {m1: lists[m1], m2: lists[m2]}
            for level in ("species", "genus"):
                pairs[f"{m1}+{m2}_any_candidate_{level}"] = shuffle_test(pair_share(m1, m2, level), sub, pp, rng)

    # ---- against the published identifications
    pubsets = {}
    for p in pages_all:
        good = [r for r in pub.get(p, []) if not r["_neg"]]
        sp = {r["scientific_name"] for r in good if " " in r["scientific_name"]}
        ge = {r["scientific_name"].split()[0] for r in good}
        pubsets[p] = (sp, ge)
    pp_pub = [p for p in pages_all if pubsets[p][1]]

    def vs_pub(ms, level, top=False):
        def f(assign):
            n = 0
            for p in pp_pub:
                hit = False
                for m in ms:
                    if p not in assign[m]:
                        continue
                    sp, ge = sets(assign[m][p], top)
                    if (sp & pubsets[p][0]) if level == "species" else (ge & pubsets[p][1]):
                        hit = True
                n += hit
            return n
        return f

    vs = {}
    for ms_name, ms in [("opus55", ["opus55"]), ("sonnet55", ["sonnet55"]), ("gemini31pro", ["gemini31pro"]),
                        ("any_of_three", MODELS)]:
        pp = [p for p in pp_pub if all(p in answers[m] for m in ms)]
        sub = {m: lists[m] for m in ms}
        for level in ("species", "genus"):
            for top in (False, True):
                key = f"{ms_name}_{'top_choice' if top else 'any_candidate'}_{level}"
                g = vs_pub(ms, level, top)

                def fn(assign, g=g, pp=pp):
                    return g({m: {p: assign[m][p] for p in pp} for m in assign})
                vs[key] = shuffle_test(fn, sub, pp, rng)

    # second way, for the published match: keep the model answers fixed and deal the published lists instead
    second = {}
    for level in ("species", "genus"):
        real = vs_pub(MODELS, level)({m: lists[m] for m in MODELS})
        null = []
        for _ in range(N_SHUFFLE):
            vals = [pubsets[p] for p in pp_pub]
            rng.shuffle(vals)
            saved = dict(pubsets)
            pubsets.update(dict(zip(pp_pub, vals)))
            null.append(vs_pub(MODELS, level)({m: lists[m] for m in MODELS}))
            pubsets.update(saved)
        null.sort()
        second[f"any_of_three_any_candidate_{level}_published_lists_shuffled"] = {
            "real": real, "pages": len(pp_pub), "shuffle_mean": round(sum(null) / len(null), 2),
            "shuffle_95th": null[int(0.95 * len(null))],
            "p": round((sum(1 for x in null if x >= real) + 1) / (len(null) + 1), 4)}

    # ---- per page candidates and combined rank
    page_out, merged_ai_rows, page_scores = {}, [], []
    for p in pages_all:
        cand = {}
        for m in MODELS:
            if p not in answers[m]:
                continue
            for c in answers[m][p]["candidates"]:
                e = cand.setdefault(c["name"], {"name": c["name"], "models": {}, "published_families": set(),
                                                "published_rows": 0, "published_rejected_rows": 0})
                if m not in e["models"]:
                    e["models"][m] = {k: c[k] for k in ("confidence", "position", "english", "why", "wording",
                                                        "period_names")}
        for r in pub.get(p, []):
            e = cand.setdefault(r["scientific_name"], {"name": r["scientific_name"], "models": {},
                                                       "published_families": set(), "published_rows": 0,
                                                       "published_rejected_rows": 0})
            if r["_neg"]:
                e["published_rejected_rows"] += 1
                continue
            e["published_rows"] += 1
            if r["_family"] not in NOT_INDEPENDENT:
                e["published_families"].add(r["_family"])
        out = []
        for e in cand.values():
            ai_fams = {MODEL_FAMILY[m] for m in e["models"]}
            n_src = len(e["published_families"]) + len(ai_fams)
            conf = sum(CONF[v["confidence"]] for v in e["models"].values())
            best = min([v["position"] for v in e["models"].values()] or [99])
            key = (n_src, len(e["models"]), conf, e["published_rows"], -best)
            nm = names.get(e["name"])
            out.append((key, {
                "name": e["name"],
                "level": "species" if " " in e["name"] else "genus",
                "independent_sources": n_src,
                "ai_models": sorted(e["models"], key=MODELS.index),
                "ai_confidence_sum": conf,
                "in_published_table": e["published_rows"] > 0,
                "published_families": sorted(e["published_families"]),
                "published_rows": e["published_rows"],
                "published_rows_rejected_by_their_source": e["published_rejected_rows"],
                "ai_detail": e["models"],
                "period_names_from_names_tsv": ({k: nm[k] for k in ("latin_medieval_pharmacy", "italian", "german",
                                                                    "other_languages", "source_status")}
                                                if nm else None),
            }))
        out.sort(key=lambda x: (tuple(-v for v in x[0]), x[1]["name"]))
        ranked = []
        for i, (_k, d) in enumerate(out):
            if d["published_rows"] == 0 and not d["ai_models"]:
                continue        # only rejected published rows: kept out of the ranked list
            d["rank"] = len(ranked) + 1
            ranked.append(d)
        # second rank (added on request after the first run): any published candidate outranks an AI-only one;
        # inside each group the order of the pre-fixed rank is kept.
        for i, d in enumerate(sorted(ranked, key=lambda d: (not d["in_published_table"], d["rank"]))):
            d["rank_published_first"] = i + 1
        answered = [m for m in MODELS if p in answers[m]]
        page_out[p] = {"section": section_of(p), "models_answered": answered,
                       "models_missing": [m for m in MODELS if m not in answered],
                       "drawing_descriptions": {m: answers[m][p]["drawing"] for m in answered},
                       "candidates": ranked}
        # agreement strength for the top/bottom ten (only pages all three answered)
        if p in p3:
            sp_cnt, ge_cnt = defaultdict(int), defaultdict(int)
            for m in MODELS:
                sp, ge = sets(answers[m][p]["candidates"])
                for x in sp:
                    sp_cnt[x] += 1
                for x in ge:
                    ge_cnt[x] += 1
            best_sp = max(sp_cnt.values()) if sp_cnt else 0
            best_ge = max(ge_cnt.values()) if ge_cnt else 0
            named = sum(1 for m in MODELS if answers[m][p]["candidates"])
            top = ranked[0] if ranked else None
            page_scores.append({"page": p, "best_species_models": best_sp, "best_genus_models": best_ge,
                                "models_naming_something": named,
                                "shared_species": sorted(k for k, v in sp_cnt.items() if v >= 2),
                                "shared_genera": sorted(k for k, v in ge_cnt.items() if v >= 2),
                                "top_ranked": top["name"] if top else None,
                                "top_ranked_in_published": bool(top and top["in_published_table"]),
                                "ai_conf_sum_top": (top["ai_confidence_sum"] if top else 0)})
        for m in answered:
            n = len(answers[m][p]["candidates"])
            for c in answers[m][p]["candidates"]:
                merged_ai_rows.append({
                    "folio": p, "section": section_of(p), "scientific_name": c["name"],
                    "common_name_english": c["english"], "source_short": f"AI-{m}",
                    "source_url": f"data/plants/ai/{m}/{p}.json (local; model guess from a photograph)",
                    "source_confidence": c["confidence"],
                    "note": (f"model guess from the drawing only; position {c['position']} of {n}; why: {c['why']}"
                             + (f"; model wrote: {c['wording']}" if c["wording"] != c["name"] else "")
                             ).replace("\t", " ").replace("\n", " "),
                    "source": "ai"})

    strong = sorted(page_scores, key=lambda s: (-s["best_species_models"], -s["best_genus_models"],
                                                -s["ai_conf_sum_top"], int(s["page"][1:-1]), s["page"]))
    weak = sorted(page_scores, key=lambda s: (s["best_genus_models"], s["best_species_models"],
                                              -s["models_naming_something"], int(s["page"][1:-1]), s["page"]))

    merged = [dict({k: r[k] for k in ("folio", "section", "scientific_name", "common_name_english",
                                      "source_short", "source_url", "source_confidence", "note")},
                   source="published") for r in pub_rows] + merged_ai_rows
    (PL / "candidates_merged.json").write_text(json.dumps(merged, indent=1, ensure_ascii=False), encoding="utf-8")
    (PL / "ai_candidates.json").write_text(json.dumps({
        "about": "Per page: candidate plants from three AI models (guesses from a photograph of the drawing) and "
                 "from the published table, with two ranks: rank (pre-fixed rule) and rank_published_first (published names "
                 "first). Rules: see src/plants_ai_run.py docstring. "
                 "Candidates for a test, not identifications.",
        "pages": page_out}, indent=1, ensure_ascii=False), encoding="utf-8")

    in_pub_names = {r["scientific_name"] for r in pub_rows}
    ai_names = {c["name"] for m in MODELS for p in answers[m] for c in answers[m][p]["candidates"]}
    res = {
        "seed": SEED, "shuffles": N_SHUFFLE,
        "pages_asked": len(pages_all), "pages_all_three_answered": len(p3),
        "missing_pages": missing,
        "per_model": per_model,
        "names": {"distinct_ai_names": len(ai_names),
                  "distinct_ai_names_in_published_table": len(ai_names & in_pub_names),
                  "distinct_ai_names_new": sorted(ai_names - in_pub_names),
                  "renamed": renamed, "unmapped": unmapped},
        "model_agreement_three_models": agree,
        "model_agreement_pairs": pairs,
        "pages_with_published_candidates": len(pp_pub),
        "vs_published": vs,
        "vs_published_second_way": second,
        "tests_run": len(agree) + len(pairs) + len(vs) + len(second),
        "strongest_ten": strong[:10], "weakest_ten": weak[:10],
        "merged_rows": {"published": len(pub_rows), "ai": len(merged_ai_rows)},
    }
    (ROOT / "results" / "plants_ai.json").write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    show = {k: res[k] for k in ("pages_asked", "pages_all_three_answered", "missing_pages",
                                "model_agreement_three_models", "model_agreement_pairs", "vs_published",
                                "vs_published_second_way", "tests_run", "merged_rows")}
    print(json.dumps(show, indent=1))
    for m in MODELS:
        print(m, {k: v for k, v in per_model[m].items() if k != "parse_problems"},
              len(per_model[m]["parse_problems"]))
    print("unmapped", unmapped)


if __name__ == "__main__":
    main()
