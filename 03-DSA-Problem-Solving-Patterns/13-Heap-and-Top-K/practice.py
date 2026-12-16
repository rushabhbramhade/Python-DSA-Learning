"""Practice: Heap and Top K.

Fill in each function, then uncomment the asserts and run:
    python3 practice.py
"""

import heapq


def kth_smallest(numbers, k):
    """Return the k-th smallest value.

    Use a max-heap of size k (negate the values).
    Expected: [7, 10, 4, 3, 20, 15], k=3 -> 7
    """
    # TODO: keep a heap of size k.
    pass


def last_stone_weight(stones):
    """Smash the two heaviest stones until at most one remains.

    If x == y both disappear; otherwise the difference remains.
    Expected: [2, 7, 4, 1, 8, 1] -> 1
    """
    # TODO: use a max-heap via negation.
    pass


if __name__ == "__main__":
    # assert kth_smallest([7, 10, 4, 3, 20, 15], 3) == 7
    # assert last_stone_weight([2, 7, 4, 1, 8, 1]) == 1
    print("Fill in the TODOs, then uncomment the asserts.")
