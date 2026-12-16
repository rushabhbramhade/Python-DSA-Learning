"""Practice: Greedy.

Fill in each function, then uncomment the asserts and run:
    python3 practice.py
"""


def max_non_overlapping(intervals):
    """Return the maximum number of non-overlapping intervals.

    Touching intervals are allowed.
    Expected: [[1, 2], [2, 3], [3, 4], [1, 3]] -> 3
    """
    # TODO: sort by end and keep the earliest finishing interval.
    pass


def can_complete_circuit(gas, cost):
    """Return the starting station index, or -1 if the circuit is impossible.

    Expected: gas=[1, 2, 3, 4, 5], cost=[3, 4, 5, 1, 2] -> 3
    """
    # TODO: track total surplus and the current tank; reset the start.
    pass


if __name__ == "__main__":
    # assert max_non_overlapping([[1, 2], [2, 3], [3, 4], [1, 3]]) == 3
    # assert can_complete_circuit([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]) == 3
    # assert can_complete_circuit([2, 3, 4], [3, 4, 3]) == -1
    print("Fill in the TODOs, then uncomment the asserts.")
