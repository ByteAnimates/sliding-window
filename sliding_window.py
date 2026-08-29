# Sliding Window — O(n)
# As shown in the reel
# Generated from the episode; edits here are overwritten. See the README.

def max_sum(a, k):
    s = best = sum(a[:k])
    at = 0
    for i in range(k, len(a)):
        s += a[i] - a[i-k]
        if s > best:
            best, at = s, i-k+1
    return a[at:at+k]
