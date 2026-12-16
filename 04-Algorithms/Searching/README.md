# Searching Algorithms

[← Back to Algorithms](../README.md)

Searching answers one question: where is this value, or where should it be? The choice between linear and binary search depends on whether the data is sorted and how many searches will be performed.

## What you should learn

- Linear search and when it is the only option
- Binary search on a sorted array
- Lower bound and upper bound
- Binary search on a monotonic answer space
- How to test search code on boundaries

## Key concepts

### Linear search

Check each element until the target is found.

```python
def linear_search(items, target):
    for index, item in enumerate(items):
        if item == target:
            return index
    return -1
```

Time is O(n) and it works on unsorted data. It is the right choice for a single search on a small or unsorted collection.

### Binary search

Requires sorted data. Compare the middle element and discard half of the remaining range.

```python
def binary_search(items, target):
    low, high = 0, len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
```

Time is O(log n). Sorting first costs O(n log n), which only pays off when there are many searches.

### Bounds

- **Lower bound:** first index with value >= target.
- **Upper bound:** first index with value > target.

These are used for insertion positions, first/last occurrence and counting values in a range.

### Binary search on the answer

When the answer is a number in a range and a predicate is monotonic, search the range instead of an array:

```python
def first_true(low, high, predicate):
    while low < high:
        mid = (low + high) // 2
        if predicate(mid):
            high = mid
        else:
            low = mid + 1
    return low
```

Example: the minimum ship capacity that finishes in a given number of days.

### Testing

Always test:

- empty input,
- one element,
- target smaller than everything,
- target larger than everything,
- duplicates,
- the first and last positions.

## Complexity

| Algorithm | Time | Space | Requires sorted data |
|-----------|------|-------|----------------------|
| Linear search | O(n) | O(1) | No |
| Binary search | O(log n) | O(1) | Yes |
| Sort + binary search | O(n log n) once | O(1) | Yes |
| Binary search on answer | O(log R · cost of check) | O(1) | Monotonic predicate |

For k searches on the same data, sorting once and using binary search costs O(n log n + k log n), which beats O(kn) when k is large.

## Example

Open [`examples.py`](examples.py), trace it by hand, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Using binary search on unsorted data.
- Mixing inclusive and half-open ranges.
- Forgetting `low = mid + 1`, causing an infinite loop.
- Testing only values that exist; test missing values and boundaries too.
- Assuming binary search is faster when the data must be sorted for every query.

## Practice

- Implement upper bound and count occurrences in a sorted list.
- Find the first and last position of a target.
- Find the minimum capacity to ship packages within d days.
- Search a rotated sorted array.

## My notes

TODO: Summarise the algorithm in your own words. Include the key invariant, the complexity and one bug you fixed.

- [ ] I can implement the algorithm without notes.
- [ ] I can explain why it is correct.
- [ ] I can state and justify the complexity.
- [ ] I completed the practice tasks.

---

[← Algorithms](../README.md) · [Python Libraries →](../../05-Python-Libraries/README.md)
