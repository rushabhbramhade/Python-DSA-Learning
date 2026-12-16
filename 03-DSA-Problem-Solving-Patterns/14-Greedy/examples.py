"""Greedy: activity selection, jumps and a coin-change counterexample."""


def activity_selection(intervals):
    """Select the maximum number of non-overlapping activities."""
    intervals = sorted(intervals, key=lambda pair: pair[1])
    selected = []
    last_end = float("-inf")
    for start, end in intervals:
        if start >= last_end:
            selected.append((start, end))
            last_end = end
    return selected


def can_jump(numbers):
    """Return True when the last index is reachable."""
    reach = 0
    for index, jump in enumerate(numbers):
        if index > reach:
            return False
        reach = max(reach, index + jump)
    return True


def min_jumps(numbers):
    """Return the minimum jumps to reach the end (input is reachable)."""
    jumps = 0
    current_end = 0
    farthest = 0
    for index in range(len(numbers) - 1):
        farthest = max(farthest, index + numbers[index])
        if index == current_end:
            jumps += 1
            current_end = farthest
    return jumps


def greedy_coins(coins, amount):
    """Greedy coin count. Correct only for some coin systems."""
    count = 0
    for coin in sorted(coins, reverse=True):
        count += amount // coin
        amount %= coin
    return count if amount == 0 else -1


print("activities:", activity_selection([(1, 4), (3, 5), (0, 6), (5, 7), (8, 9)]))
print("can jump:", can_jump([2, 3, 1, 1, 4]))
print("min jumps:", min_jumps([2, 3, 1, 1, 4]))
print("greedy coins [1, 3, 4], 6:", greedy_coins([1, 3, 4], 6))

assert activity_selection([(1, 4), (3, 5), (0, 6), (5, 7), (8, 9)]) == [(1, 4), (5, 7), (8, 9)]
assert can_jump([2, 3, 1, 1, 4]) is True
assert can_jump([3, 2, 1, 0, 4]) is False
assert min_jumps([2, 3, 1, 1, 4]) == 2

# Greedy is not always optimal: 3 + 3 beats 4 + 1 + 1.
assert greedy_coins([1, 3, 4], 6) == 3

# TODO: write `partition_labels(text)` and explain why the greedy choice is safe.
