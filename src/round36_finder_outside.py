"""Round 36, the message finder on books from outside the workshop: the open fakes of Round 29, and plain old books
poured into the page shape. Checks only: nothing is learned here.

    python -I src/round36_finder_outside.py [PROCESSES]        after `round36_finder.py teach`; writes outside.json
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import round36_books as B  # noqa: E402
import round36_dress as D  # noqa: E402
import round36_finder as F  # noqa: E402
import round36_finder_habits as H  # noqa: E402
import round36_finder_more as M  # noqa: E402

OLD = F.ROOT / "data/outside"
FAKES = {"skribe, whole": ("fakebooks/skribe_whole", False), "skribe, odd to even leaves": ("fakebooks/skribe_odd", False),
         "our line maker": ("fakebooks/linemaker2", False), "markelov copying program": ("fakebooks/markelov", False),
         "Naibbe cipher": ("fakebooks/naibbe", True)}
PLAIN = ["latin_0077_plants_pliny", "german_1611_plants_mattioli", "italian_1568_plants_mattioli", "french_1557_plants_dodoens",
         "greek_0065_plants_dioscorides", "hebrew_1204_philosophy", "spanish_1545_medicine_sevillana-medicina", "czech_1920s_novel",
         "latin_1521_medicine", "latin_0400_cookery", *M.JOINED]


def lay(rows):
    """Lines of a book on the shared page shape; a shorter book keeps only the pages and lines it has."""
    got = {(a, b): c.split() for a, b, c in rows if c.split()}
    pages, book = [], []
    for p in D.layout_pages():
        keep = [x for x in p["lines"] if (p["name"], str(x[0])) in got]
        if keep:
            pages.append(p | {"lines": keep})
            book.append([got[p["name"], str(x[0])] for x in keep])
    return pages, book


def one(job):
    kind, message, name, source = job
    if source.endswith(".tsv"):
        pages, book = lay([r.split("\t") for r in Path(source).read_text(encoding="utf-8").splitlines()])
    else:
        words, pages, book = iter(M.words_of(source)), [], []
        for p in D.layout_pages():
            body = [[w for _, w in zip(range(x[1]), words)] for x in p["lines"]]
            if not all(body):
                break
            pages.append(p)
            book.append(body)
    s = F.all_scores(pages, book) | {"book": name, "habits": H.habits(pages, book)}
    return {"kind": kind, "message": message, "words": sum(len(x) for p in book for x in p)} | \
        F.result(s, json.loads((F.OUT / "limits.json").read_text(encoding="utf-8")))


if __name__ == "__main__":
    jobs = [(k, m, f"{d}/{f.stem}", str(f)) for k, (d, m) in FAKES.items() for f in sorted((OLD / d).glob("*.tsv"))]
    jobs += [("plain old book", True, n, n) for n in PLAIN]
    assert not {x for n in PLAIN for x in M.JOINED.get(n, [n])} & set(B.TEXTS["sealed"])
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 8) as pool:
        F.save("outside.json", pool.map(one, jobs, chunksize=1))
