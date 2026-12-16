# 12 — BFS and DFS

[← Back to Patterns](../README.md)

Traverse a graph or grid by distance with BFS, or by depth with DFS, always tracking what you have visited.

## Definition

Breadth-first search (BFS) explores all neighbours at the current distance before moving further, using a queue. Depth-first search (DFS) follows one path as far as possible before backtracking, using recursion or a stack. Both visit every reachable vertex once.

## Working principle

1. Represent the graph as an adjacency list or treat the grid as implicit.
2. Create a visited set and a queue (BFS) or stack/recursion (DFS).
3. Mark a vertex when you add it, not when you remove it.
4. Process neighbours that are inside bounds and unvisited.
5. For BFS, process level by level to track distance.

## When to use it

- You need the shortest path in an unweighted graph.
- You need to count connected components or islands.
- You need to check reachability or detect a cycle.
- You need to flood-fill a region.
- You need to explore all paths or detect a bipartite graph.

## How to recognize the pattern

- The input is a grid, graph, matrix or network.
- The words `shortest path`, `connected`, `island`, `reachable` or `flood fill` appear.
- Movement is between neighbouring cells or vertices.
- Every edge has the same cost, which makes BFS valid.
- The problem asks for levels or minimum steps.

## Common variations

- **BFS on a grid:** four or eight directions, distance tracked by levels.
- **Multi-source BFS:** start from many cells at once, as in rotting oranges.
- **DFS components:** run DFS from every unvisited vertex.
- **Iterative DFS:** use an explicit stack for very deep graphs.
- **Topological sort:** DFS postorder or BFS with indegrees.

## Python implementation example

```python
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

The complete runnable version, with several examples and assertions, is in [`examples.py`](examples.py). Run it with:

```bash
python3 examples.py
```

## Time and space complexity

**O(V + E)** time for a graph, because each vertex and edge is examined once. For a grid with R rows and C columns, this is **O(R · C)**. Space is O(V) or O(R · C) for the visited set and queue/stack. Recursive DFS also uses O(V) stack space in the worst case.

## Common mistakes

- Forgetting the visited set and looping forever on a cycle.
- Marking a cell visited when it is popped instead of when it is queued, causing duplicates.
- Checking bounds after indexing the grid.
- Using BFS for a weighted shortest path; use Dijkstra instead.
- Recursing too deeply on a large grid.

## Practice exercises

Solve these in the separate [LeetCode repository](https://github.com/rushabhbramhade/LeetCode), not here. Write one line of notes for each: which signal pointed to this pattern?

- Number of Islands
- Rotting Oranges
- Clone Graph
- Course Schedule
- Word Ladder
- Shortest Path in Binary Matrix
- Flood Fill
- Is Graph Bipartite?

Then complete [`practice.py`](practice.py) without looking at `examples.py`.

## My notes

TODO: Write your own explanation. Include the problem that made the pattern click and the mistake you made first.

- [ ] I can explain the pattern without notes.
- [ ] I completed `practice.py`.
- [ ] I solved at least three practice problems.
- [ ] I can state the time and space complexity.

---

[← Tree Traversal](../11-Tree-Traversal/README.md) · [Heap and Top K →](../13-Heap-and-Top-K/README.md)
