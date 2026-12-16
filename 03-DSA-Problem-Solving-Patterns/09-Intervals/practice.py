"""Practice: Intervals.

Fill in each function, then uncomment the asserts and run:
    python3 practice.py
"""


def insert_interval(intervals, new_interval):
    """Insert a new interval and merge if necessary.

    intervals is sorted by start and non-overlapping.
    Expected: [[1, 3], [6, 9]], new=[2, 5] -> [[1, 5], [6, 9]]
    """
    # TODO: add intervals before, merge overlaps, add the rest.
    pass


def erase_overlap_intervals(intervals):
    """Return the minimum number of intervals to remove to make them disjoint.

    Greedy: keep the interval that ends first.
    Expected: [[1, 2], [2, 3], [3, 4], [1, 3]] -> 1
    """
    # TODO: sort by end and count kept intervals.
    pass


if __name__ == "__main__":
    # assert insert_interval([[1, 3], [6, 9]], [2, 5]) == [[1, 5], [6, 9]]
    # assert erase_overlap_intervals([[1, 2], [2, 3], [3, 4], [1, 3]]) == 1
    print("Fill in the TODOs, then uncomment the asserts.")
