# 13 — Heap and Top K

[← Back to Patterns](../README.md)

Keep only the k best items in a heap so each new item costs O(log k) instead of sorting everything.

## Definition

A heap is a complete binary tree with the heap property: the root is the smallest (min-heap) or largest (max-heap) value. For top-k problems, keep a heap of size k. Each new element is compared with the heap root, and the root is removed when the heap grows too large.

## Working principle

1. Choose a min-heap or max-heap based on what you need to discard.
2. For the k largest, keep a min-heap of size k; the smallest of the current best is at the root.
3. For the k smallest, keep a max-heap of size k, often by negating values.
4. Push each item and pop when the heap exceeds k.
5. Return the heap contents in the required order.

## When to use it

- You need the k-th largest or smallest element.
- You need the k most frequent or k closest items.
- You need to merge k sorted sequences.
- You need a running median or a stream of priorities.
- Sorting the whole input is unnecessary or too expensive.

## How to recognize the pattern

- The words `k largest`, `k smallest`, `kth`, `top k` or `closest` appear.
- The input is a stream and the answer must be maintained online.
- A priority queue is mentioned.
- You need repeated access to the current minimum or maximum.
- The number of items is large but k is small.

## Common variations

- **Size-k min-heap:** keeps the k largest values.
- **Size-k max-heap:** keeps the k smallest values, often with negation.
- **Two heaps:** one max-heap for the lower half and one min-heap for the upper half; used for the running median.
- **Heap of tuples:** combine a priority with the item to break ties.
- **Bucket sort:** an O(n) alternative when frequencies are bounded.

## Python implementation example

```python
def kth_largest(numbers, k):
    heap = []
    for number in numbers:
        heapq.heappush(heap, number)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]
```

The complete runnable version, with several examples and assertions, is in [`examples.py`](examples.py). Run it with:

```bash
python3 examples.py
```

## Time and space complexity

Top-k with a heap of size k is **O(n log k)** time and **O(k)** space. Building a heap from n items with `heapify` is O(n). Popping all n items is O(n log n). Sorting the full input costs O(n log n) and uses O(n) space.

## Common mistakes

- Building a heap of size n when only k items are needed.
- Forgetting that Python's `heapq` is a min-heap.
- Negating values for a max-heap and forgetting to negate them back.
- Comparing tuples incorrectly when priorities tie.
- Using a heap when a single sort is simpler and equally fast.

## Practice exercises

Solve these in the separate [LeetCode repository](https://github.com/rushabhbramhade/LeetCode), not here. Write one line of notes for each: which signal pointed to this pattern?

- Kth Largest Element in an Array
- Top K Frequent Elements
- K Closest Points to Origin
- Merge k Sorted Lists
- Find Median from Data Stream
- Task Scheduler
- Last Stone Weight
- Reorganize String

Then complete [`practice.py`](practice.py) without looking at `examples.py`.

## My notes

TODO: Write your own explanation. Include the problem that made the pattern click and the mistake you made first.

- [ ] I can explain the pattern without notes.
- [ ] I completed `practice.py`.
- [ ] I solved at least three practice problems.
- [ ] I can state the time and space complexity.

---

[← BFS and DFS](../12-BFS-and-DFS/README.md) · [Greedy Algorithms →](../14-Greedy/README.md)
