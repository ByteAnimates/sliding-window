"""
Run it: python3 main.py

The reel's claim is arithmetic: two windows sitting next to each other share everything
but their ends, so the next total is the last one plus what came in minus what went out.
One add and one subtract per step instead of k of them.
"""

from sliding_window import max_sum

VALUES = [4, 12, 7, 3, 18, 9, 2, 11]   # the eight the reel scans
K = 3


def additions(a: list[int], k: int) -> int:
    """Additions the sliding version performs, including building the first window."""
    if k > len(a):
        return 0
    return k + 2 * (len(a) - k)   # k to seed it, then one += and one -= per step


def naive_max_sum(a: list[int], k: int) -> tuple[list[int], int]:
    """The version that re-adds every window. Returns the answer and the additions used."""
    best, at, adds = None, 0, 0
    for i in range(len(a) - k + 1):
        total = 0
        for v in a[i:i + k]:
            total += v
            adds += 1
        if best is None or total > best:
            best, at = total, i
    return a[at:at + k], adds


def main() -> None:
    window = max_sum(VALUES, K)

    print(f'\n  {VALUES}   k = {K}\n')
    total = sum(VALUES[:K])
    for i in range(len(VALUES) - K + 1):
        w = VALUES[i:i + K]
        if i:
            total += VALUES[i + K - 1] - VALUES[i - 1]
            note = f'+{VALUES[i + K - 1]} −{VALUES[i - 1]}'
        else:
            note = 'seed'
        mark = '  <-' if w == window else ''
        print(f'    {str(w):<16} {total:>3}   {note:<10}{mark}')

    fast = additions(VALUES, K)
    _, slow = naive_max_sum(VALUES, K)
    print(f'\n  best window {window}, sum {sum(window)}\n')
    print(f'  sliding   {fast} additions')
    print(f'  re-adding {slow} additions')
    print(
        f'\n  The gap widens with k, not with the array: the sliding version stops caring\n'
        f'  what k is at all after the first window. That is O(n) against O(n·k).\n'
    )
    print('   k   sliding   re-adding')
    for k in range(1, len(VALUES) + 1):
        a, b = additions(VALUES, k), naive_max_sum(VALUES, k)[1]
        verdict = 'loses' if a > b else ('breaks even' if a == b else 'wins')
        print(f'  {k:>2}   {a:>7}   {b:>9}   {verdict}')
    print(
        f'\n  Worth seeing the top of that table: at k = 1 the trick LOSES. An add and a\n'
        f'  subtract is two operations, and re-adding a window of one is only one, so it\n'
        f'  does not pay until k = 3. The reel uses k = {K} — the smallest k where there is\n'
        f'  anything to show.\n'
    )


# ── the claims above, checked ────────────────────────────────────────────────────

# It finds the same window as re-adding every time, which is the only thing that matters.
assert max_sum(VALUES, K) == naive_max_sum(VALUES, K)[0]

# THE CLAIM: one add and one subtract per step, so the cost stops depending on k.
assert additions(VALUES, K) < naive_max_sum(VALUES, K)[1]

# AND THE HONEST EDGE OF IT. Two operations per step is not free: below k = 3 the trick
# costs MORE than just re-adding, because re-adding a window of one or two is cheaper than
# an add and a subtract. It breaks even at k = 2 and wins from k = 3 — which is the k the
# reel uses, and the smallest one where there is anything to show.
assert additions(VALUES, 1) > naive_max_sum(VALUES, 1)[1], 'at k=1 the trick loses'
assert additions(VALUES, 2) == naive_max_sum(VALUES, 2)[1], 'at k=2 it breaks even'
for _k in range(3, len(VALUES)):
    assert additions(VALUES, _k) < naive_max_sum(VALUES, _k)[1], _k

# And the other end: at k = n there is exactly one window and nothing to slide, so the
# two are the same work again. The trick only exists in the middle.
assert additions(VALUES, len(VALUES)) == naive_max_sum(VALUES, len(VALUES))[1]

# It agrees with brute force at every window size, not just the reel's.
for _k in range(1, len(VALUES) + 1):
    assert max_sum(VALUES, _k) == naive_max_sum(VALUES, _k)[0], _k

# Ties go to the earliest window: the update is `>` not `>=`.
assert max_sum([5, 1, 5], 1) == [5]

# Negatives work — the running total is arithmetic, not a maximum.
assert max_sum([-5, -1, -9], 1) == [-1]
assert max_sum([2, -8, 2, 2], 2) == [2, 2]

# The whole array as one window.
assert max_sum(VALUES, len(VALUES)) == VALUES

if __name__ == '__main__':
    main()
