"""Attack bank: language scorers. No manuscript page is loaded here.

A scorer says how much a string of letters looks like a real language. The homophonic solver
(solve_homophonic.py) and the crib tools use it to tell a good guess from a bad one. This is the
same idea the Copiale and Zodiac-340 teams used: let a language model grade the computer's guesses.

Two scorers:
  NgramScore   character n-gram log-probability (default 4-grams), trained on a reference text.
               Lower perplexity = more like the reference language.
  name_hits    how many words from a name list turn up in a decoded string (the "cartouche" score,
               the move that cracked hieroglyphs and Linear B).

Nothing here reads a Voynich page; it only grades strings it is given.
"""
from collections import Counter
import math


class NgramScore:
    def __init__(self, text, n=4, floor=1e-7):
        self.n = n
        self.floor = math.log10(floor)
        text = self._clean(text)
        ctx = Counter()
        gram = Counter()
        pad = "_" * (n - 1)
        s = pad + text
        for i in range(n - 1, len(s)):
            g = s[i - n + 1:i + 1]
            gram[g] += 1
            ctx[g[:-1]] += 1
        self.logp = {}
        for g, c in gram.items():
            self.logp[g] = math.log10(c / ctx[g[:-1]])

    @staticmethod
    def _clean(text):
        return "".join(ch.lower() if ch.isalpha() else "_" for ch in text)

    def score(self, text):
        """Total log10 probability (higher = more language-like)."""
        text = self._clean(text)
        pad = "_" * (self.n - 1)
        s = pad + text
        tot = 0.0
        for i in range(self.n - 1, len(s)):
            tot += self.logp.get(s[i - self.n + 1:i + 1], self.floor)
        return tot

    def perplexity(self, text):
        t = self._clean(text)
        m = max(len(t), 1)
        return 10 ** (-self.score(text) / m)


def name_hits(decoded_words, names):
    """How many of `names` appear among decoded_words (both lower-cased). The cartouche score."""
    have = {w.lower() for w in decoded_words}
    want = {w.lower() for w in names}
    hit = have & want
    return len(hit), sorted(hit)
