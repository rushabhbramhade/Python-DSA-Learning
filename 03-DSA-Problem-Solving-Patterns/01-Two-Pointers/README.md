# 01 — Two Pointers

[← Back to Patterns](../README.md)

Two indices move through a sequence according to a rule, turning many pairwise checks into a single pass.

## Definition

The two-pointers technique uses two indices that move through a sequence, usually from opposite ends or in the same direction at different speeds. Instead of checking every pair with nested loops, the pointers use the structure of the data (often sorted order) to discard impossible candidates.

## Working principle

1. Decide where the pointers start: both ends, or both at the beginning.
2. Compare the values at the pointers and make a decision.
3. Move one or both pointers in a direction that cannot skip a valid answer.
4. Stop when the pointers meet, cross, or reach the end.

## When to use it

- The input is sorted, or sorting it does not break the problem.
- You need a pair, triplet or subarray that satisfies a condition.
- You need to compare characters from both ends, such as a palindrome.
- You need to partition or remove elements in place with O(1) extra space.
- You are merging two sorted sequences.

## How to recognize the pattern

- The words `sorted`, `pair`, `triplet` or `palindrome` appear.
- A brute-force solution checks every pair in O(n²).
- The problem asks for O(1) extra space or in-place modification.
- Removing or moving elements while preserving relative order is required.
- The answer depends on values near the two ends of a sorted range.

## Common variations

- **Opposite ends:** left starts at 0, right at the last index. Used for pair sums, palindromes and reversing.
- **Same direction:** a read pointer scans while a write pointer builds the result. Used for removing duplicates and moving zeroes.
- **Two sequences:** one pointer per array, used to merge sorted arrays or find an intersection.
- **Three pointers:** used by 3Sum and the Dutch national flag partition.
- **Fast and slow:** a special case where the pointers move at different speeds; covered separately.

## Python implementation example

```python
def two_sum_sorted(numbers, target):
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return [left, right]
        if total < target:
            left += 1
        else:
            right -= 1
    return []
```

The complete runnable version, with several examples and assertions, is in [`examples.py`](examples.py). Run it with:

```bash
python3 examples.py
```

## Time and space complexity

After sorting, the pointer pass is **O(n)** time because each index is visited a constant number of times. Sorting costs O(n log n), so the total is O(n log n) when sorting is required. Extra space is **O(1)** for the pointers, not counting the output or the sort implementation.

## Common mistakes

- Using opposite-end pointers on unsorted data for a pair-sum problem.
- Moving both pointers at once and skipping a valid pair.
- Off-by-one errors: choose `left < right` or `left <= right` deliberately.
- Forgetting to skip duplicate values in 3Sum, producing duplicate triplets.
- Using the same-direction pattern but overwriting values before reading them.

## Practice exercises

Solve these in the separate [LeetCode repository](https://github.com/rushabhbramhade/LeetCode), not here. Write one line of notes for each: which signal pointed to this pattern?

- Valid Palindrome
- Two Sum II — Input Array Is Sorted
- 3Sum
- Container With Most Water
- Move Zeroes
- Remove Duplicates from Sorted Array
- Merge Sorted Array
- Sort Colors

Then complete [`practice.py`](practice.py) without looking at `examples.py`.

## My notes

TODO: Write your own explanation. Include the problem that made the pattern click and the mistake you made first.

- [ ] I can explain the pattern without notes.
- [ ] I completed `practice.py`.
- [ ] I solved at least three practice problems.
- [ ] I can state the time and space complexity.

---

[← Patterns](../README.md) · [Sliding Window →](../02-Sliding-Window/README.md)
