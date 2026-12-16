# 06 — Binary Search

[← Back to Patterns](../README.md)

Halve a sorted or monotonic search space until the answer is found or the range is empty.

## Definition

Binary search repeatedly divides a search space in half. It works when the data is sorted or when a predicate is monotonic: once it becomes true, it stays true (or once false, stays false). Each step discards half of the remaining candidates.

## Working principle

1. Define the inclusive or half-open range `[low, high)`.
2. Compute the middle index.
3. Compare the middle value with the target or evaluate the predicate.
4. Move `low` or `high` to discard the impossible half.
5. Stop when the range is empty; return the answer or insertion point.

## When to use it

- The input array is sorted and you need a value or boundary.
- You need the first or last position satisfying a condition.
- The answer space is monotonic, such as the minimum speed that works.
- A linear scan is too slow and O(log n) is required.
- You need to search a rotated sorted array.

## How to recognize the pattern

- The words `sorted`, `O(log n)` or `search` appear.
- You need a boundary: first true, last false, first occurrence.
- The problem asks to minimise a maximum or maximise a minimum.
- A yes/no check becomes monotonic as a parameter increases.
- The input is a sorted matrix or a range of possible answers.

## Common variations

- **Exact search:** return the index or -1.
- **Lower bound:** first index with value >= target.
- **Upper bound:** first index with value > target.
- **Rotated array:** determine which half is sorted, then decide where the target can be.
- **Binary search on the answer:** search a numeric range using a feasibility check.

## Python implementation example

```python
def binary_search(numbers, target):
    low, high = 0, len(numbers) - 1
    while low <= high:
        mid = (low + high) // 2
        if numbers[mid] == target:
            return mid
        if numbers[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
```

The complete runnable version, with several examples and assertions, is in [`examples.py`](examples.py). Run it with:

```bash
python3 examples.py
```

## Time and space complexity

**O(log n)** time because the range halves each iteration. **O(1)** extra space for the iterative version; the recursive version uses O(log n) stack space. Binary search on an answer range of size R takes O(log R) checks, each costing the predicate's runtime.

## Common mistakes

- Using binary search on unsorted data.
- Mixing inclusive and half-open bounds, causing an infinite loop or a missed element.
- Updating `low = mid` instead of `low = mid + 1`, which can loop forever.
- Returning the first found match when the problem asks for the first or last occurrence.
- Applying binary search when the predicate is not monotonic.

## Practice exercises

Solve these in the separate [LeetCode repository](https://github.com/rushabhbramhade/LeetCode), not here. Write one line of notes for each: which signal pointed to this pattern?

- Binary Search
- Search Insert Position
- First Bad Version
- Find First and Last Position of Element in Sorted Array
- Search in Rotated Sorted Array
- Find Minimum in Rotated Sorted Array
- Koko Eating Bananas
- Median of Two Sorted Arrays

Then complete [`practice.py`](practice.py) without looking at `examples.py`.

## My notes

TODO: Write your own explanation. Include the problem that made the pattern click and the mistake you made first.

- [ ] I can explain the pattern without notes.
- [ ] I completed `practice.py`.
- [ ] I solved at least three practice problems.
- [ ] I can state the time and space complexity.

---

[← Hashing](../05-Hashing/README.md) · [Stack Patterns →](../07-Stack-Patterns/README.md)
