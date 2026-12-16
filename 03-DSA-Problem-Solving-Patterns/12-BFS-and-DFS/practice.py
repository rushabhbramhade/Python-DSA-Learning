"""Practice: BFS and DFS.

Fill in each function, then uncomment the asserts and run:
    python3 practice.py
"""

from collections import deque


def flood_fill(image, start_row, start_column, new_color):
    """Recolour the connected region containing the start cell.

    Expected: [[1, 1, 0]], start=(0, 0), new=2 -> [[2, 2, 0]]
    """
    # TODO: DFS or BFS from the start, changing cells of the old colour.
    pass


def shortest_path(grid):
    """Shortest path from top-left to bottom-right through 0 cells.

    Return the number of steps, or -1 if unreachable.
    Expected: [[0, 0], [0, 0]] -> 2
    """
    # TODO: BFS with a queue of (row, column, distance).
    pass


if __name__ == "__main__":
    # assert flood_fill([[1, 1, 0]], 0, 0, 2) == [[2, 2, 0]]
    # assert shortest_path([[0, 0], [0, 0]]) == 2
    # assert shortest_path([[0, 1], [1, 0]]) == -1
    print("Fill in the TODOs, then uncomment the asserts.")
