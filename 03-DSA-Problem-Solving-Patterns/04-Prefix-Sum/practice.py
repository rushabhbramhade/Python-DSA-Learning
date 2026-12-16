"""Practice: Prefix Sum.

Fill in each function, then uncomment the asserts and run:
    python3 practice.py
"""


def range_sum(numbers, left, right):
    """Return the sum of numbers[left:right + 1].

    Build a prefix array once, then answer in O(1).
    Expected: [3, 1, 4, 1, 5], left=1, right=3 -> 6
    """
    # TODO: build the prefix array and return the difference.
    pass


def subarray_sum_count(numbers, target):
    """Count contiguous subarrays whose sum equals target.

    Numbers may be negative.
    Expected: [1, 1, 1], target=2 -> 2
    """
    # TODO: use a dictionary of prefix sum counts.
    pass


if __name__ == "__main__":
    # assert range_sum([3, 1, 4, 1, 5], 1, 3) == 6
    # assert subarray_sum_count([1, 1, 1], 2) == 2
    # assert subarray_sum_count([1, -1, 0], 0) == 3
    print("Fill in the TODOs, then uncomment the asserts.")
