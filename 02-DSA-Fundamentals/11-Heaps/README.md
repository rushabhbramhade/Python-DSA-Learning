# 11 — Heaps

[← Back to DSA Fundamentals](../README.md)

A heap is a complete binary tree where every parent is smaller (min-heap) or larger (max-heap) than its children. It powers priority queues and efficient top-k queries.

## What you should learn

- Heap property and the array representation
- Push and pop in O(log n)
- Using Python's `heapq`
- Building a heap in O(n)
- Top-k and priority queue applications

## Key concepts

### The heap property

In a **min-heap**, every parent is less than or equal to its children, so the minimum is at the root. A **max-heap** is the opposite.

A heap is not sorted. It only guarantees the root is the extreme value.

### Array representation

A heap is stored in a list:

- parent of index `i`: `(i - 1) // 2`
- left child of `i`: `2 * i + 1`
- right child of `i`: `2 * i + 2`

No pointers are needed.

### Python heapq

`heapq` implements a **min-heap** on a normal list.

```python
import heapq

heap = []
heapq.heappush(heap, 5)
heapq.heappush(heap, 2)
heapq.heappush(heap, 8)
print(heap[0])          # 2
print(heapq.heappop(heap))  # 2
```

`heapify(items)` turns a list into a heap in O(n). `heappush` and `heappop` are O(log n).

### Max-heap in Python

Negate the values:

```python
max_heap = []
heapq.heappush(max_heap, -5)
heapq.heappush(max_heap, -2)
print(-heapq.heappop(max_heap))   # 5
```

Or store tuples and reverse the comparison.

### Top-k pattern

To keep the k largest values, maintain a min-heap of size k. When the heap exceeds k, pop the smallest. The heap keeps the k largest seen so far.

### Applications

- Priority queues
- Scheduling
- Dijkstra's algorithm
- Finding the k-th largest or smallest element
- Merging k sorted lists
- Running median (two heaps)

## Complexity

| Operation | Time |
|-----------|------|
| Peek minimum | O(1) |
| Push | O(log n) |
| Pop | O(log n) |
| Build heap with `heapify` | O(n) |
| Search for an arbitrary value | O(n) |
| Space | O(n) |

Building a heap by pushing n items costs O(n log n); `heapify` does it in O(n) by sifting down from the middle.

## Example

Open [`examples.py`](examples.py), run it, then change the tests:

```bash
python3 examples.py
```

## Common mistakes

- Assuming `heapq` is a max-heap; it is a min-heap.
- Sorting the whole list when only the top k values are needed.
- Using `heap[0]` on an empty heap.
- Expecting a heap to be fully sorted; only the root is guaranteed.

## Practice

- Find the k-th largest element in a list.
- Merge k sorted lists.
- Implement a task scheduler with priorities.
- Maintain the running median of a stream using two heaps.

## My notes

TODO: Summarise this topic in your own words. Include the operations you implemented, their complexity, and one problem where the structure was the right choice.

- [ ] I can implement the core operations without notes.
- [ ] I can state the complexity of each operation.
- [ ] I completed the practice tasks.
- [ ] I can explain when to use Python's built-in alternative instead.

---

[← Binary Search Trees](../10-Binary-Search-Trees/README.md) · [Graphs →](../12-Graphs/README.md)
