# 06 — Queues

[← Back to DSA Fundamentals](../README.md)

A queue is a first-in, first-out structure. Items join at the back and leave from the front, like a line at a ticket counter.

## What you should learn

- Enqueue, dequeue, front and isEmpty
- Why `list.pop(0)` is the wrong implementation
- Using `collections.deque`
- Circular queues and their purpose
- Applications: BFS, scheduling, buffers

## Key concepts

### FIFO

```python
from collections import deque

queue = deque()
queue.append("a")       # enqueue at the back
queue.append("b")
print(queue[0])         # front: a
print(queue.popleft())  # dequeue: a
```

`deque` supports O(1) appends and pops at both ends.

### Why not a list?

```python
queue = []
queue.append("a")
queue.pop(0)   # O(n): every remaining element shifts left
```

Removing the first element of a list is O(n). For a queue with thousands of items, that becomes the bottleneck.

### Interface

- `enqueue(value)` — add at the back
- `dequeue()` — remove and return the front
- `front()` / `peek()` — look at the front
- `is_empty()`
- `size()`

### Circular queue

A fixed-size array can implement a queue with two indices, `front` and `back`, that wrap around. When an index reaches the end, it goes back to zero. This avoids shifting elements and is common in embedded systems and operating-system buffers.

### Applications

- Breadth-first search
- Task and printer scheduling
- Message queues
- Rate limiting
- Buffering data between a producer and a consumer

### Variants

- **Deque:** insert and remove at both ends.
- **Priority queue:** the highest-priority item leaves first; usually implemented with a heap.

## Complexity

| Operation | `deque` | Python list |
|-----------|---------|-------------|
| Enqueue at back | O(1) | O(1) amortised |
| Dequeue from front | O(1) | O(n) |
| Peek front | O(1) | O(1) |
| Search | O(n) | O(n) |
| Space | O(n) | O(n) |

Use `collections.deque` whenever the queue can grow large.

## Example

Open [`examples.py`](examples.py), run it, then change the tests:

```bash
python3 examples.py
```

## Common mistakes

- Using `list.pop(0)` as a dequeue operation.
- Confusing the front and the back of the queue.
- Dequeuing without checking whether the queue is empty.
- Using a queue when a stack is the correct order.

## Practice

- Simulate a printer queue with arrival times.
- Implement a circular queue of fixed capacity.
- Use a queue to generate the first n numbers in a sequence.
- Compare the runtime of 10,000 `pop(0)` calls and 10,000 `popleft()` calls.

## My notes

TODO: Summarise this topic in your own words. Include the operations you implemented, their complexity, and one problem where the structure was the right choice.

- [ ] I can implement the core operations without notes.
- [ ] I can state the complexity of each operation.
- [ ] I completed the practice tasks.
- [ ] I can explain when to use Python's built-in alternative instead.

---

[← Stacks](../05-Stacks/README.md) · [Hash Tables →](../07-Hash-Tables/README.md)
