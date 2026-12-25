"""A word ladder (word chain) solver - built from scratch - finds
the shortest sequence of dictionary words from a start word to an
end word, changing exactly one letter at each step, with every
intermediate word required to be a real word from the given list.

## Why words are grouped by wildcard pattern instead of compared
pairwise

Two words are "adjacent" in a word ladder if they're the same
length and differ in exactly one letter position. Checking every
pair of words directly is `O(n^2)` in the size of the word list,
which gets slow fast on a large dictionary. Instead, every word
generates one wildcard pattern per letter position (`"cat"` becomes
`"*at"`, `"c*t"`, `"ca*"`) - any two words sharing a wildcard
pattern must be adjacent, since they agree everywhere except the
wildcarded position. Grouping words into buckets by these patterns
turns "find all neighbors of this word" into a dictionary lookup
per pattern instead of a scan of the whole word list.

## Why BFS, not DFS, finds the shortest ladder

Breadth-first search explores every ladder of length 1, then every
ladder of length 2, and so on - so the very first time it reaches
the end word, it has done so by the shortest possible number of
steps, which is exactly what "shortest ladder" means. A depth-first
search could easily stumble onto a much longer valid path to the
end word before ever trying the direct short one.

## Why the start and end words must be the same length

A single step only ever changes one letter in place, never adds or
removes one - a 3-letter word can never turn into a 4-letter word
through this kind of step, no matter how many words are in the
dictionary, so `solve` rejects a mismatched length immediately
rather than searching for something that can't exist.
"""

from __future__ import annotations

from collections import defaultdict, deque

__all__ = ["solve"]


def _build_buckets(words):
    buckets = defaultdict(set)
    for word in words:
        for i in range(len(word)):
            pattern = word[:i] + "*" + word[i + 1:]
            buckets[pattern].add(word)
    return buckets


def _neighbors(word, buckets):
    seen = set()
    for i in range(len(word)):
        pattern = word[:i] + "*" + word[i + 1:]
        for candidate in buckets.get(pattern, ()):
            if candidate != word and candidate not in seen:
                seen.add(candidate)
                yield candidate


def solve(start, end, word_list):
    """Returns the shortest word ladder from `start` to `end` as a
    list of words (inclusive of both ends), using only words from
    `word_list` (plus `start` itself) as intermediate steps, or
    `None` if no ladder exists."""
    start = start.lower()
    end = end.lower()
    if len(start) != len(end):
        return None
    if start == end:
        return [start]

    words = {w.lower() for w in word_list if len(w) == len(start)}
    words.add(start)
    if end not in words:
        return None

    buckets = _build_buckets(words)

    visited = {start}
    queue = deque([[start]])

    while queue:
        path = queue.popleft()
        current = path[-1]
        for neighbor in _neighbors(current, buckets):
            if neighbor == end:
                return path + [end]
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    return None
