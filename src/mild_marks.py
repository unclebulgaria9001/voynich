"""The mild salt (MILD-PLAN.md): the marks, written down BEFORE any made-up book was scored. Refuses to overwrite.

    python -I src/mild_marks.py
"""
import datetime
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "results/mild_marks.json"
assert not OUT.exists(), "marks already written"
OUT.write_text(json.dumps({
    "written": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "reference setting for power": "3 settings, all 35 sheets, size 1.0 (published page-to-page spread), sheet share "
                                   "0.4, 10% of words copied without regard to the setting",
    "why sheet share 0.4": "HANDS2.md table 2b: sheet explains 72/67/62/40% of page variation alone against 47/47/39/40% "
                           "with labels shuffled, so about 0.47, 0.38, 0.38 and 0 beyond luck; SHEET-PLAN.md medium is 0.3",
    "why it is a kind reference": "published spread is over all sections, so spread inside one group is likely smaller",
    "false leads": "at most 5% of books in every null kind (none, smooth, smooth+drift 5 folios, smooth+drift 20 "
                   "folios, even spread, heavy tails)",
    "power": "at least 60% at the reference setting",
    "if either fails": "verdict 'cannot tell'; no run script, no real run",
    "stages": "choose (picks one statistic and the p mark), then confirm on new seeds",
    "best possible test": "a test told the true settings and all noise sizes is also scored: if even that is under 60%, "
                          "no redesign of the statistic can help",
}, indent=1), encoding="utf-8")
print(OUT)
