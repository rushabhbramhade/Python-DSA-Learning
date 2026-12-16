"""Sliding window: fixed size, variable size and a shortest window."""


def max_sum_fixed(numbers, k):
    """Maximum sum of any contiguous window of size k."""
    if k <= 0 or len(numbers) < k:
        raise ValueError("k must be between 1 and the list length")

    window = sum(numbers[:k])
    best = window
    for right in range(k, len(numbers)):
        window += numbers[right] - numbers[right - k]
        best = max(best, window)
    return best


def longest_unique_substring(text):
    """Length of the longest substring without repeating characters."""
    last_seen = {}
    left = 0
    best = 0
    for right, ch in enumerate(text):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best


def min_subarray_len(target, numbers):
    """Shortest subarray with sum >= target (numbers must be positive)."""
    left = 0
    total = 0
    best = float("inf")
    for right, number in enumerate(numbers):
        total += number
        while total >= target:
            best = min(best, right - left + 1)
            total -= numbers[left]
            left += 1
    return 0 if best == float("inf") else best


print("max sum of 3:", max_sum_fixed([1, 4, 2, 10, 2, 3], 3))
print("longest unique:", longest_unique_substring("abcabcbb"))
print("shortest >= 7:", min_subarray_len(7, [2, 3, 1, 2, 4, 3]))

assert max_sum_fixed([1, 4, 2, 10, 2, 3], 3) == 16
assert longest_unique_substring("abcabcbb") == 3
assert longest_unique_substring("bbbbb") == 1
assert min_subarray_len(7, [2, 3, 1, 2, 4, 3]) == 2
assert min_subarray_len(100, [1, 2]) == 0

# TODO: write `longest_ones_after_one_flip(binary_list)` using the same pattern.
