# Divide and Conquer

[← Back to Algorithms](../README.md)

Divide and conquer splits a problem into smaller independent subproblems, solves them recursively, then combines the results. Merge sort and binary search are familiar examples.

## What you should learn

- The divide, conquer and combine structure
- Recurrence relations and the master theorem idea
- Maximum subarray by divide and conquer
- Fast exponentiation
- Quickselect for the k-th smallest element

## Key concepts

### The pattern

1. **Divide:** split the input into smaller parts.
2. **Conquer:** solve each part recursively.
3. **Combine:** merge the partial answers.

The base case is a part small enough to solve directly.

### Recurrences

Merge sort does two halves of size n/2 plus O(n) merging:

```
T(n) = 2T(n/2) + O(n) = O(n log n)
```

Binary search does one half plus O(1) work:

```
T(n) = T(n/2) + O(1) = O(log n)
```

The master theorem gives these results quickly, but for learning it is enough to recognise the shape.

### Maximum subarray

Split the array in half. The best subarray is either:

- entirely in the left half,
- entirely in the right half,
- crossing the middle.

The crossing case is found by expanding from the middle in both directions. Total O(n log n), compared with Kadane's O(n) DP solution.

### Fast exponentiation

```python
def power(base, exponent):
    if exponent == 0:
        return 1
    half = power(base, exponent // 2)
    if exponent % 2 == 0:
        return half * half
    return half * half * base
```

O(log n) multiplications instead of O(n).

### Quickselect

Partition like quicksort, but recurse only into the side containing the k-th element. Average O(n), worst O(n²). Useful for finding a median without fully sorting.

## Complexity

| Algorithm | Time | Space |
|-----------|------|-------|
| Merge sort | O(n log n) | O(n) |
| Binary search | O(log n) | O(1) iterative |
| Maximum subarray (divide and conquer) | O(n log n) | O(log n) |
| Fast power | O(log n) | O(log n) recursive |
| Quickselect (average) | O(n) | O(1) extra |

Divide and conquer helps when the subproblems are independent and combining is cheaper than solving the whole problem directly.

## Example

Open [`examples.py`](examples.py), trace it by hand, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Forgetting the base case, causing infinite recursion.
- Splitting into overlapping subproblems and solving the same work twice.
- Ignoring the cost of combining, which can dominate the recurrence.
- Assuming quickselect is always O(n); a bad pivot gives O(n²).
- Using recursion depth O(n) on a skewed split.

## Practice

- Implement merge sort from scratch and count comparisons.
- Find the k-th smallest element with quickselect.
- Compute `x^n` iteratively and recursively.
- Solve the maximum subarray problem with both divide and conquer and Kadane's algorithm.

## My notes

TODO: Summarise the algorithm in your own words. Include the key invariant, the complexity and one bug you fixed.

- [ ] I can implement the algorithm without notes.
- [ ] I can explain why it is correct.
- [ ] I can state and justify the complexity.
- [ ] I completed the practice tasks.

---

[← Algorithms](../README.md) · [Python Libraries →](../../05-Python-Libraries/README.md)
