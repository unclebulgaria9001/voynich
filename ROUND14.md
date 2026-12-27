# Round 14: the story the pictures tell, asked of thirteen models

**Update, 27 December 2026.** One idea here was followed up in round 16: do the writing's own changes fall where the
pictures change? Models given the text alone mostly broke it where the writing style changes, not where the subject does
([ROUND16.md](ROUND16.md)).

The question: if the book is read in order, what story do its pictures tell, page by page, and where does it turn?

This round is a search for leads on where to look next. **Nothing was tested in this round**, and a story that many models share is not evidence that the story is true.

## What each model was given

The same plain-words descriptions of 161 photographs of open pages, in book order (the descriptions in [PAGES.md](PAGES.md), without the plant names and without the outside sources). Each was told to use only the descriptions, not anything it knows about this or any other book, and not to guess what any word means. The brief is `results/stories/brief.txt`.

Each had to answer in the same shape, so the answers can be compared: the story in one paragraph; 4 to 9 chapters; one line and one role for every page; how the story moves on; the three pages that fit worst; one other story; and how sure it is, from 0 to 100.

The answers are in `results/stories/`, one file for each model, with the tally in `results/stories/tally.json`. The round cost about $0.58 for the eight models reached through OpenRouter.

## What came back

Each model was given the same 161 picture descriptions and asked, separately, for the story the pictures tell, with a role for every page, the turning points, the pages that fit worst, and one other story. They were told to use only the descriptions. Their answers are in `results/stories/`.

Twelve of the thirteen answers were usable (one, from Llama, was too short). The models were GPT-5, two DeepSeek models, Grok, Mistral, Qwen, Gemini, and five Claude models (Opus 4.8, Opus 5.5, Sonnet 5.5, Fable 5 and Fable 5.2).

**What they agree on.** All twelve tell the same outline: whole plants are gathered, the sky is consulted, women bathe in linked pools, plant parts are stored with jars, and the book ends in a starred list. Most gave "a healer's handbook", "an alchemy manual" or "a calendar of the year" as their other story. This is the standard view of the book, and the models have all read about famous manuscripts, so their agreement is weak evidence. Their own confidence ran from 30 to 75 out of 100, with a middle value of about 60; the Claude models were the least sure.

**Where they put the turning points** (number of the twelve placing a chapter break there):

| Break at | What changes in the pictures | Models |
|---|---|---|
| Folio 57 verso | Plants give way to circles and stars | 7 |
| Folio 75 recto | Circles give way to women in pools | 9 |
| Folio 87 recto | Plants return, then plant parts beside jars | 7 |
| Folio 103 recto | Pictures stop; starred paragraphs begin | 9 |

**Pages they could not fit** (number naming the page as one of its three worst fits):

| Page | Why | Models |
|---|---|---|
| Folio 25 verso | A small pen-drawn animal stands beside the plant | 8 |
| Folio 66 recto | A lying figure and a small vessel at the foot of a text page | 7 |
| Folio 86 verso (part of the big fold-out) | Pen-drawn scaled shapes among the circles | 5 |

**Pages that split the panel:**

- Folios 58 recto and verso (text with stars): 6 said "sky", 4 said "list".
- Folio 66 recto: 5 said "people or body", 4 said "list".
- Folio 1 recto: opening page, list, or something else.

**Leads taken from this, in order.** Each needs a plan and pass mark before any run; all are in [BACKLOG.md](BACKLOG.md).

1. **The plants come twice.** After the water pages the plants return (folio 87 on) before the jars. Does the second run of plant pages read differently from the first, and is it closer to the recipe pages? Typed text only.
2. **Folio 66 recto as a hinge.** Does the text before and after it differ sharply?
3. **Folios 58 recto and verso: sky text or list?** A list repeats a pattern line by line. Compare with the starred pages at the back.
4. **Do the writing's own changes fall at the same four turning points as the pictures?** Partly known from earlier work; worth confirming in one planned test.
5. **Folio 25 verso, the page with the animal.** One page is thin evidence; listed for completeness.

What this round is not: a test. Nothing here was scored against a pass mark, and a shared story is not evidence that the story is true.

AI wrote and ran this, and no person has checked it.
