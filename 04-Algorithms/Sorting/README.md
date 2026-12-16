# Sorting Algorithms

[← Back to Algorithms](../README.md)

Sorting arranges data in order. It is often a preprocessing step that makes binary search, two pointers or greedy choices possible. Different algorithms trade speed, memory and stability.

## What you should learn

- Bubble, selection and insertion sort
- Merge sort and quicksort
- Stability and in-place sorting
- Why Python's `sorted()` and `list.sort()` use Timsort
- How to compare sorting algorithms

## Key concepts

### Simple sorts

**Bubble sort** repeatedly swaps adjacent out-of-order elements. O(n²), mostly educational.

**Selection sort** finds the minimum of the remaining part and swaps it into place. O(n²), few swaps.

**Insertion sort** inserts each element into the sorted prefix. O(n²) worst case, but O(n) on nearly sorted data and fast for small arrays.

### Merge sort

Divide the list in half, sort each half, then merge the two sorted halves. Stable and O(n log n), but it needs O(n) extra space.

```python
def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
```

### Quicksort

Choose a pivot, partition smaller and larger elements, then sort each side. Average O(n log n), worst O(n²) when the pivot is consistently bad. In-place versions use O(log n) stack space.

### Stability

A stable sort keeps equal elements in their original relative order. This matters when sorting by multiple keys: sort by the secondary key first, then by the primary key.

Python's `sorted()` and `list.sort()` are stable and use Timsort, which is O(n log n) worst case and close to O(n) on partly sorted data. In real code, use the built-in sort.

### Which sort to learn

Learn all of them for understanding, but use `sorted()` in production unless you have a specific reason not to.

## Complexity

| Algorithm | Best | Average | Worst | Space | Stable |
|-----------|------|---------|-------|-------|--------|
| Bubble sort | O(n) | O(n²) | O(n²) | O(1) | Yes |
| Selection sort | O(n²) | O(n²) | O(n²) | O(1) | No |
| Insertion sort | O(n) | O(n²) | O(n²) | O(1) | Yes |
| Merge sort | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes |
| Quicksort | O(n log n) | O(n log n) | O(n²) | O(log n) | No |
| Timsort (`sorted`) | O(n) | O(n log n) | O(n log n) | O(n) | Yes |

Bubble sort is O(n) best case only with the early-exit optimisation on already sorted data.

## Example

Open [`examples.py`](examples.py), trace it by hand, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Assuming quicksort is always O(n log n); a bad pivot leads to O(n²).
- Forgetting that merge sort needs O(n) extra space.
- Claiming a sort is stable without checking the merge or swap logic.
- Sorting a list of tuples without a key and being surprised by tuple ordering.
- Writing a custom sort in production instead of using Timsort.

## Practice

- Implement an in-place quicksort with a partition function.
- Sort a list of tuples by the second element, then the first.
- Count inversions in an array using a merge-sort variation.
- Compare the runtime of insertion sort and `sorted()` on 5,000 random numbers.

## My notes

TODO: Summarise the algorithm in your own words. Include the key invariant, the complexity and one bug you fixed.

- [ ] I can implement the algorithm without notes.
- [ ] I can explain why it is correct.
- [ ] I can state and justify the complexity.
- [ ] I completed the practice tasks.

---

[← Algorithms](../README.md) · [Python Libraries →](../../05-Python-Libraries/README.md)
