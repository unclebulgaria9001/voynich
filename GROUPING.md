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

## What happens next

A panel of twelve AI models was asked which tool to carry forward; all twelve chose the dictionary tool
([PANEL-ROUND14.md](PANEL-ROUND14.md)). It now has to pass a harder proof (head-plus-tail groups, word gaps,
copying errors) before it is used on the manuscript.

The scripts are in `src/attacks/`: `group_dict.py`, `group_dict_maker.py`, `group_dict_proof.py`;
`group_joint.py`, `group_joint_maker.py`, `group_joint_proof.py`; `group_merge.py`, `group_merge_proof.py`.

AI wrote and ran this, and no person has checked it.
