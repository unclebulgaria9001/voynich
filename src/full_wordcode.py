"""Does a strict word code that lists EVERY word score as high as Round 48's, which spelt the rare words out in parts? Made-up books only.

    python -I src/full_wordcode.py       # -> results/small_language/full_wordcode.jsonl

The same stretch of each text is written twice, with the same shape, copying and typists: once with a list of 1,800 words and the rest
in parts (Round 48's way), once with a list of all words. Nothing else differs.
"""
import json
import random
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True

import round36_books as r36  # noqa: E402
import round48_books as b  # noqa: E402
import small_language as sl  # noqa: E402

TEXTS = [t for part in ("sealed", "training") for t in r36.TEXTS[part]]


def main():
    path, shape = sl.OUT / "full_wordcode.jsonl", b.rows("book_001")
    need, done = sum(len(r[2]) for r in shape), {json.loads(x)["text"] for x in path.read_text().splitlines()} if path.exists() else set()
    with path.open("a", encoding="utf-8", newline="") as f:
        for name in TEXTS:
            words = r36.book_words(name)
            if name in done or len(words) < need:
                continue
            words, forms = words[-need:], sl.bank(name)              # the end of each text, not the part used in small_language.py
            code = r36.WordCode(words, 1800, random.Random(name), total=need)
            parts = [k + " " + u for w in words for k, u in code.units(w)][:need]
            got = {"text": name}
            for way, stream in (("rare words in parts", parts), ("every word listed", words)):
                if len(set(stream)) > len(forms):
                    got[way] = got[way + ", different words"] = None
                    continue
                book = b.changed(sl.written(stream, shape, forms, 1, 0, name), b.COPYING, 0, f"full {name}")
                got[way] = max(b.running(b.typed(book, f"full {name}", t)) for t in ("first", "second"))
                got[way + ", different words"] = len(Counter(w for r in book for w in r[2]))
            f.write(json.dumps(got) + chr(10))
            f.flush()
            print(got, flush=True)


if __name__ == "__main__":
    main()
