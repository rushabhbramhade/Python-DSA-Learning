# 12 — Graphs

[← Back to DSA Fundamentals](../README.md)

A graph is a set of vertices connected by edges. Graphs model networks, maps, dependencies, social connections and grids, and most graph problems start with BFS or DFS.

## What you should learn

- Vertices, edges, directed and undirected graphs
- Weighted versus unweighted graphs
- Adjacency list and adjacency matrix
- BFS and DFS traversal
- Connected components and cycles

## Key concepts

### Vocabulary

- **Vertex (node):** a point in the graph.
- **Edge:** a connection between two vertices.
- **Directed:** edges have a direction, like a one-way street.
- **Undirected:** edges work both ways.
- **Weighted:** each edge has a cost or distance.
- **Degree:** the number of edges touching a vertex.
- **Path:** a sequence of vertices connected by edges.
- **Cycle:** a path that returns to its start.

### Adjacency list

```python
graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A"],
    "D": ["B"],
}
```

This is the usual choice. Space is O(V + E), and iterating a vertex's neighbours is proportional to its degree.

### Adjacency matrix

A V×V grid where `matrix[i][j] = 1` when an edge exists. Lookup is O(1), but space is O(V²), which is wasteful for sparse graphs.

### BFS

Breadth-first search uses a queue. It visits vertices in increasing distance from the start (in edge count) and finds the shortest path in an unweighted graph.

```python
from collections import deque

def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    order = []
    while queue:
        vertex = queue.popleft()
        order.append(vertex)
        for neighbour in graph[vertex]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
    return order
```

### DFS

Depth-first search uses a stack or recursion. It explores as far as possible before backtracking. It is used for connected components, cycle detection and topological sorting.

### Visited set

Always track visited vertices in a graph with cycles. Without it, traversal loops forever.

### Connected components

Run BFS or DFS from every unvisited vertex. Each run discovers one component.

### Grids are graphs

Each cell is a vertex and each valid move is an edge. Most "islands" problems are graph traversals on a grid.

## Complexity

| Representation | Space | Check edge | Iterate neighbours |
|----------------|-------|------------|--------------------|
| Adjacency list | O(V + E) | O(degree) | O(degree) |
| Adjacency matrix | O(V²) | O(1) | O(V) |

| Traversal | Time | Space |
|-----------|------|-------|
| BFS | O(V + E) | O(V) |
| DFS | O(V + E) | O(V) |

`V` is the number of vertices and `E` the number of edges. BFS and DFS both visit every vertex and edge once.

## Example

Open [`examples.py`](examples.py), run it, then change the tests:

```bash
python3 examples.py
```

## Common mistakes

- Forgetting the visited set and looping forever on a cycle.
- Using a list as a queue in BFS and making it O(V²).
- Assuming BFS finds the shortest path in a weighted graph; it does not.
- Confusing directed and undirected edge insertion.

## Practice

- Count the number of islands in a grid.
- Find whether a path exists between two vertices.
- Detect a cycle in a directed graph.
- Find the shortest path in an unweighted graph using BFS.

## My notes

TODO: Summarise this topic in your own words. Include the operations you implemented, their complexity, and one problem where the structure was the right choice.

- [ ] I can implement the core operations without notes.
- [ ] I can state the complexity of each operation.
- [ ] I completed the practice tasks.
- [ ] I can explain when to use Python's built-in alternative instead.

---

[← Heaps](../11-Heaps/README.md) · [Advanced Data Structures →](../13-Advanced-Data-Structures/README.md)
