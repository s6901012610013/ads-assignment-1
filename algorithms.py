from __future__ import annotations


def sum_divisible_in_range(low: int, high: int, k: int) -> int:
    if low % k == 0:
        first = low
    else:
        first = low + (k - (low % k))
    if high % k == 0:
        last = high
    else:
        last = high - (high % k)
    count = (last - first) / k + 1
    total = count * (first + last) / 2
    return total


def find_balance_point(weights: list[int]) -> int:
    if not weights:
        return -1
    right_sum = sum(weights) - weights[0]
    left_sum = 0
    i = 0
    while i < len(weights):
        if right_sum == left_sum:
            return i
        if i == len(weights) - 1:
            break
        right_sum -= weights[i+1]
        left_sum += weights[i]
        i += 1
    return -1
        
        





def has_schedule_conflict(slots: list[tuple[int, int]]) -> bool:
    """Return True if any two half-open time slots [start, end) overlap; False otherwise.

    - Each slot is a tuple (start, end) with start < end.
    - Touching boundaries do NOT overlap: (1, 3) and (3, 5) -> False.
    - Identical or partially overlapping slots DO overlap: (2, 5) and (4, 7) -> True.
    - Empty list or a single slot has no conflict (-> False).

    Target Time Complexity: O(n log n)
    """
    # TODO (Commit 5): Implement in O(n log n) time without checking all pairs
    pass
