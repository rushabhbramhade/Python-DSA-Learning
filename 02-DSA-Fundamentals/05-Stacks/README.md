# 05 — Stacks

[← Back to DSA Fundamentals](../README.md)

A stack is a last-in, first-out structure. The most recently added item is the first one removed, like a stack of plates.

## What you should learn

- Push, pop, peek and isEmpty
- Implementing a stack with a list
- Applications: matching brackets, undo, expression evaluation
- The call stack and recursion
- Stack overflow

## Key concepts

### LIFO

```python
stack = []
stack.append(1)   # push
stack.append(2)
print(stack[-1])  # peek: 2
print(stack.pop())  # pop: 2
```

`append()` and `pop()` at the end of a Python list are O(1) amortised. Do not use `pop(0)`; that is a queue operation and costs O(n).

### Interface

A stack usually exposes:

- `push(value)`
- `pop()` — remove and return the top
- `peek()` — return the top without removing
- `is_empty()`
- `size()`

Popping an empty stack should raise a clear error or return a sentinel, never crash silently.

### Matching brackets

```python
pairs = {")": "(", "]": "[", "}": "{"}
for ch in text:
    if ch in "([{":
        stack.append(ch)
    elif ch in pairs:
        if not stack or stack.pop() != pairs[ch]:
            return False
return not stack
```

This is the classic stack problem.

### Applications

- Undo history in editors
- Browser back button
- Evaluating postfix expressions
- Depth-first search
- Function calls in the interpreter

### The call stack

Each function call adds a frame to the call stack. Deep recursion can exhaust it and raise `RecursionError`. Python's default limit is around 1000 frames.

## Complexity

| Operation | Time | Notes |
|-----------|------|-------|
| Push | O(1) amortised | Append to the end |
| Pop | O(1) | Remove from the end |
| Peek | O(1) | Index the last item |
| Search | O(n) | No ordering guarantee |
| Space | O(n) | One reference per element |

A stack does not support fast lookup by value. If that is needed, combine it with a dictionary or use a different structure.

## Example

Open [`examples.py`](examples.py), run it, then change the tests:

```bash
python3 examples.py
```

## Common mistakes

- Popping from an empty stack without checking.
- Using `pop(0)` and turning an O(1) operation into O(n).
- Forgetting to check that the stack is empty at the end of a bracket check.
- Confusing a stack with a queue.

## Practice

- Implement a min-stack that returns the minimum in O(1).
- Evaluate a postfix expression.
- Reverse a string using a stack.
- Check whether a sequence of push and pop operations is valid.

## My notes

TODO: Summarise this topic in your own words. Include the operations you implemented, their complexity, and one problem where the structure was the right choice.

- [ ] I can implement the core operations without notes.
- [ ] I can state the complexity of each operation.
- [ ] I completed the practice tasks.
- [ ] I can explain when to use Python's built-in alternative instead.

---

[← Linked Lists](../04-Linked-Lists/README.md) · [Queues →](../06-Queues/README.md)
