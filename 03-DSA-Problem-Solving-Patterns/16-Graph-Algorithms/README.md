# 16 — Graph Algorithms

[← Back to Patterns](../README.md)

Choose BFS, topological sort, Dijkstra or union-find based on whether the problem needs order, distance or connectivity.

## Definition

Graph algorithms answer questions about relationships: what is reachable, in what order should tasks run, what is the cheapest route, and which vertices belong together. The right algorithm depends on whether edges are weighted, whether the graph is directed, and whether negative weights exist.

## Working principle

1. Model the problem as vertices and edges, and decide directed or undirected.
2. Choose the algorithm: BFS for unweighted distance, topological sort for dependencies, Dijkstra for non-negative weights, union-find for connectivity.
3. Build an adjacency list.
4. Run the algorithm while tracking visited, indegree or distance.
5. Reconstruct the answer if a path or ordering is required.

## When to use it

- Tasks have dependencies and need a valid order.
- You need the shortest path with non-negative weights.
- You need to connect components cheaply (MST).
- You need to detect a cycle in a directed graph.
- You need to group connected items dynamically.

## How to recognize the pattern

- The words `course schedule`, `dependency`, `network`, `route` or `connect` appear.
- The input is a list of edges.
- The problem asks for the cheapest or fastest path.
- Edges have weights or costs.
- The problem asks whether all nodes can be reached or connected.

## Common variations

- **Topological sort (Kahn):** BFS with indegrees; detects cycles.
- **Dijkstra:** greedy shortest path with a min-heap; no negative edges.
- **Bellman-Ford:** handles negative edges; detects negative cycles.
- **Union-find:** dynamic connectivity and Kruskal's MST.
- **Floyd-Warshall:** all-pairs shortest paths in O(V³).
- **Prim/Kruskal:** minimum spanning tree.

## Python implementation example

```python
def topological_sort(vertices, edges):
    graph = [[] for _ in range(vertices)]
    indegree = [0] * vertices
    for before, after in edges:
        graph[before].append(after)
        indegree[after] += 1

    queue = deque(i for i in range(vertices) if indegree[i] == 0)
    order = []
    while queue:
        vertex = queue.popleft()
        order.append(vertex)
        for neighbour in graph[vertex]:
            indegree[neighbour] -= 1
            if indegree[neighbour] == 0:
                queue.append(neighbour)
    return order if len(order) == vertices else []
```

The complete runnable version, with several examples and assertions, is in [`examples.py`](examples.py). Run it with:

```bash
python3 examples.py
```

## Time and space complexity

BFS/DFS and topological sort: **O(V + E)**. Dijkstra with a binary heap: **O((V + E) log V)**. Bellman-Ford: O(VE). Floyd-Warshall: O(V³). Kruskal: O(E log E). Space is O(V + E) for the graph plus O(V) for auxiliary arrays.

## Common mistakes

- Using Dijkstra with negative edge weights.
- Forgetting to skip stale heap entries when a shorter distance is found.
- Declaring a topological order when a cycle exists.
- Using a visited set where distances need to be updated.
- Mixing 0-indexed and 1-indexed vertices.

## Practice exercises

Solve these in the separate [LeetCode repository](https://github.com/rushabhbramhade/LeetCode), not here. Write one line of notes for each: which signal pointed to this pattern?

- Course Schedule
- Network Delay Time
- Cheapest Flights Within K Stops
- Redundant Connection
- Number of Connected Components in an Undirected Graph
- Min Cost to Connect All Points
- Alien Dictionary
- Path with Maximum Probability

Then complete [`practice.py`](practice.py) without looking at `examples.py`.

## My notes

TODO: Write your own explanation. Include the problem that made the pattern click and the mistake you made first.

- [ ] I can explain the pattern without notes.
- [ ] I completed `practice.py`.
- [ ] I solved at least three practice problems.
- [ ] I can state the time and space complexity.

---

[← Dynamic Programming](../15-Dynamic-Programming/README.md) · [Patterns →](../README.md)
