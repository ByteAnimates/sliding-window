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



if __name__ == '__main__':
    main()
