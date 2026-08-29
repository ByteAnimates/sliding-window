"""
Run it: python3 test_sliding_window.py   (or: pytest)
"""

from main import K, VALUES, additions, naive_max_sum
from sliding_window import max_sum


def test_it_finds_the_same_window_as_re_adding_every_time():
    assert max_sum(VALUES, K) == naive_max_sum(VALUES, K)[0]


def test_it_agrees_with_brute_force_at_every_window_size():
    for k in range(1, len(VALUES) + 1):
        assert max_sum(VALUES, k) == naive_max_sum(VALUES, k)[0], k


def test_the_trick_only_pays_from_k_of_three():
    # The honest edge of the episode's claim. An add and a subtract is TWO operations,
    # so re-adding a window of one or two is cheaper. It loses at k=1, breaks even at
    # k=2, and wins from k=3 — which is the k the reel uses.
    assert additions(VALUES, 1) > naive_max_sum(VALUES, 1)[1]
    assert additions(VALUES, 2) == naive_max_sum(VALUES, 2)[1]
    for k in range(3, len(VALUES)):
        assert additions(VALUES, k) < naive_max_sum(VALUES, k)[1], k


def test_at_the_full_width_there_is_nothing_to_slide():
    assert additions(VALUES, len(VALUES)) == naive_max_sum(VALUES, len(VALUES))[1]


def test_ties_go_to_the_earliest_window():
    # The update is `>` and not `>=`.
    assert max_sum([5, 1, 5], 1) == [5]


def test_negatives_work():
    # The running total is arithmetic, not a maximum, so nothing assumes positive values.
    assert max_sum([-5, -1, -9], 1) == [-1]
    assert max_sum([2, -8, 2, 2], 2) == [2, 2]


if __name__ == '__main__':
    passed = 0
    for name, fn in sorted(globals().items()):
        if name.startswith('test_'):
            fn()
            print(f'  ok  {name}')
            passed += 1
    print(f'\n{passed} tests passed\n')
