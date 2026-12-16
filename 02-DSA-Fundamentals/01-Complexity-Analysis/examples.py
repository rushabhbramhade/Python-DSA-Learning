"""Complexity examples: read the comments, then predict each answer."""


def constant_operation(items):
    """O(1): the number of steps does not depend on the input size."""
    return items[0] if items else None


def linear_sum(items):
    """O(n): one pass over the input."""
    total = 0
    for item in items:
        total += item
    return total


def quadratic_pairs(items):
    """O(n^2): a nested loop over the same input."""
    pairs = []
    for a in items:
        for b in items:
            pairs.append((a, b))
    return pairs


def logarithmic_halving(n):
    """O(log n): the input is halved each iteration."""
    steps = 0
    while n > 1:
        n = n // 2
        steps += 1
    return steps


def linear_space_copy(items):
    """O(n) time and O(n) extra space."""
    return items.copy()


assert constant_operation([10, 20, 30]) == 10
assert linear_sum([1, 2, 3, 4]) == 10
assert quadratic_pairs([1, 2]) == [(1, 1), (1, 2), (2, 1), (2, 2)]
assert logarithmic_halving(8) == 3
assert linear_space_copy([1, 2]) is not None

print("log2(1024) steps:", logarithmic_halving(1024))

# TODO: write a function with O(n log n) time and label it correctly.
