# What were these plants for, and could that help us read the book?

**The idea is good, but there are too few pages for it.** If pages about plants with the same use shared words, we could look for a word
such as "boil" without knowing any name. We tried it on two real printed herbals in plain English. With 44 pages it hardly ever
showed. So we have not run it on the manuscript.

AI wrote and ran this, and no person has checked it. No word of the manuscript was used.

## What the plants were used for

The plants are the ones at least two separate voices agree on ([PLANT-NAMES.md](PLANT-NAMES.md)). The names may be wrong. The uses come from
[John Gerard's herbal of 1633](https://github.com/textcreationpartnership/A01622), later than the manuscript, counted by a program from the words in his
chapters. "Main use" is the use he talks about more than is usual for him. A chapter often covers several plants, so single rows can be wrong.
8 agreed plants were not found in his book under the names we searched for.

| Page | Plant | Main use | Parts most mentioned | What you do with it |
|---|---|---|---|---|
| f17v | Dioscorea (black bryony) | cough and chest | leaf, seed | lay on, boil |
| f2r | Centaurea (knapweed) | wounds | root, leaf | boil, drink |
| f9v | Viola (violet / pansy) | cough and chest | flower, leaf | boil, lay on |
| f2v | Nymphaea (water lily) | stops bleeding | root, leaf | lay on, crush |
| f5r | Paris (herb Paris) | urine and stone | leaf, flower | boil, drink |
| f25v | Plantago (plantain) | stops bleeding | leaf, root | boil, lay on |
| f1v | Atropa (deadly nightshade) | purges | leaf, flower | lay on, crush |
| f16r | Cannabis (hemp) | stops bleeding | leaf, root | boil, drink |
| f21r | Polygonum (knotweed) | urine and stone | leaf, root | crush, lay on |
| f46v | Tanacetum (feverfew) | purges | leaf, flower | crush, drink |
| f32r | Prunella (self-heal) | swellings | flower, leaf | boil, crush |
| f17v | Smilax (smilax) | urine and stone | root, leaf | boil, crush |
| f24r | Silene (campion) | women's courses | leaf, flower | drink, crush |
| f6v | Ricinus (castor oil plant) | purges | seed, leaf | boil, lay on |
| f23r | Veronica (speedwell) | swellings | leaf, flower | boil, drink |
| f29v | Nigella (love-in-a-mist) | women's courses | seed, leaf | drink, lay on |
| f3v | Helleborus (hellebore) | purges | root, leaf | boil, drink |
| f18r | Aster (aster) | purges | leaf, flower | boil, crush |
| f42r | Arum (arum) | sleep or poison | leaf, flower | boil, drink |
| f54v | Solanum (bittersweet) | sleep or poison | leaf, root | lay on, crush |
| f95v | Fumaria (fumitory) | urine and stone | root, leaf | boil, drink |
| f13r | Petasites (butterbur) | women's courses | leaf, root | drink, crush |
| f16v | Eryngium (eryngo / sea holly) | urine and stone | root, leaf | boil, drink |
| f20r | Vaccinium (Bilberry) | purges | leaf, flower | boil, drink |
| f21r | Herniaria (rupturewort) | urine and stone | leaf, seed | drink |
| f32v | Campanula (rampion) | purges | leaf, flower | - |
| f34r | Astrantia (great masterwort) | purges | root, seed | - |
| f47v | Pulmonaria (lungwort) | cough and chest | leaf, flower | boil, lay on |
| f25r | Mercurialis (dog's mercury) | purges | seed, leaf | boil, crush |
| f42v | Aquilegia (columbine) | purges | flower, leaf | crush |
| f65v | Matricaria (chamomile) | women's courses | leaf, flower | boil, lay on |
| f5v | Geranium (cranesbill) | wounds | leaf, flower | crush, drink |
| f5v | Potentilla (cinquefoil) | stops bleeding | leaf, root | drink, boil |
| f6r | Reseda (white mignonette) | cough and chest | leaf, flower | drink, lay on |
| f7v | Persicaria (knotweed) | swellings | leaf, seed | crush, lay on |
| f41v | Coriandrum (coriander) | swellings | leaf, seed | drink, boil |
| f41v | Daucus (wild carrot) | sleep or poison | seed, root | drink |

## Would it show in the words?

We took one herbal entry as one page, kept 80 words of the part about uses, and asked if pages with the same use share more words than
other pages. We compared that with 200 shuffles. By luck alone, 2 tries in 40 would look like a hit.

| Where the use came from | Pages | Seen |
|---|---|---|
| The very words on the page (an easy case, to check the tool) | 44 | 20 of 40 |
| The rest of the same entry, for the use | 44 | 5 of 40 |
| The rest of the same entry, for the doing word (boil, crush, drink, lay on) | 44 | 3 of 40 |
| Another book, as we would have to do for the manuscript | 44 | 0 of 40 |

Every one of these is kinder than the manuscript: plain English, steady spelling and mostly right names.

Our way of sorting the uses is rough, and a careful person could sort them better. But even the easy case was seen only half the time. The limit is mostly
the number of pages.

## What about the names in other languages?

That was tried in Round 12. The names people agree on, in Latin, Italian and German, were tested against the opening words of the plant pages.
The result was "nothing" ([CRIB-RESULT.md](CRIB-RESULT.md)). Medieval English names have not been tried. They are next on the list in [BACKLOG.md](BACKLOG.md).

Made by [src/plant_uses.py](src/plant_uses.py) and [src/plant_uses_check.py](src/plant_uses_check.py). The second herbal is
[Nicholas Culpeper's, in an 1850 printing](https://www.gutenberg.org/ebooks/49513).
