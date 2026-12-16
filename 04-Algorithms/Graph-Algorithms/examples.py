"""Graph algorithms: Dijkstra and topological sort."""

import heapq
from collections import deque


def dijkstra(graph, start):
    """Shortest distances from start; weights must be non-negative."""
    distances = {vertex: float("inf") for vertex in graph}
    distances[start] = 0
    heap = [(0, start)]

    while heap:
        distance, vertex = heapq.heappop(heap)
        if distance > distances[vertex]:
            continue
        for neighbour, weight in graph[vertex]:
            candidate = distance + weight
            if candidate < distances[neighbour]:
                distances[neighbour] = candidate
                heapq.heappush(heap, (candidate, neighbour))

    return distances


def topological_sort(vertices, edges):
    """Kahn's algorithm; returns [] when the graph has a cycle."""
    graph = [[] for _ in range(vertices)]
    indegree = [0] * vertices
    for before, after in edges:
        graph[before].append(after)
        indegree[after] += 1

    queue = deque(index for index in range(vertices) if indegree[index] == 0)
    order = []
    while queue:
        vertex = queue.popleft()
        order.append(vertex)
        for neighbour in graph[vertex]:
            indegree[neighbour] -= 1
            if indegree[neighbour] == 0:
                queue.append(neighbour)

    return order if len(order) == vertices else []


weighted = {
    "A": [("B", 4), ("C", 1)],
    "B": [("D", 1)],
    "C": [("B", 2), ("D", 5)],
    "D": [],
}
print("dijkstra:", dijkstra(weighted, "A"))
print("topological:", topological_sort(4, [(0, 1), (0, 2), (1, 3), (2, 3)]))
print("cycle:", topological_sort(2, [(0, 1), (1, 0)]))

assert dijkstra(weighted, "A") == {"A": 0, "B": 3, "C": 1, "D": 4}
assert topological_sort(4, [(0, 1), (0, 2), (1, 3), (2, 3)]) == [0, 1, 2, 3]
assert topological_sort(2, [(0, 1), (1, 0)]) == []

# TODO: implement Bellman-Ford and test it on a graph with a negative edge.
