# A note on reading the held-back results, written before the run

27 December 2026, about 16:20 UTC. The run starts no earlier than 20:07:45 UTC. When this note was published, no held-back
leaf had been opened. No program, plan, seed or pass mark has changed.

Two AI reviewers, working apart, read both frozen programs against both plans ([HELDBACK-PLAN.md](HELDBACK-PLAN.md) and
[HELDBACK2-PLAN.md](HELDBACK2-PLAN.md)) and tried them on made-up pages. Both said the programs are safe to run as they
are. They found some things that must be said now, so that nobody can choose a reading after seeing the results.

## The one that matters: labels may be compared with the wrong pages

The second plan (tests T2, T3 and T4) says label words are compared with paragraph words of the same leaf, or of the same
section if the leaf has under 30 paragraph words. The program has a third step the plan does not mention: if the
section also has under 30, it uses the paragraphs of all 21 leaves. T5 has a similar third step.

This may happen, because the open zodiac pages have no paragraph words. On made-up pages where ordinary sky words stood in
for labels, and there was nothing to find, that third step gave false leads for T3 in 59 of 60 sets and for T4 in 60 of 60.

**How it will be read:** the program records which comparison it used. If the third step was used for labels, T3 and T4 are
reported as "cannot tell", whatever their chance values say. T2 had no false leads in 60 sets, so its verdict stands,
with the third step mentioned. If the third step was used for T5, its verdict stands and that is mentioned too (it gave
4 and 5 false leads in 40 at the 0.05 level). The Holm correction is worked out by the program as planned, and again
with T3 and T4 taken out as passes. A claim must hold both ways to be called confirmed.

## Smaller points, to be said in the write-up

- **First plan, claim 1** (`sh` early in the line, `t` late). It is tested as one combined number, so a strong `sh` could
  carry a weak `t`. Both sizes will be shown. If the `t` part is close to nothing, the write-up will say that only the
  `sh` part was seen.
- **First plan, claim 1, a miss.** Its size marks use the plain slide, about half of which comes from which words are used.
  A real miss could come out as "cannot tell". That will be said.
- **First plan, verdict order.** A claim can pass its chance test and still be under half its open-page size. The program
  then says "confirmed". Any such case will be marked "confirmed, but weak".
- **First plan, claim 4.** The plan asks for 3 of 4 spelling choices to point the right way. If a choice is dropped for too
  few pages, the program accepts 2 of 3 or 2 of 2. If that happens it will be said.
- **Second plan, "not confirmed".** It rests on one number with no range around it. On made-up books, a full-size sheet
  effect came out "not confirmed" 6 times in 100. That figure will be shown beside any "not confirmed".
- **Second plan, sheet test.** Words with an unreadable sign are kept, though the plan says they are dropped. They are about
  3 in 1,000 words.

## What happens if a program crashes

The first plan allows one re-run after a crash if no output was seen, with a fix limited to the cause and published first.
The program also refuses to run unless the access log has exactly 7 lines, and a crash would leave 8.

- **If the first program crashes after loading the leaves:** one re-run is allowed. The published fix may change that
  expected number from 7 to 8 as well as the cause, and nothing else. The log is never edited. The second plan then
  lapses for good, and its seven leads stay leads.
- **If the second program crashes:** one re-run is allowed only if the published fix fits inside the plan's 60 minutes, by the
  same rule for the log. Otherwise the second plan is void. The first plan's results are not affected.
- **If the job stops before any leaf is loaded** (for example, the network is down for the last check): nothing has been
  used, and it is started again later. The plan sets an earliest time, not a latest one.

AI wrote this, and no person has checked it.
