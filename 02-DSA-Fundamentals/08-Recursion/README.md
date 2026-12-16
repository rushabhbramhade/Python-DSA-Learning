# 08 — Recursion

[← Back to DSA Fundamentals](../README.md)

Recursion solves a problem by reducing it to a smaller instance of the same problem. Every recursive function needs a base case and a recursive case that moves toward it.

## What you should learn

- Base case and recursive case
- The call stack
- Recursion trees and branching
- Memoisation
- When iteration is simpler

## Key concepts

### The shape

```python
def factorial(n):
    if n <= 1:          # base case
        return 1
    return n * factorial(n - 1)   # recursive case
```

Without a base case, the recursion never stops and the call stack overflows.

### The call stack

`factorial(3)` becomes:

```
factorial(3) = 3 * factorial(2)
             = 3 * 2 * factorial(1)
             = 3 * 2 * 1
             = 6
```

Each call waits for the next one. The stack uses O(depth) memory.

### Recursion on lists and trees

```python
def total(items):
    if not items:
        return 0
    return items[0] + total(items[1:])
```

This works but `items[1:]` copies the list and makes the space complexity worse. Prefer an index parameter for large inputs. Trees are naturally recursive because each child is a smaller tree.

### Branching recursion

```python
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)
```

This recomputes the same values many times and takes O(2ⁿ) time. Memoisation stores results and reduces it to O(n).

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)
```

### Recursion versus iteration

Recursion is clearer for trees, divide-and-conquer and backtracking. Iteration is usually clearer and cheaper for simple loops. Python does not optimise tail calls, so deep recursion is a real limit.

### Checklist for a recursive solution

1. What is the smallest input, and what should it return?
2. How does the answer for `n` depend on a smaller input?
3. Does every call get closer to the base case?
4. How deep can the recursion go?

## Complexity

| Function | Time | Space | Notes |
|----------|------|-------|-------|
| Factorial | O(n) | O(n) | Call stack depth n |
| Naive Fibonacci | O(2ⁿ) | O(n) | Exponential branching |
| Memoised Fibonacci | O(n) | O(n) | Each state computed once |
| List sum with slicing | O(n²) | O(n) | Slices copy data |
| Tree traversal | O(n) | O(h) | h is the tree height |

Space complexity for recursion includes the call stack, even when no extra data structure is created.

## Example

Open [`examples.py`](examples.py), run it, then change the tests:

```bash
python3 examples.py
```

## Common mistakes

- Missing or unreachable base case.
- Forgetting to change the argument so it moves toward the base case.
- Using recursion for a simple loop where iteration is clearer.
- Ignoring the cost of slicing or the depth of the call stack.

## Practice

- Compute the sum of digits of a number recursively.
- Print all subsets of a small list.
- Write a recursive binary search.
- Compare naive and memoised Fibonacci timings for n = 30.

## My notes

TODO: Summarise this topic in your own words. Include the operations you implemented, their complexity, and one problem where the structure was the right choice.

- [ ] I can implement the core operations without notes.
- [ ] I can state the complexity of each operation.
- [ ] I completed the practice tasks.
- [ ] I can explain when to use Python's built-in alternative instead.

---

[← Hash Tables](../07-Hash-Tables/README.md) · [Trees →](../09-Trees/README.md)
