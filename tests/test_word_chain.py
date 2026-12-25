from collections import deque

from word_chain_solver import solve


def _differs_by_one_letter(a, b):
    return len(a) == len(b) and sum(1 for x, y in zip(a, b) if x != y) == 1


def _brute_force_bfs(start, end, word_list):
    word_set = set(word_list) | {start}
    visited = {start}
    queue = deque([[start]])
    while queue:
        path = queue.popleft()
        current = path[-1]
        if current == end:
            return path
        for word in word_set:
            if word not in visited and _differs_by_one_letter(current, word):
                visited.add(word)
                queue.append(path + [word])
    return None


WORDS = ["cat", "cot", "cog", "dog", "dot", "bat", "bot", "bog", "big", "bag", "bug", "dig"]


class TestSolve:
    def test_finds_a_valid_ladder_between_two_connected_words(self):
        path = solve("cat", "dog", WORDS)
        assert path is not None
        assert path[0] == "cat"
        assert path[-1] == "dog"
        for a, b in zip(path, path[1:]):
            assert _differs_by_one_letter(a, b)
        for word in path[1:-1]:
            assert word in WORDS

    def test_the_ladder_is_shortest_matching_an_independent_brute_force_bfs(self):
        path = solve("cat", "dog", WORDS)
        brute = _brute_force_bfs("cat", "dog", WORDS)
        assert len(path) == len(brute)

    def test_returns_none_when_no_ladder_exists(self):
        assert solve("cat", "xyz123", ["cat", "cot"]) is None

    def test_returns_none_for_mismatched_word_lengths(self):
        assert solve("cat", "dogs", ["cat", "dogs", "cot", "dog"]) is None

    def test_returns_a_trivial_path_when_start_equals_end(self):
        assert solve("cat", "cat", ["cat"]) == ["cat"]
