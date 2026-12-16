"""Divide and conquer: maximum subarray, fast power and quickselect."""


def max_crossing_sum(numbers, low, middle, high):
    """Best sum that crosses the midpoint."""
    left_sum = float("-inf")
    total = 0
    for index in range(middle, low - 1, -1):
        total += numbers[index]
        left_sum = max(left_sum, total)

    right_sum = float("-inf")
    total = 0
    for index in range(middle + 1, high + 1):
        total += numbers[index]
        right_sum = max(right_sum, total)

    return left_sum + right_sum


def max_subarray(numbers, low=0, high=None):
    """Return the maximum subarray sum using divide and conquer."""
    if not numbers:
        return 0
    if high is None:
        high = len(numbers) - 1
    if low == high:
        return numbers[low]

    middle = (low + high) // 2
    left = max_subarray(numbers, low, middle)
    right = max_subarray(numbers, middle + 1, high)
    crossing = max_crossing_sum(numbers, low, middle, high)
    return max(left, right, crossing)


def power(base, exponent):
    """Fast exponentiation in O(log n)."""
    if exponent < 0:
        return 1 / power(base, -exponent)
    if exponent == 0:
        return 1
    half = power(base, exponent // 2)
    if exponent % 2 == 0:
        return half * half
    return half * half * base


def quickselect(numbers, k):
    """Return the k-th smallest value (1-indexed), average O(n)."""
    if not 1 <= k <= len(numbers):
        raise ValueError("k is out of range")
    pivot = numbers[len(numbers) // 2]
    smaller = [value for value in numbers if value < pivot]
    equal = [value for value in numbers if value == pivot]
    larger = [value for value in numbers if value > pivot]

    if k <= len(smaller):
        return quickselect(smaller, k)
    if k <= len(smaller) + len(equal):
        return pivot
    return quickselect(larger, k - len(smaller) - len(equal))


print("max subarray:", max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
print("2^10:", power(2, 10))
print("3rd smallest:", quickselect([7, 10, 4, 3, 20, 15], 3))

assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
assert max_subarray([-5, -2, -9]) == -2
assert power(2, 10) == 1024
assert power(2, -2) == 0.25
assert quickselect([7, 10, 4, 3, 20, 15], 3) == 7

# TODO: implement `count_inversions(numbers)` with a merge-sort variation.
