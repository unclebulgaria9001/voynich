"""Shared measuring tools for the hard group_dict tests. Never touches the manuscript.

group_stats(words_as_group_lists) -> dict  : reusable figures for any grouped text (made-up or real)
measure(found_words, true_words)  -> dict  : inner group ends found (recall), found ends that are true (precision),
                                             dictionary size found against groups actually used
"""
import collections, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import group_dict_hard_maker as HM

# Pass marks, fixed before any reported run (also printed by the proof script).
RECALL_MIN = 0.95
PREC_MIN = 0.95
DICT_TOL = 0.25          # found dictionary size within 25% of the number of groups actually used
SEEDS_NEEDED = (5, 6)    # at least 5 of every 6 ciphers in a setting


def group_stats(words_as_group_lists, min_count=1):
    """Figures for a text already cut into groups. `words_as_group_lists`: list of words, each a list of groups
    (any hashable: tuples of signs, strings, numbers).

    Returns a dict:
      words            number of words
      groups_distinct  number of different groups (counting only groups seen at least `min_count` times)
      groups_per_word  average number of groups in a word
      pair_fill        share of the possible ordered pairs (A then B, A and B among those groups) that actually
                       occur next to each other inside some word
      pairs_seen       number of different ordered pairs seen next to each other inside words
    """
    words = [list(w) for w in words_as_group_lists if len(w)]
    cnt = collections.Counter(g for w in words for g in w)
    keep = {g for g, c in cnt.items() if c >= min_count}
    pairs = {(a, b) for w in words for a, b in zip(w, w[1:]) if a in keep and b in keep}
    v = len(keep)
    return dict(words=len(words), groups_distinct=v,
                groups_per_word=sum(len(w) for w in words) / max(len(words), 1),
                pair_fill=len(pairs) / max(v * v, 1), pairs_seen=len(pairs))


def measure(found_words, true_words):
    tb, fb = HM.inner_ends(true_words), HM.inner_ends(found_words)
    rec = len(tb & fb) / max(len(tb), 1)
    prec = len(tb & fb) / max(len(fb), 1)
    dict_found = len({g for w in found_words for g in w})
    dict_used = len({g for w in true_words for g in w})
    dict_ok = abs(dict_found - dict_used) <= DICT_TOL * dict_used
    return dict(recall=rec, prec=prec, dict_found=dict_found, dict_used=dict_used,
                ok=rec >= RECALL_MIN and prec >= PREC_MIN and dict_ok)


_PLAIN = {}


def case(name, start, n, head_tail, err, seed):
    k = (name, start, n)
    if k not in _PLAIN:
        _PLAIN[k] = HM.plain_words(name, start, n)
    words, true_words, key = HM.make_hard(_PLAIN[k], head_tail=head_tail, error_rate=err, seed=seed)
    return words, true_words, key
