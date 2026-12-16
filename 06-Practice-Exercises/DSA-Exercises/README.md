# DSA Exercises

[← Back to Practice Exercises](../README.md)

Implement each structure or algorithm yourself before comparing with the notes in [02-DSA-Fundamentals](../../02-DSA-Fundamentals/README.md) or [04-Algorithms](../../04-Algorithms/README.md). Add tests for the edge cases listed with each exercise.

## Data structure implementations

### 1. Dynamic array

Implement a small `DynamicArray` with `append`, `get`, `set`, `pop` and automatic resizing. Explain why append is amortised O(1).

**Test:** empty array, one element, growth past the initial capacity.

### 2. Linked list

Implement a singly linked list with `prepend`, `append`, `delete`, `find` and `reverse`. Add `__len__` and `to_list`.

**Test:** deleting the head, deleting a missing value, reversing an empty list.

### 3. Stack and balanced brackets

Implement a stack class and use it to check balanced `()[]{}` brackets. Then evaluate a postfix expression such as `3 4 + 2 *`.

**Test:** empty string, unmatched closing bracket, nested brackets.

### 4. Queue and circular queue

Implement a queue with `collections.deque`. Then implement a fixed-capacity circular queue with a list and two indices.

**Test:** enqueue into a full queue, dequeue from an empty queue, wraparound.

### 5. Hash map from scratch

Implement a hash map with separate chaining. Support `put`, `get`, `remove` and `__len__`. Explain the average and worst-case complexity.

**Test:** updating an existing key, removing a missing key, many keys in one bucket.

### 6. Binary search tree

Implement insert, search, inorder traversal and minimum. Then add deletion for the three cases: leaf, one child, two children.

**Test:** empty tree, duplicate insert, deleting the root.

### 7. Min-heap and top-k

Implement a min-heap with `push`, `pop` and `peek`. Use it to find the k largest values in a list. Compare with `heapq`.

**Test:** k larger than the list, k = 0, duplicate values.

### 8. Graph traversal

Build an undirected graph with an adjacency list. Implement BFS and DFS, and count connected components.

**Test:** a single vertex, a disconnected graph, a cycle.

## Algorithms

### 9. Binary search variants

Implement exact search, lower bound and upper bound. Then solve "search insert position" and "first and last occurrence".

**Test:** empty list, target smaller than all, target larger than all, duplicates.

### 10. Sorting

Implement bubble, selection, insertion, merge and quick sort. Test each on an empty list, one item, duplicates and already sorted data. Compare runtimes on 1,000 random numbers.

**Test:** input is not modified unless the function says it is in place.

### 11. Hashing problems

Solve two-sum, valid anagram, group anagrams and longest consecutive sequence. For each, write one sentence explaining what the hash map stores.

**Test:** duplicate values, negative numbers, empty input.

### 12. Recursion and backtracking

Implement factorial, Fibonacci with memoisation, subsets and permutations. Explain the recursion tree for `subsets([1, 2, 3])`.

**Test:** empty list, one element, duplicates if the problem allows them.

### 13. Dynamic programming

Solve climbing stairs, coin change, house robber and longest increasing subsequence. For each, write the state definition and the recurrence before coding.

**Test:** amount 0, unreachable amount, all equal values.

### 14. Dijkstra

Implement Dijkstra with an adjacency list and a min-heap. Then reconstruct the shortest path using a parent map.

**Test:** unreachable vertex, a direct edge versus a cheaper two-edge path, a single vertex.

## Review questions

- What is the time and space complexity of each operation?
- Which built-in Python structure would you use in real code instead?
- Which edge case broke your first implementation?
