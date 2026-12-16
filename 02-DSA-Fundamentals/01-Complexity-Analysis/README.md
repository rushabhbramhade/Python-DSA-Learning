# 01 — Complexity Analysis

[← Back to DSA Fundamentals](../README.md)

Complexity analysis describes how the running time or memory of an algorithm grows as the input grows. It lets us compare algorithms without depending on a particular computer.

## What you should learn

- Big O, Big Omega and Big Theta
- Common growth rates and their order
- How to analyse loops and nested loops
- Time complexity versus space complexity
- Best, average and worst case

## Key concepts

### Counting operations

The exact number of operations depends on the machine. Complexity analysis ignores constants and keeps the growth rate. If an algorithm does `3n + 10` operations, we call it **O(n)**.

### Big O

Big O is an upper bound on growth. It answers: "As `n` becomes large, what dominates?"

| Complexity | Name | Example |
|------------|------|---------|
| O(1) | Constant | Array index, dictionary lookup |
| O(log n) | Logarithmic | Binary search, balanced tree search |
| O(n) | Linear | One pass over a list |
| O(n log n) | Linearithmic | Merge sort, efficient comparison sorts |
| O(n²) | Quadratic | Nested loops over the same input |
| O(2ⁿ) | Exponential | Naive recursive subsets |
| O(n!) | Factorial | Generating every permutation |

Order from fastest to slowest: `O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2ⁿ) < O(n!)`.

### Analysing loops

```python
def first_item(items):
    return items[0]              # O(1)

def sum_items(items):
    total = 0
    for item in items:           # runs n times
        total += item
    return total                 # O(n)

def print_pairs(items):
    for a in items:              # n times
        for b in items:          # n times for each a
            print(a, b)          # O(n²)
```

Two loops one after another are `O(n + n) = O(n)`. Nested loops usually multiply.

### Halving the input

```python
def count_halvings(n):
    steps = 0
    while n > 1:
        n = n // 2
        steps += 1
    return steps                 # O(log n)
```

Binary search and balanced trees have this shape.

### Space complexity

Space complexity counts extra memory beyond the input.

```python
def make_copy(items):
    return items.copy()          # O(n) extra space

def sum_items(items):
    total = 0
    for item in items:
        total += item
    return total                 # O(1) extra space
```

Recursion uses stack space proportional to the recursion depth.

### Best, average and worst case

Linear search finds the target at the first position in the best case, but the worst case is still O(n). Big O usually describes the worst case unless stated otherwise.

### Amortised analysis

A Python list append is usually O(1). Occasionally the list must resize and copy, which is O(n), but that cost is spread over many appends, so the amortised cost is O(1).

## Complexity

| Notation | Meaning |
|----------|---------|
| O(f(n)) | Upper bound; the algorithm grows no faster than f(n) |
| Ω(f(n)) | Lower bound; the algorithm grows at least as fast as f(n) |
| Θ(f(n)) | Tight bound; grows exactly on the order of f(n) |

In practice, "what is the Big O?" means "what is the tight upper bound?".

## Example

Open [`examples.py`](examples.py), run it, then change the tests:

```bash
python3 examples.py
```

## Common mistakes

- Keeping constants: `O(2n)` should be written `O(n)`.
- Looking only at the number of lines instead of how many times loops run.
- Forgetting that slicing and copying cost O(n) space.
- Assuming recursion is free; the call stack uses memory.

## Practice

- Find the time complexity of three short code snippets.
- Write one O(n) and one O(n²) function that solve the same problem.
- Explain why binary search is O(log n).
- Measure a doubling experiment with `time.perf_counter()` and compare with your analysis.

## My notes

TODO: Summarise this topic in your own words. Include the operations you implemented, their complexity, and one problem where the structure was the right choice.

- [ ] I can implement the core operations without notes.
- [ ] I can state the complexity of each operation.
- [ ] I completed the practice tasks.
- [ ] I can explain when to use Python's built-in alternative instead.

---

[← DSA Fundamentals](../README.md) · [Arrays →](../02-Arrays/README.md)
