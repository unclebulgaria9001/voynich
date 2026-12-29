# Round 38: a second try at the Takahashi copy, after a program fault

Status: published
Plan id: ROUND38-SECOND-COPY-AGAIN
Seed: 20261238

*28 December 2026. AI wrote this, and no person has checked it. The question and the rule for the verdict are unchanged: they stand in [ROUND38-PLAN.md](ROUND38-PLAN.md).*

## What went wrong

The first copy (`ZL3b`) was read once and its answer was saved. **Nobody has looked at that answer.** The program shows nothing until both copies are done.

Then the run on `IT2a` stopped at once with an error. No word reached the finder and no result was written. The stopped run stays on record, and our rules count its plan as used. That is why this new plan exists.

There were two faults, both ours:

1. **A page that is not there.** `IT2a` has no typed page for the big fold-out (`fRos`), but our list asked for it.
2. **Missing page details.** `IT2a` does not say which pages share a folded sheet. The finder needs that, because it learns on some sheets and checks on others. Had the run not stopped, its answer could have been wrong without any warning.

## What changes

- The fold-out is left off the list for this copy. The first copy was read with it, and that cannot be changed now.
- Gathering, folded sheet, section and writing style are filled in from the layout of the first copy. [Round 34](ROUND34-PLAN.md) did the same, with the same program.
- Nothing else. The finder, its limits, the rule and the first copy's answer stay as they were.

## The check on made-up books

33 trial books had their second copy stripped in the same way, then filled in.

| | Books |
|---|---|
| Same verdict as before | 28 |
| From "nothing" to "cannot tell" | 2 |
| From "cannot tell" to "nothing" (both hold no message) | 2 |
| From "lead" to "cannot tell" | 1 |
| A new wrong verdict | 0 |

**The finder's score is jumpy.** Taking out one page of about 40 words moved the score by 0.6 in the middle case and by 4.1 in the worst. The space between the two limits is only 2.0. So a score near a limit should not be trusted, and one verdict from this finder is weaker than its test results suggest. This was not known when the first plan was published.

## The run

`python -I src/round38_second.py --once`, once. It gives this copy's answer and the verdict of the round.

## Fingerprints (SHA-256)

| File | Fingerprint |
|---|---|
| `src/round38_second.py` | `327a62534a0d2d88ca00b73aa91106b971a24ab115fed66cbeef4c045a959bea` |
| `src/round34_core.py` | `1907fffad1ffb0b59bd27b2e94906b917092816666472780af2f78c1086d6784` |
| `src/fakebooks_read.py` | `4a73611a62c869d6313ecd73c8b6bc0525570b45b970010d1a1010d7486a7475` |
| `results/round38/without_page.json` | `55c5792e76f9b3a11dbc49fb6524db26fc55d4ecfea36da39b059d7ad74ae8ec` |
| `src/round38_run.py` | `3197e19574c6e9d4ca0ec70ce1ad649ccb5f9a684976ef8e702c3f592cfbe839` |
| `src/round38_core.py` | `fe98b55c1d18c9fe143cb5271544bc6c13e41ba57219dc624f8474bbe69ba8ba` |
| `src/round38_proof.py` | `4148c1fdf5e4958e5fcabaa09323b96fd4dbe4e1918567981fd457af8a3cbb01` |
| `src/round36_finder.py` | `7b4a6e057e97c460fdc2adc67bb29ff378e88a0c119d0bd9d45d292dfa650731` |
| `src/round36_finder_text.py` | `124481622222f3d0605add0dbcbca742109f65d31be8961683e7833a214b5044` |
| `src/round36_finder_order.py` | `4816d44c6c7137a3cc4e50abba7f8607e61814fdd2d220e0a04107374b72e63a` |
| `src/round36_finder_channels.py` | `8a08b8343b43cf2d0e7658195a88a614e88e3c98017009fd296330153f43be1d` |
| `src/round36_finder_habits.py` | `830678aa1628d40ab6ef013485f87452d35b165907eedaeb7058055927bff773` |
| `src/round36_dress.py` | `e95962f2d25bcd9ee51e8b45b7dfb7804ed62c3126f7185af9e06a731fa92568` |
| `results/round36_finder/limits.json` | `dcc062c7b2aa167f96ef4f7dc7a4a041639d23fe867ace79f335c227a6bbca05` |
| `src/round34_books.py` | `6ea475bb63b89c11a030399112f56de62dbdf9b5cdee3fdf6862638fb61f45e1` |
| `src/book.py` | `4c3c0819764ea982e583043ead5dfb51ec269790f9264af74ece7a673518fdb7` |
| `src/loader.py` | `e066a8599fcfbd8968cb22cbd4319be32625c50ff0d3ce80d8e3a4cbf92a542b` |
| `src/runlog.py` | `9c72b3fed3af03b9729d8f8c3182696627e9a5f3bb9fb6ae4c807414b8bedffd` |
| `data/outside/fakebooks/layout.json` | `d03d562f77460e0afe468ece0a89cbb85a58fece4f8f00ce276867c48b33286b` |
| `results/round38/books_0.jsonl` | `c9f784d970a742a5cb7371e84f8864800e50a2031b6e9b4dd1c28ccbed72b294` |
| `results/round38/books_1.jsonl` | `e7c43e254e166494b606e125d6f0177d5df4c53c2de5c70c8b84433720891ef7` |
| `results/round38/proof.json` | `e5d505d3fde1e5a9906f2f3b0c79293d3327ce3f0ce226f2935e128a8f064adf` |
| `IT2a-n.txt`, the typed copy | `7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5` |
