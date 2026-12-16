"""Graph basics: adjacency list, BFS and DFS."""

from collections import deque


class Graph:
    """An undirected graph stored as an adjacency list."""

    def __init__(self):
        self.adjacency = {}

    def add_vertex(self, vertex):
        self.adjacency.setdefault(vertex, [])

    def add_edge(self, first, second):
        self.add_vertex(first)
        self.add_vertex(second)
        self.adjacency[first].append(second)
        self.adjacency[second].append(first)

    def neighbours(self, vertex):
        return self.adjacency.get(vertex, [])


def bfs(graph, start):
    """Return vertices in breadth-first order."""
    visited = {start}
    queue = deque([start])
    order = []
    while queue:
        vertex = queue.popleft()
        order.append(vertex)
        for neighbour in graph.neighbours(vertex):
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
    return order


def dfs(graph, start, visited=None):
    """Return vertices in depth-first order."""
    if visited is None:
        visited = set()
    visited.add(start)
    order = [start]
    for neighbour in graph.neighbours(start):
        if neighbour not in visited:
            order.extend(dfs(graph, neighbour, visited))
    return order


def connected_components(graph):
    """Return the number of connected components."""
    visited = set()
    components = 0
    for vertex in graph.adjacency:
        if vertex not in visited:
            components += 1
            for reached in bfs(graph, vertex):
                visited.add(reached)
    return components


graph = Graph()
for a, b in [("A", "B"), ("A", "C"), ("B", "D"), ("E", "F")]:
    graph.add_edge(a, b)

print("adjacency:", graph.adjacency)
print("bfs:", bfs(graph, "A"))
print("dfs:", dfs(graph, "A"))
print("components:", connected_components(graph))

assert bfs(graph, "A") == ["A", "B", "C", "D"]
assert dfs(graph, "A") == ["A", "B", "D", "C"]
assert connected_components(graph) == 2

# TODO: add a `remove_edge` method and a `has_path` function.
