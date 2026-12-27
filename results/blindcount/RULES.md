# Counting rules for the plant pages (fixed before any counting)

You are counting what is DRAWN. You are not shown the typed text and must not look for it, read it or use it. Do not open any file other than the photographs in your list and this rules file. Do not use what you may remember about this manuscript; count only what you see.

For each photograph, for each PAGE shown in it (a photograph may show one page, or two side by side: treat each page separately and name it by the page name in your list; if the photograph shows a fold-out with several panels, treat each panel with its own plant as a page and say which is which, left to right), record these counts for the MAIN plant drawing:

- plants: how many separate plants are drawn on the page (usually 1).
- leaves: the number of separate leaves (a leaf with several lobes is ONE leaf; a compound leaf with separate leaflets on one stalk is ONE leaf, and record its leaflets under leaflets_typical). Count every leaf you can see, including small ones.
- leaflets_typical: if leaves are compound, the usual number of leaflets on one leaf; else 0.
- lobes_typical: if leaves are lobed or toothed in clear large lobes, the usual number of lobes or points on one leaf; else 0.
- flowers: the number of separate flowers, flower heads, buds or seed heads at the ends of stalks (each head counts once).
- petals_typical: where petals or rays can be counted on a flower, the usual number on one flower; else 0.
- fruits: the number of separate berries, pods or fruits, if drawn apart from flowers; else 0.
- stems: the number of main stems rising from the root or ground.
- branch_points: the number of places where a stem divides.
- root_parts: the number of separate main root branches, lobes or bulbs (a single taproot is 1; count main divisions, not fine hairs).
- root_tips: the number of root ends you can count, including fine ones, if they are clearly drawn; else 0.
- colours: how many clearly different paint colours are used on the plant (green, blue, red, brown, yellow...), counting unpainted parchment as 0.
- text_blocks: how many separate blocks of writing are on the page (a block is set apart by a clear gap or by the drawing), WITHOUT reading them.
- text_lines: the total number of lines of writing on the page, counted by eye.
- other_things: the number of drawn things that are not part of the plant (animals, faces, jars); name them in a note.

For EVERY count also give a confidence: "sure" (you would get the same number again), "about" (could be one or two out), or "rough" (could be more than two out, or hard to see). If something cannot be counted at all, give null and say why in the note.

Write your answers to a JSON file as a list of objects, one per page: {"file": ..., "page": ..., "counts": {name: number or null, ...}, "confidence": {name: "sure"|"about"|"rough", ...}, "note": "..."}. Save after every five photographs so nothing is lost.

Look at each photograph whole first, then count. You may crop and enlarge a part with a short script (Python with PIL, run with `python -I`, output into your own scratch folder) when leaves or roots are crowded. Do not compare notes with any other counter. Do not round counts to "nice" numbers.
