from __future__ import annotations


def sum_divisible_in_range(low: int, high: int, k: int) -> int:
    #A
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
    #B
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
    #C
    if len(slots) < 1:
        return False
    sorted_slots = sorted(slots, key=lambda slot: slot[0])

    for i in range(len(slots) - 1):
        current_end = sorted_slots[i][1]
        next_start = sorted_slots[i+1][0]
        if current_end > next_start:
            return True
    return False
