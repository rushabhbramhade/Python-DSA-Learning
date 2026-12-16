"""Greedy: activity selection, fractional knapsack and a failure case."""


def activity_selection(intervals):
    """Maximum number of non-overlapping activities."""
    intervals = sorted(intervals, key=lambda pair: pair[1])
    selected = []
    last_end = float("-inf")
    for start, end in intervals:
        if start >= last_end:
            selected.append((start, end))
            last_end = end
    return selected


def fractional_knapsack(items, capacity):
    """Maximum value when items can be split.

    items: list of (value, weight) pairs.
    """
    ranked = sorted(items, key=lambda pair: pair[0] / pair[1], reverse=True)
    total_value = 0.0
    for value, weight in ranked:
        if capacity <= 0:
            break
        take = min(weight, capacity)
        total_value += value * (take / weight)
        capacity -= take
    return total_value


def greedy_coins(coins, amount):
    """Greedy coin count; not always optimal."""
    count = 0
    for coin in sorted(coins, reverse=True):
        count += amount // coin
        amount %= coin
    return count if amount == 0 else -1


print("activities:", activity_selection([(1, 4), (3, 5), (0, 6), (5, 7), (8, 9)]))
print("knapsack:", fractional_knapsack([(60, 10), (100, 20), (120, 30)], 50))
print("greedy coins:", greedy_coins([1, 3, 4], 6))

assert activity_selection([(1, 4), (3, 5), (0, 6), (5, 7), (8, 9)]) == [(1, 4), (5, 7), (8, 9)]
assert fractional_knapsack([(60, 10), (100, 20), (120, 30)], 50) == 240.0
assert greedy_coins([1, 3, 4], 6) == 3   # optimal is 2: 3 + 3

# TODO: write `minimum_arrows(intervals)` and prove the greedy choice in a comment.
