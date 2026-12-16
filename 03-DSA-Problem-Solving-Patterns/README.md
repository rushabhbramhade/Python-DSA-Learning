# 03 — DSA Problem-Solving Patterns

[← Back to repository README](../README.md) · [Roadmap](../ROADMAP.md) · [Progress](../PROGRESS.md)

A pattern is a reusable way of thinking about a family of problems. Learning patterns is more useful than memorising individual solutions because a new problem often hides a familiar idea.

> **Scope:** This section explains patterns, not LeetCode answers. Solve the practice problems in the separate [LeetCode repository](https://github.com/rushabhbramhade/LeetCode) and write short notes here about *why* the pattern applied.

## The patterns

| # | Pattern | Core idea |
|---|---------|-----------|
| 01 | [Two Pointers](01-Two-Pointers/README.md) | Move two indices according to a rule |
| 02 | [Sliding Window](02-Sliding-Window/README.md) | Maintain a contiguous window that expands and shrinks |
| 03 | [Fast and Slow Pointers](03-Fast-and-Slow-Pointers/README.md) | Move at different speeds to detect cycles or find the middle |
| 04 | [Prefix Sum](04-Prefix-Sum/README.md) | Precompute cumulative values for O(1) range queries |
| 05 | [Hashing](05-Hashing/README.md) | Remember seen values and counts for O(1) lookup |
| 06 | [Binary Search](06-Binary-Search/README.md) | Halve a sorted or monotonic search space |
| 07 | [Stack Patterns](07-Stack-Patterns/README.md) | Use last-in, first-out order to match or evaluate |
| 08 | [Monotonic Stack](08-Monotonic-Stack/README.md) | Keep stack values ordered to find next greater or smaller |
| 09 | [Intervals](09-Intervals/README.md) | Sort ranges and merge, count or schedule them |
| 10 | [Recursion and Backtracking](10-Recursion-and-Backtracking/README.md) | Explore choices and undo them |
| 11 | [Tree Traversal](11-Tree-Traversal/README.md) | Visit every node in a meaningful order |
| 12 | [BFS and DFS](12-BFS-and-DFS/README.md) | Traverse graphs and grids by distance or depth |
| 13 | [Heap and Top K](13-Heap-and-Top-K/README.md) | Keep the k best items with a heap |
| 14 | [Greedy](14-Greedy/README.md) | Take the locally best choice when it is provably safe |
| 15 | [Dynamic Programming](15-Dynamic-Programming/README.md) | Store results of overlapping subproblems |
| 16 | [Graph Algorithms](16-Graph-Algorithms/README.md) | Shortest paths, ordering, connectivity and MST |

## How to study a pattern

1. Read the pattern README and understand the recognition signals.
2. Run `examples.py` and trace the pointers, window or stack by hand.
3. Complete `practice.py` without looking at the example.
4. Solve 3–5 related problems in the LeetCode repository.
5. For each problem, write one line: which signal told you to use this pattern?
6. Tick the pattern in [PROGRESS.md](../PROGRESS.md) only after the practice file and at least three problems.

## What a pattern README contains

- Definition
- Working principle
- When to use it
- How to recognise it
- Common variations
- Python implementation examples
- Time and space complexity
- Common mistakes
- Practice exercises
- Space for personal notes

## A warning about memorisation

Knowing the name of a pattern is not the same as knowing when it applies. If a problem does not match the signals, do not force the pattern. Brute force first, then look for the structure that allows an optimisation.

## Start here

[01 — Two Pointers →](01-Two-Pointers/README.md)
