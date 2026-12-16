"""Prefix sums: range queries, subarray counts and pivot points."""


def build_prefix(numbers):
    """prefix[i] is the sum of the first i numbers."""
    prefix = [0] * (len(numbers) + 1)
    for index, number in enumerate(numbers):
        prefix[index + 1] = prefix[index] + number
    return prefix


def range_sum(prefix, left, right):
    """Sum numbers[left:right + 1] in O(1)."""
    return prefix[right + 1] - prefix[left]


def subarray_sum_count(numbers, target):
    """Count subarrays whose sum equals target, including negatives."""
    counts = {0: 1}
    running = 0
    answer = 0
    for number in numbers:
        running += number
        answer += counts.get(running - target, 0)
        counts[running] = counts.get(running, 0) + 1
    return answer


def pivot_index(numbers):
    """Return the first index where left sum equals right sum."""
    total = sum(numbers)
    left_sum = 0
    for index, number in enumerate(numbers):
        if left_sum == total - left_sum - number:
            return index
        left_sum += number
    return -1


numbers = [2, 4, 1, 7, 3]
prefix = build_prefix(numbers)
print("prefix:", prefix)
print("sum[1:4]:", range_sum(prefix, 1, 3))
print("subarrays summing to 7:", subarray_sum_count(numbers, 7))
print("pivot:", pivot_index([1, 7, 3, 6, 5, 6]))

assert prefix == [0, 2, 6, 7, 14, 17]
assert range_sum(prefix, 1, 3) == 12
assert subarray_sum_count([1, 1, 1], 2) == 2
assert subarray_sum_count([1, -1, 0], 0) == 3
assert pivot_index([1, 7, 3, 6, 5, 6]) == 3
assert pivot_index([1, 2, 3]) == -1

# TODO: count subarrays whose sum is divisible by k.
