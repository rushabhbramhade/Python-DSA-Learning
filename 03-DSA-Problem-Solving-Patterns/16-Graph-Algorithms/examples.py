"""Graph algorithms: topological sort and Dijkstra."""

import heapq
from collections import deque


def topological_sort(vertices, edges):
    """Return a valid order, or [] when the graph has a cycle."""
    graph = [[] for _ in range(vertices)]
    indegree = [0] * vertices

    for before, after in edges:
        graph[before].append(after)
        indegree[after] += 1

    queue = deque(vertex for vertex in range(vertices) if indegree[vertex] == 0)
    order = []
    while queue:
        vertex = queue.popleft()
        order.append(vertex)
        for neighbour in graph[vertex]:
            indegree[neighbour] -= 1
            if indegree[neighbour] == 0:
                queue.append(neighbour)

    return order if len(order) == vertices else []


def dijkstra(graph, start):
    """Return the shortest distance from start to every vertex."""
    distances = {vertex: float("inf") for vertex in graph}
    distances[start] = 0
    heap = [(0, start)]

    while heap:
        distance, vertex = heapq.heappop(heap)
        if distance > distances[vertex]:
            continue
        for neighbour, weight in graph[vertex]:
            new_distance = distance + weight
            if new_distance < distances[neighbour]:
                distances[neighbour] = new_distance
                heapq.heappush(heap, (new_distance, neighbour))

    return distances


# 0 -> 1 -> 3, 0 -> 2 -> 3
print("topological:", topological_sort(4, [(0, 1), (0, 2), (1, 3), (2, 3)]))
print("cycle:", topological_sort(2, [(0, 1), (1, 0)]))

weighted = {
    "A": [("B", 1), ("C", 4)],
    "B": [("C", 2), ("D", 5)],
    "C": [("D", 1)],
    "D": [],
}
print("dijkstra:", dijkstra(weighted, "A"))

assert topological_sort(4, [(0, 1), (0, 2), (1, 3), (2, 3)]) == [0, 1, 2, 3]
assert topological_sort(2, [(0, 1), (1, 0)]) == []
assert dijkstra(weighted, "A") == {"A": 0, "B": 1, "C": 3, "D": 4}

# TODO: implement union-find and use it to detect a redundant edge.
