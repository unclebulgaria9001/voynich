---
name: mystery-text-panel-round
description: Run one brainstorm round with a panel of AI models on a mystery-text study - write the brief, ask every model the same question, summarise agreement and disagreement, and pick the next test - treating the answers as opinions, not measurements. Use only at decision points (after structure, after kind-of-text tests, after the text-maker), not after every step. Costs money.
---

# Mystery text: panel round

## Purpose

Several models from different labs catch mistakes, suggest tests and make predictions that can later be scored.
It is a way to choose the next test, never a source of results.

## What you need

- The current results pages and the open questions.
- A budget and the user's yes (13 models cost a few US dollars a round in the Voynich project).
- A way to ask models that the user has set up. **This skill does not include one.**

## Steps

1. **Write the brief** (a text file kept with the round, under about 1,000 words): one line on what the project does
   and does not do (no decoding, no meanings); what was known before; today's new results with their numbers and
   nulls; then three or four questions. Always include "what would change your mind" and "predict the result of
   your own test". Ask for an answer under about 650 words. Template: `round11_brief.txt` in the Voynich project.
2. **Ask every model the same brief, separately**, so no model sees another's answer. Use models from several labs;
   a panel of one lab's models agrees with itself.
3. **Summarise**: for each question, what most said, who disagreed and why, every concrete test proposed (with who
   proposed it), and every prediction with a number. Keep each answer in full at the end of the round page.
4. **Pick the next test** by: how decisive it is, how cheap, and whether it spends held-back data. Prefer a test
   several models proposed for different reasons, and one with a written prediction to score.
5. **Score the old predictions** after the tests run (a table: prediction, who, outcome), failures included.

## Pass marks and stop conditions

- Run a round only at a decision point: after structure, after the kind-of-text tests, after a text-maker version.
- Stop the round early if models only repeat tests already run: say so and move on.
- A model's claim about the text is a lead until a program counts it.

## Common mistakes

- Treating agreement as evidence. Thirteen models agreeing is still an opinion.
- Giving the panel a summary that hides a failure, then trusting its plan.
- Letting the brief hint at the answer you hope for.
- Running a round after every small step: it costs money and mostly repeats earlier ideas.

## Ethics and safety

Do not send text you may not share; never send personal information; keys stay out of files. Name the models
used; name no people. No meanings, never say "solved".
