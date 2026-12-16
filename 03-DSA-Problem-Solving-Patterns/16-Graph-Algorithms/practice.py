"""Practice: Graph Algorithms.

Fill in each function, then uncomment the asserts and run:
    python3 practice.py
"""

import heapq
from collections import deque


def can_finish(num_courses, prerequisites):
    """Return True when all courses can be finished.

    prerequisites[i] = [course, prerequisite].
    Expected: 2, [[1, 0]] -> True
    Expected: 2, [[1, 0], [0, 1]] -> False
    """
    # TODO: build the graph and run Kahn's topological sort.
    pass


def network_delay(times, n, start):
    """Return the time for all n nodes to receive a signal, or -1.

    times[i] = (source, target, weight).
    Expected: [(2, 1, 1), (2, 3, 1), (3, 4, 1)], n=4, start=2 -> 2
    """
    # TODO: build an adjacency list and run Dijkstra from start.
    pass


if __name__ == "__main__":
    # assert can_finish(2, [[1, 0]]) is True
    # assert can_finish(2, [[1, 0], [0, 1]]) is False
    # assert network_delay([(2, 1, 1), (2, 3, 1), (3, 4, 1)], 4, 2) == 2
    # assert network_delay([(1, 2, 1)], 2, 2) == -1
    print("Fill in the TODOs, then uncomment the asserts.")
