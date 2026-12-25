# word-chain-solver

A word ladder (word chain) solver - built entirely from scratch -
finds the shortest sequence of dictionary words from a start word
to an end word, changing exactly one letter at each step, with
every intermediate word required to be a real word from the given
list.

## Decisions worth knowing

- **Words are grouped by wildcard pattern, not compared pairwise**:
  checking every pair of words directly is `O(n^2)`. Instead every
  word generates one wildcard pattern per letter position
  (`"cat"` → `"*at"`, `"c*t"`, `"ca*"`); any two words sharing a
  pattern must be adjacent, turning "find all neighbors" into a
  dictionary lookup per pattern.
- **BFS, not DFS, finds the shortest ladder**: breadth-first search
  explores every ladder of length 1, then length 2, and so on, so
  the first time it reaches the end word is guaranteed to be the
  shortest possible way - a depth-first search could easily stumble
  onto a much longer path first.
- **Start and end must be the same length**: a single step only
  ever changes one letter in place, never adds or removes one, so a
  length mismatch is rejected immediately rather than searching for
  something that provably can't exist.

## Usage

```python
from word_chain_solver import solve

ladder = solve("cold", "warm", word_list)
```

## Tests

`pytest` (5 tests, including a cross-check against an independent
brute-force BFS) plus an end-to-end demo: the classic COLD-to-WARM
ladder with every step validated, and a timing check against a
500-word list.

- `test_the_ladder_is_shortest_matching_an_independent_brute_force_bfs`
  is the strongest available correctness check - it doesn't just
  trust the wildcard-bucket optimization found *a* path, it
  confirms the path length matches a separately implemented,
  unoptimized BFS over the same word list.

## Known limitations

- Only supports single-letter substitution steps, not the
  insertion/deletion variants some "word ladder" rule sets also
  allow (which would let word length change between steps).
- Returns one shortest ladder, not every possible shortest ladder,
  when multiple equally-short paths exist.
