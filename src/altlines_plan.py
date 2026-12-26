"""ALTLINES: write every choice to results/altlines_plan.json BEFORE any new result is looked at.

    python -I src/altlines_plan.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from loader import ROOT  # noqa: E402

PLAN = {
 "written": "2026-12-26, after step 0 (results/altlines_step0.json) and before any other new result",
 "question": "cycles test D: bathing top word 4 (it is 'qokedy') present on a line goes with it being present 2 lines "
             "later (standardised lag-2 product 0.215 vs shuffle 0.036, z 4.3, 576 lines, all open bathing pages). "
             "What is it?",
 "honesty note": "The first find used all 15 open bathing pages, both halves of data/tie_split.json. The confirm half is "
                 "therefore not fully fresh: it helped make the find. Its result is reported on its own anyway.",
 "data": {
   "loader": "loader.load() only (open pages). Paragraph text = lines with kind[:1]=='P' and words. Paragraph = from a "
             "line with starts_paragraph to the next (lines before the first marked start = one paragraph).",
   "explore": "bathing (balneological) pages whose leaf is in tie_split 'explore' (f75, f79, f82: 6 pages, 242 lines)",
   "confirm": "bathing pages whose leaf is in tie_split 'check' (f76, f77, f78, f81, f84). Untouched until the one "
              "confirm run (src/altlines_confirm.py). Not even its words are counted before then.",
   "other sections (Q5)": "explore-half leaves only, so check halves elsewhere also stay unused",
   "word": "qokedy (exact token)"},
 "statistics": {
   "x": "per line: 0/1 word present, or a numeric line feature; standardised to mean 0, sd 1 over the lines tested "
        "(missing values = NaN, skipped in pairs)",
   "M_k": "mean of x[i]*x[i+k] over pairs of lines k apart IN THE SAME PARAGRAPH (main form). Variant 'page': same page, "
          "paragraphs ignored. k = 1, 2, 3, 4",
   "C": "alternation contrast C = M_2 - (M_1 + M_3)/2. Real alternation (on, off, on) gives C > 0 with M_1 low; plain "
        "clustering (runs of lines) gives M_1 >= M_2 >= M_3, so C <= 0",
   "odd/even": "mean of x on even-numbered lines minus odd-numbered (line number counted 1,2,3.. inside the paragraph; "
               "also with each paragraph's first line left out; also counted inside the page). Two-sided p",
   "null": "shuffle lines inside each page (keeps each page's rate of the word). One-sided p (more than chance) for M "
           "and C; two-sided for odd/even and for M_1, M_3 when used to judge alternation vs clustering",
   "matched null (Q4)": "shuffle the word's 0/1 only among lines of the same page, same words-per-line band and same "
                        "place in paragraph. Bands = tertiles of words per line over the explore lines (cut points "
                        "fixed from the explore lines and reused for confirm). Place = first line / last line / other",
   "shuffles": "10,000 for the named qokedy tests and the confirm run; 2,000 for scans (Q2, Q5 scans, Q6, Q7, Q8)",
   "p": "empirical (k+1)/(S+1); if no shuffle reaches the observed value, a normal-tail estimate from the shuffles "
        "(never larger than the empirical p), as in cycles_common.p_of",
   "seed": 20261226},
 "tests": {
   "Q1 alternation vs clustering (qokedy, explore)": "M_1, M_2, M_3, M_4 (in paragraph), M_2 page variant, C, odd/even "
       "in paragraph, odd/even in paragraph without first lines, odd/even in page",
   "Q2 one word or many (explore)": "top 50 words of explore bathing paragraph text: M_2 and C each. Classes as the share "
       "of a line's words: starts qo-, ends -dy, ends -ain or -aiin, ends -ol, ends -ar; the four SWITCHES from "
       "src/pagetail_run.py as the share of value-1 words among a line's words that have the choice (missing if none): "
       "M_1, M_2, M_3, C each",
   "Q3 place in line (qokedy, explore)": "share of qokedy tokens that are line-first and line-last vs a uniform place "
       "in their line (10,000 draws); M_2 and C with x = qokedy as interior word only (not first, not last), first-word "
       "only, last-word only",
   "Q4 layout (explore)": "words per line and signs per line (glyphs()): M_1, M_2, M_3, C each; qokedy M_2 and C against "
       "the matched null; also qokedy M_2 inside each length band (descriptive)",
   "Q5 other places (explore halves)": "qokedy M_2 and C in herbal, stars (recipes), all other sections, Currier A, "
       "Currier B outside bathing, and each Currier B hand outside bathing (all bathing pages are hand 2, so hand "
       "cannot be split inside bathing); only where qokedy is on at least 15 lines. For herbal, stars and other "
       "sections: each one's own top 20 words, M_2 and C each",
   "Q6 second transliteration": "data/transliteration/IT2a-n.txt via load(IT): same explore pages; qokedy M_1, M_2, M_3, "
       "C; words per line M_2; plus a count of lines per page in both files (descriptive)",
   "Q7 copy-and-change makers (on disk only)": "data/timm_schinner/generated_text.txt (its own lines; pages of 29 lines, "
       "one paragraph per page) and data/controls/self_copy.1.txt (its own lines, same paging): first 576 lines (the "
       "size of the original find); top 20 words M_2 and C; qokedy too if on 15+ lines. No generator is run",
   "Q8 real texts": "Kalevala in its own verse lines (data/raw/pg7000.txt from 'Mieleni minun tekevi', first 576 verse "
       "lines, paragraphs = blank-line blocks, pages = 29 lines); Kalevala and Latin 1484 travel word lists "
       "(data/compare) poured into the explore bathing layout repeated to at least 576 lines: top 20 words M_2 and C",
   "plant (first)": "explore bathing lines shuffled inside each page; a marker word added at random to each line with "
       "qokedy's explore line rate, plus extra on every second line of each paragraph (random start) with chance "
       "s = 0, 0.1, 0.2, 0.35; also a 'cluster' plant (extra on runs of 2 neighbouring lines, s=0.35). 200 repeats, "
       "2,000 shuffles each. Reports how often M_2 and C reach p < 0.01, and at the confirm family's strictest Holm "
       "step (0.01/3)"},
 "families": {
   "explore": "all explore tests together (Q1 to Q8): Holm over the whole family, also raw p reported",
   "confirm": "3 tests on the confirm half, Holm over 3: (1) qokedy M_2 in paragraph, page shuffle; (2) qokedy M_2 "
              "against the matched null (length band x place in paragraph x page); (3) qokedy C, page shuffle"},
 "pass marks": {
   "confirm pass": "tests (1) and (2) both above the shuffle mean (same sign as the first find) with Holm p < 0.01",
   "lead": "only if ALL of: explore qokedy M_2 against the matched null raw p < 0.01; explore qokedy M_2 with x = "
           "interior-only raw p < 0.01; and the confirm pass. Otherwise 'an artefact of X' (if a control explains it) "
           "or 'nothing'.",
   "alternation vs clustering": "alternation if C > 0 with p < 0.01 and M_1 not above chance (p_two-sided >= 0.05 or "
           "below the shuffle mean); clustering if M_1 above chance and C not",
   "habit vs one word": "habit if, among the top 50 words, the count of words with M_2 raw p < 0.01 is clearly above the "
           "5% of 50 expected by luck (judged against the same count in the plant with s = 0); else one word"},
 "amendments": []}

if __name__ == "__main__":
    p = ROOT / "results/altlines_plan.json"
    if p.exists():
        raise SystemExit("plan already written; add amendments by hand-dated new file, never overwrite")
    p.write_text(json.dumps(PLAN, indent=1), encoding="utf-8")
    print(p)
