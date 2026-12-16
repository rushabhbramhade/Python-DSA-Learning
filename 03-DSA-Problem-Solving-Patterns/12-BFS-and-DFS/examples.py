"""BFS and DFS: islands on a grid and an unweighted shortest path."""

from collections import deque


def count_islands(grid):
    """Count connected groups of '1' cells. The grid is modified in place."""
    if not grid or not grid[0]:
        return 0

    rows, columns = len(grid), len(grid[0])

    def sink(row, column):
        if row < 0 or row >= rows or column < 0 or column >= columns:
            return
        if grid[row][column] != "1":
            return
        grid[row][column] = "0"
        sink(row + 1, column)
        sink(row - 1, column)
        sink(row, column + 1)
        sink(row, column - 1)

    islands = 0
    for row in range(rows):
        for column in range(columns):
            if grid[row][column] == "1":
                islands += 1
                sink(row, column)
    return islands


def shortest_path(grid):
    """Shortest path from top-left to bottom-right through 0 cells.

    Returns the number of steps, or -1 when no path exists.
    """
    if not grid or grid[0][0] == 1 or grid[-1][-1] == 1:
        return -1

    rows, columns = len(grid), len(grid[0])
    queue = deque([(0, 0, 0)])
    visited = {(0, 0)}

    while queue:
        row, column, distance = queue.popleft()
        if row == rows - 1 and column == columns - 1:
            return distance

        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            new_row, new_column = row + dr, column + dc
            if 0 <= new_row < rows and 0 <= new_column < columns:
                if grid[new_row][new_column] == 0 and (new_row, new_column) not in visited:
                    visited.add((new_row, new_column))
                    queue.append((new_row, new_column, distance + 1))
    return -1


grid = [
    ["1", "1", "0", "0"],
    ["1", "0", "0", "1"],
    ["0", "0", "1", "1"],
]
print("islands:", count_islands(grid))

maze = [
    [0, 0, 0],
    [1, 1, 0],
    [0, 0, 0],
]
print("shortest path:", shortest_path(maze))

assert count_islands([
    ["1", "1", "0"],
    ["0", "1", "0"],
    ["0", "0", "1"],
]) == 2
assert shortest_path(maze) == 4
assert shortest_path([[0, 1], [1, 0]]) == -1

# TODO: implement `has_path(graph, source, target)` with DFS.
