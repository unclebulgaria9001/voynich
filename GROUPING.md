# Three tools for finding sign groups of mixed length

*27 December 2026 (US Eastern). Tool-building only: everything here was measured on made-up ciphers of ordinary
books. Nothing was run on the manuscript.*

## The problem

Round 22 tried sign groups of one fixed length. A real "verbose" cipher (one letter written as a group of signs)
could use groups of one, two or three signs, and then nobody tells you where one group ends and the next begins.
We built three tools that look for the cuts, each a different way, and proved each on ciphers where we know the
answer.

## The proof

Each tool got 12 made-up ciphers: Latin and Italian text, 3,000 letters, each letter written as one of 1 to 3
groups of 1 to 3 signs. Half the codes can be cut only one way; half can be cut several ways. After a tool cut the
stream, the solver fitted letters to the groups on the first half of the text and read the second half. The score
runs from 0 (a random letter map) to 1 (real text).

| Tool | How it finds the cuts | Score with its own cuts | True group ends found | Word-shuffled copy |
|---|---|---|---|---|
| Dictionary (`group_dict.py`) | Cuts, re-counts, and drops groups that cost more to keep than they save. Uses no language | 0.81 to 1.01 | 93% to 100% | 0.04 to 0.22 |
| Joint search (`group_joint.py`) | Searches for the cuts and the letters together, using a language model | 0.63 to 1.02 | 85% to 100% | 0.18 to 0.33 |
| Merge (`group_merge.py`) | Keeps joining the commonest neighbouring pair of signs | 0.61 to 0.91 (best size); 0.47 to 0.91 (size picked without the answer) | 87% to 96% | 0.03 to 0.31 |

For comparison, the true grouping scored 0.94 to 1.02.

## What went wrong, and what it means

- **Fixed pairs, meant as the wrong answer, scored up to 0.67** and passed the old 0.5 mark in several Latin runs.
  Most groups in these ciphers are two signs long, so pairs are partly right. A fixed 0.5 mark cannot tell a right
  grouping from a wrong one here.
- **The dictionary tool weakens on groups built from swappable parts** (one "head" sign plus one "tail" sign, all
  combinations in use): 78% to 97% of group ends found in a quick side check, and too many groups. The
  manuscript's words look built that way, so this is the proof that matters most and it is not done.
- **The joint search is hit and miss**: only 1 to 3 of its 8 random starts reach the answer.
- **The merge tool cannot reliably pick its own stopping size.**
- The proofs are narrow: two languages, three seeds each, no word gaps, no copying errors.

## The harder proof (added later on 27 December 2026)

The panel asked for one more proof before the dictionary tool is used: groups built from a "head" sign plus a
"tail" sign (which is what the manuscript's words look like), word gaps kept, uneven use of a letter's
alternative groups, a pool of 20 signs, and copying errors. The pass marks were written into the proof script
before the reported run: at least 95% of true group ends found, at least 95% of found ends true, and a dictionary
within 25% of the right size, on at least 5 of 6 ciphers per setting.

The tool as first built failed 8 of 9 settings (a setting needs 5 of 6): every miscopied sign was cut off as a new group. It was then
improved using separate practice ciphers only (seeds 90 to 99), and the reported ciphers were run once more.

| Setting | Before | After |
|---|---|---|
| Head-plus-tail groups, no errors | 4 of 6 | 5 of 6 |
| Head-plus-tail, 1% errors | 1 of 6 | 6 of 6 |
| Head-plus-tail, 2% errors | 0 of 6 | 6 of 6 |
| Head-plus-tail, 4% errors | 0 of 6 | 6 of 6 |
| Random groups, no errors | 6 of 6 | 6 of 6 |
| Random groups, 1% errors | 3 of 6 | 6 of 6 |
| Random groups, 2% errors | 0 of 6 | 6 of 6 |
| Random groups, 4% errors | 0 of 6 | 6 of 6 |
| Head-plus-tail, 2% errors, 6,000 letters | 1 of 12 | 11 of 12 |

After the change it finds about 99% of group ends. The change: a stretch of signs may be read as a known group
with one sign miscopied; a group that is just two common groups joined is dropped; and the search restarts from
several first cuts.

Six of the head-plus-tail ciphers (2% errors) were then solved. The tool's grouping scored 0.78 to 0.90, the true
grouping 1.00 to 1.01, and a sign-shuffled copy 0.02 to 0.23.

**A warning from the same run.** A cipher of word-shuffled text scored 0.69 to 0.84 on this scale, nearly as
high as the real text. With word gaps kept, the half-and-half score sees only what is inside words and is blind
to word order. That is the Round 22 failure reproduced on made-up text; the word-order mark
([WORDORDER.md](WORDORDER.md)) has to do that job.

**Still weak:** a rare group is sometimes swallowed into a common group that differs by one sign; errors that
add or drop a sign were not tested; the "joined groups" rule assumes no real group is the start of another; each
solver figure is one fit.

Scripts: `src/attacks/group_dict_hard_maker.py`, `group_dict_hard_eval.py`, `group_dict_hard_proof.py`,
`group_dict_hard_practice.py`, `group_dict_hard_final.py`. Run logs: `results/grouping/`.

## What happens next

A panel of twelve AI models was asked which tool to carry forward; all twelve chose the dictionary tool
([PANEL-ROUND14.md](PANEL-ROUND14.md)). It has since passed the harder proof above.

The scripts are in `src/attacks/`: `group_dict.py`, `group_dict_maker.py`, `group_dict_proof.py`;
`group_joint.py`, `group_joint_maker.py`, `group_joint_proof.py`; `group_merge.py`, `group_merge_proof.py`.

AI wrote and ran this, and no person has checked it.
