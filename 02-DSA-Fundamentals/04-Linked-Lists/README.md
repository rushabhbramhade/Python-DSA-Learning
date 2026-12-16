# 04 — Linked Lists

[← Back to DSA Fundamentals](../README.md)

A linked list stores each value in a node that also points to the next node. Insertion and deletion can be cheap, but reaching the k-th element requires walking from the head.

## What you should learn

- Nodes, heads and references
- Traversal, insertion and deletion
- Singly versus doubly linked lists
- How a linked list compares with an array
- Cycle detection with fast and slow pointers

## Key concepts

### A node

```python
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
```

A list is a chain of nodes. The `head` is the first node; the last node points to `None`.

### Traversal

```python
current = head
while current is not None:
    print(current.value)
    current = current.next
```

Never lose the head reference unless you store it somewhere else.

### Insert at the head

```python
new_node = Node(value)
new_node.next = head
head = new_node
```

This is O(1) because no elements shift.

### Delete a node

To delete a node, find its predecessor and skip it:

```python
previous.next = current.next
```

If the node is the head, update `head` instead.

### Array versus linked list

| Operation | Array | Linked list |
|-----------|-------|-------------|
| Access by index | O(1) | O(n) |
| Insert/delete at head | O(n) | O(1) |
| Insert/delete after a known node | O(n) | O(1) |
| Search | O(n) | O(n) |
| Memory | Compact | Extra pointer per node |

### Variants

- **Doubly linked list:** each node points to the next and previous node. Deletion is easier, but each node stores an extra reference.
- **Circular linked list:** the last node points back to the head.

Python's `collections.deque` is implemented with a doubly linked list of blocks, which is why appends and pops at both ends are O(1).

## Complexity

| Operation | Time | Notes |
|-----------|------|-------|
| Access k-th element | O(k) | Walk from the head |
| Search | O(n) | No random access |
| Insert at head | O(1) | Update two references |
| Insert after a known node | O(1) | No shifting |
| Delete a known node | O(1) | Need the predecessor in a singly linked list |
| Traverse | O(n) | Visits each node |
| Space | O(n) | One node and one reference per element |

Insertion is only O(1) when the position is already known. Finding that position can cost O(n).

## Example

Open [`examples.py`](examples.py), run it, then change the tests:

```bash
python3 examples.py
```

## Common mistakes

- Losing the head reference while traversing.
- Forgetting to update `head` when deleting the first node.
- Using a linked list when an array would be faster and simpler.
- Forgetting that finding a position is O(n), so insertion there is O(n) overall.

## Practice

- Reverse a linked list iteratively.
- Find the middle node with fast and slow pointers.
- Detect a cycle with Floyd's algorithm.
- Merge two sorted linked lists.

## My notes

TODO: Summarise this topic in your own words. Include the operations you implemented, their complexity, and one problem where the structure was the right choice.

- [ ] I can implement the core operations without notes.
- [ ] I can state the complexity of each operation.
- [ ] I completed the practice tasks.
- [ ] I can explain when to use Python's built-in alternative instead.

---

[← Strings](../03-Strings/README.md) · [Stacks →](../05-Stacks/README.md)
