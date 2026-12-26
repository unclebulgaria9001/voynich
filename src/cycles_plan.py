"""Write results/cycles_plan.json: every choice for the cycles test, fixed before any real result is seen.

    python -I src/cycles_plan.py
"""
import datetime
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cycles_common import (CYCLE_LAGS, LABEL_LAGS, MIN_PAIRS, NAMED_LAGS, SEED, SWITCH_NAMES, TEXT_LAGS,
                           TOP_WORDS, save)

PLAN = {
    "written": "2026-12-26",
    "question": "Do counts or rhythms of 28, 29 or 30 show up in the zodiac labels or the bathing pages more "
                "than chance? Only counts and rhythms; no meaning is given to any word.",
    "data": {
        "pages": "loader.load() only (open pages; held-back leaves never loaded)",
        "zodiac labels": "lines of kind L* on pages whose section is 'zodiac', in file (written) order; one "
                         "label = one line; its signs = glyphs() of all its words joined",
        "rings": "the file has no ring tag on a label; the only ring hint is which circle-text line (kind Cc) "
                 "a run of labels follows in file order. Reported as 'label runs between circle lines', "
                 "described only, not tested",
        "bathing": "section 'balneological'; paragraph text = lines with kind starting P; paragraphs from "
                   "starts_paragraph; lines before a page's first marked start count as one paragraph",
        "controls": "herbal section and the recipe (star paragraph) section, loader name 'stars', for running "
                    "text; pharmaceutical-section labels (jar and plant-part labels) for label tests",
        "runs": "pages are joined in book order; a run breaks where the next page is not on the same or the "
                "next leaf (a held-back or other-section leaf in between). Pairs never cross a break",
    },
    "features": {
        "label": ["first sign", "last sign", "length (signs)"] + SWITCH_NAMES,
        "switch coding": "per label: form 0/1 of the switch from src/pagetail_run.py SWITCHES, majority over "
                         "its words (tie: first word); not applicable if no word has the switch",
        "text": ["lines per paragraph", "words per line"] +
                [f"top word {k} in line (0/1), top {TOP_WORDS} paragraph words of that section"
                 for k in range(1, TOP_WORDS + 1)] + ["paragraphs per page"],
    },
    "statistic": {
        "categorical": "share of pairs (i, i+lag) with the same value, pairs with a not-applicable value dropped",
        "numeric": "mean product of standardised values at lag (autocorrelation)",
        "null": "shuffle order within each page (labels within page; lines within page; paragraphs within "
                "page); paragraphs per page: shuffle page order in the section",
        "sidedness": "one-sided: more alike at that lag than the shuffles",
        "p": "empirical (k+1)/(S+1); if no shuffle reached the observed value, a normal tail estimate from the "
             "shuffles' mean and spread, never above the empirical p",
        "min pairs": MIN_PAIRS,
    },
    "tests": {
        "A": "zodiac label counts per open page and per label run between circle lines; compared by eye with "
             "30, 29, 28, 15. Descriptive, no p-value (the labels sit by drawn figures, so their count follows "
             "the drawing, not the text)",
        "B": {"what": "lag scan of the seven label features", "lags": [LABEL_LAGS[0], LABEL_LAGS[-1]],
              "versions": ["page (pairs inside one page)", "runs (pages joined in book order)"],
              "shuffles": 10000},
        "C": {"what": "do labels at the same place on two pages with the same number of labels match? page "
                      "pairs of equal label count only",
              "measures": ["edit: 1 - normalised edit distance on signs", "first: same first sign",
                           "ending: same last two signs"],
              "versions": ["as written (position k with k), also ranked among all 2n turns and directions",
                           "best of all 2n turns and directions per page pair (the shuffle takes the best too)"],
              "shuffles": 10000},
        "D": {"what": "bathing running text: lag scan of the text features, lags 2..60; bathing labels: the "
                      "B scan on their L* lines, both versions",
              "shuffles": 10000},
        "E": {"what": "controls: the D text scans on herbal and recipe ('stars') sections; the B label scans "
                      "and F on pharmaceutical labels; F on bathing labels", "shuffles": 2000},
        "F": {"what": "share of neighbouring labels (inside a page) that share their first n signs, n = 2 and "
                      "3, against shuffled label order", "shuffles": 10000},
    },
    "lags": {"label": LABEL_LAGS, "text": TEXT_LAGS, "cycle lags": list(CYCLE_LAGS),
             "named lags reported": list(NAMED_LAGS)},
    "multiple testing": {
        "main family": "every p-value from tests B, C, D and F (zodiac and bathing); Holm over all of them",
        "also": "Holm over main family plus controls E, reported beside it",
        "count": "every lag actually tested counts as one test; lags without enough pairs are listed as not run",
    },
    "lead rule": {
        "scan tests (B, D)": "a lag in 28-30 with Holm p < 0.01 (main family), AND the highest z of its whole "
                             "scan, AND no lag outside 27-31 in that scan with Holm p < 0.01, AND the matching "
                             "control scan at that lag has raw p >= 0.01",
        "C": "Holm p < 0.01 AND (as-written version) the as-written lay-out ranks first among all 2n",
        "F": "Holm p < 0.01 AND the pharmaceutical-label control has raw p >= 0.01; even then F only fits a "
             "running count, it does not show one (local word copying gives the same)",
        "lags 7 and 14": "reported if Holm p < 0.01, never called a lead",
    },
    "planted answer (run before the real tests)": {
        "labels": "6 fake pages with the real sizes and run breaks; 30 'day' labels drawn from the real zodiac "
                  "label pool; 30-label pages use days 1-30 in order, 15-label pages days 1-15 or 16-30 (like "
                  "Aries and Taurus); each slot replaced by a random pool label with chance 0.3, 0.5 or 0.7, "
                  "and a kept label gets one random sign swapped with chance 0.5",
        "running count (for F)": "labels in runs of 5 share their first 3 signs; same noise",
        "bathing": "the most frequent word added to every 29th line from a random start with chance 0.5",
        "quiet check": "the real labels dealt at random across all label slots; real bathing lines shuffled "
                       "across the section",
        "reps": 100, "shuffles per rep": 1000,
        "power": "share of reps with raw p < 0.01 at the planted lag or test, and share with p below "
                 "0.01 / (size of main family) (the strictest Holm step), and share where the scan lead rule fires",
    },
    "seed": SEED,
    "amendments (2026-12-26, after the planted runs, before any real test was run)": [
        "1. The first bathing plant (most frequent word added every 29th line, chance 0.5) had no power. Extra "
        "plants of rising strength were added (results/cycles_plant_bath.json).",
        "2. A folding scan was added for the running-text features (D fold, bathing; E fold, herbal and recipe "
        "controls), periods 2-60: lines are folded by the period, the phase restarting at each run break, and "
        "the statistic is the between-phase sum of squares, against the same within-page shuffles (10,000 for "
        "D, 2,000 for E). It pools all multiples of the period, so it sees more than one lag. Its tests join "
        "the main family (D fold) or the controls (E fold). Plants: results/cycles_plant_fold.json.",
        "3. Lead rule: a true period P also shows at 2P, so lags or periods 54-62 count as part of a 27-31 peak "
        "(both for 'highest z' and for 'no other lag with Holm p < 0.01').",
    ],
}

if __name__ == "__main__":
    print(save("cycles_plan.json", PLAN))
