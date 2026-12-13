"""Sliding window on sums, and the deque version you need once negatives turn up."""
from collections import deque


def longest_at_most(a, k):
    """Longest run of consecutive entries with sum <= k. Needs every entry > 0."""
    if any(x <= 0 for x in a):
        raise ValueError("the window only works when every entry is positive")
    best = lo = total = 0
    for hi, x in enumerate(a):
        total += x
        while total > k:          # too big, and every longer run is too, so move lo
            total -= a[lo]
            lo += 1
        best = max(best, hi - lo + 1)
    return best


def shortest_at_least_window(a, k):
    """Shortest run with sum >= k (0 if none). Right for positive entries only."""
    best, lo, total = 0, 0, 0
    for hi, x in enumerate(a):
        total += x
        while total >= k and lo <= hi:
            best = hi - lo + 1 if best == 0 else min(best, hi - lo + 1)
            total -= a[lo]
            lo += 1
    return best


def shortest_at_least(a, k):
    """Shortest run with sum >= k (0 if none), negatives allowed: prefix sums and a deque of starts."""
    prefix = [0]
    for x in a:
        prefix.append(prefix[-1] + x)
    best, starts = 0, deque()
    for j, p in enumerate(prefix):
        while starts and p - prefix[starts[0]] >= k:
            i = starts.popleft()
            best = j - i if best == 0 else min(best, j - i)
        while starts and prefix[starts[-1]] >= p:   # a later, lower prefix is always a better start
            starts.pop()
        starts.append(j)
    return best
