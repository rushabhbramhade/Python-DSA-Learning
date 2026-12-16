# Graph Algorithms

[← Back to Algorithms](../README.md)

Graphs model relationships. The main questions are reachability, ordering, shortest paths, connectivity and minimum spanning trees, and each has a standard algorithm.

## What you should learn

- Graph representations and their costs
- BFS and DFS as building blocks
- Topological sort with Kahn's algorithm
- Dijkstra's shortest path
- Bellman-Ford, union-find and minimum spanning trees

## Key concepts

### Representations

- **Adjacency list:** `graph[u] = [(v, weight), ...]`. Space O(V + E), best for sparse graphs.
- **Adjacency matrix:** V×V table. Edge lookup O(1), space O(V²), best for dense graphs.

### Traversal

BFS uses a queue and finds shortest paths in unweighted graphs. DFS uses recursion or a stack and is used for components, cycles and topological order.

### Topological sort

Only for directed acyclic graphs (DAGs). Kahn's algorithm repeatedly removes vertices with indegree zero. If fewer than V vertices are removed, the graph has a cycle.

### Dijkstra

For non-negative edge weights. Use a min-heap of `(distance, vertex)`, relax each edge, and skip stale heap entries.

```
distance[start] = 0
while heap:
    dist, u = pop
    if dist > distance[u]: continue
    for v, w in graph[u]:
        if dist + w < distance[v]:
            update and push
```

### Bellman-Ford

Handles negative edges and detects negative cycles. Relax every edge V-1 times: O(VE). Slower than Dijkstra but more general.

### Minimum spanning tree

Connects all vertices with minimum total edge weight.

- **Kruskal:** sort edges, add them with union-find if they do not form a cycle. O(E log E).
- **Prim:** grow a tree from one vertex using a min-heap. O(E log V).

### Union-find

Supports dynamic connectivity with near-constant amortised operations. Used by Kruskal and by problems that add edges over time.

## Complexity

| Algorithm | Time | Space | Use |
|-----------|------|-------|-----|
| BFS / DFS | O(V + E) | O(V) | Reachability, components |
| Topological sort | O(V + E) | O(V) | Dependency order |
| Dijkstra (binary heap) | O((V + E) log V) | O(V + E) | Non-negative weights |
| Bellman-Ford | O(VE) | O(V) | Negative edges |
| Floyd-Warshall | O(V³) | O(V²) | All pairs |
| Kruskal | O(E log E) | O(V + E) | MST |
| Prim | O(E log V) | O(V + E) | MST |

Choose the simplest algorithm whose constraints and edge weights it supports.

## Example

Open [`examples.py`](examples.py), trace it by hand, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Running Dijkstra on a graph with negative edge weights.
- Forgetting to skip stale heap entries, which wastes time but not correctness.
- Returning a topological order when the graph contains a cycle.
- Using an adjacency matrix for a sparse graph and wasting memory.
- Forgetting to mark vertices visited in BFS/DFS.

## Practice

- Implement Bellman-Ford and detect a negative cycle.
- Implement Kruskal's MST with union-find.
- Find the shortest path and reconstruct it with parent pointers.
- Detect a cycle in a directed graph using DFS colors.

## My notes

TODO: Summarise the algorithm in your own words. Include the key invariant, the complexity and one bug you fixed.

- [ ] I can implement the algorithm without notes.
- [ ] I can explain why it is correct.
- [ ] I can state and justify the complexity.
- [ ] I completed the practice tasks.

---

[← Algorithms](../README.md) · [Python Libraries →](../../05-Python-Libraries/README.md)
