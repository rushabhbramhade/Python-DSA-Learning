# 02 — DSA Fundamentals

[← Back to repository README](../README.md) · [Roadmap](../ROADMAP.md) · [Progress](../PROGRESS.md)

Data structures decide how data is stored; algorithms decide how it is processed. This section covers the core structures, their operations, and the cost of each operation.

The rule for every topic: **implement it once from scratch, then use the built-in version when appropriate.** Writing a linked list teaches pointers; using `list` in real code is usually the right choice.

## Topics

| # | Topic | Main idea |
|---|-------|-----------|
| 01 | [Complexity Analysis](01-Complexity-Analysis/README.md) | Measure how time and memory grow with input size |
| 02 | [Arrays](02-Arrays/README.md) | Contiguous storage with O(1) indexing |
| 03 | [Strings](03-Strings/README.md) | Immutable sequences of characters |
| 04 | [Linked Lists](04-Linked-Lists/README.md) | Nodes connected by references |
| 05 | [Stacks](05-Stacks/README.md) | Last in, first out |
| 06 | [Queues](06-Queues/README.md) | First in, first out |
| 07 | [Hash Tables](07-Hash-Tables/README.md) | Key-value lookup in average O(1) |
| 08 | [Recursion](08-Recursion/README.md) | Solve a problem using smaller copies of itself |
| 09 | [Trees](09-Trees/README.md) | Hierarchical data with a root and leaves |
| 10 | [Binary Search Trees](10-Binary-Search-Trees/README.md) | Ordered trees with fast search |
| 11 | [Heaps](11-Heaps/README.md) | Priority queues with O(log n) updates |
| 12 | [Graphs](12-Graphs/README.md) | Vertices connected by edges |
| 13 | [Advanced Data Structures](13-Advanced-Data-Structures/README.md) | Trie, union-find, segment tree |

## How to study a data structure

1. Define the operations it must support.
2. Implement a minimal version with tests.
3. Write the time and space complexity of every operation.
4. Compare it with Python's built-in alternative.
5. Solve two or three problems that use it.
6. Write down when you would choose it and when you would not.

## Suggested order

Follow the numbers. Complexity comes first, then arrays and strings, then linked structures, then hash tables and recursion, then trees and graphs. Heaps can be studied after trees.

## What "done" looks like

- You can implement a linked list, stack, queue, hash map, BST, heap and graph without copying.
- You can state the complexity of each operation from memory.
- You can explain why `list.pop(0)` is slower than `deque.popleft()`.
- You can choose a structure for a problem and defend the choice.

## Next section

[03 — Problem-Solving Patterns →](../03-DSA-Problem-Solving-Patterns/README.md)
