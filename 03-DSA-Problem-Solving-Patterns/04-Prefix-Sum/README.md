# 04 — Prefix Sum

[← Back to Patterns](../README.md)

Precompute cumulative sums so any range sum becomes a subtraction, and pair it with a hash map for subarray conditions.

## Definition

A prefix sum array stores the sum of every prefix of the input. With `prefix[i]` equal to the sum of the first `i` elements, the sum of `nums[left:right]` is `prefix[right] - prefix[left]`. Range queries become O(1) after an O(n) build.

## Working principle

1. Create a prefix array of length n + 1, with `prefix[0] = 0`.
2. For each element, set `prefix[i + 1] = prefix[i] + nums[i]`.
3. Answer a range sum with `prefix[right + 1] - prefix[left]`.
4. For subarray conditions, store counts of previous prefix sums in a dictionary.

## When to use it

- The problem asks for many range sum queries on a static array.
- You need the sum of every subarray with a property, such as equal to k.
- The input contains negative numbers, so a sliding window is unsafe.
- You need prefix XOR, prefix products or 2D range sums.
- You need to apply many range updates; use a difference array.

## How to recognize the pattern

- The words `range sum`, `subarray sum` or `prefix` appear.
- A brute-force loop over all subarrays is O(n²).
- The array has negative values, breaking sliding-window monotonicity.
- The problem asks to count subarrays with a sum condition.
- A pivot or split point divides the array into two equal sums.

## Common variations

- **1D prefix sum:** the basic array for range sums.
- **Prefix sum + hash map:** count subarrays with sum k or sum divisible by k.
- **Prefix XOR:** range XOR queries and subarrays with XOR k.
- **2D prefix sum:** sum over a rectangle in O(1).
- **Difference array:** range additions in O(1) each, then one prefix pass.

## Python implementation example

```python
def build_prefix(numbers):
    prefix = [0] * (len(numbers) + 1)
    for index, number in enumerate(numbers):
        prefix[index + 1] = prefix[index] + number
    return prefix

def range_sum(prefix, left, right):
    return prefix[right + 1] - prefix[left]
```

The complete runnable version, with several examples and assertions, is in [`examples.py`](examples.py). Run it with:

```bash
python3 examples.py
```

## Time and space complexity

Building the prefix array is **O(n)** time and **O(n)** space. A range query is **O(1)**. The hash-map version for subarray sums is O(n) time and O(n) space. A naive rebuild per query would be O(n) each.

## Common mistakes

- Off-by-one errors between `prefix[i]` and `nums[i]`.
- Forgetting the leading zero, which makes ranges starting at 0 work.
- Using a sliding window when negative numbers are present.
- Forgetting that Python's `%` of a negative number is non-negative, unlike in some languages; still normalise when needed.
- Storing prefix values without counting duplicate prefixes.

## Practice exercises

Solve these in the separate [LeetCode repository](https://github.com/rushabhbramhade/LeetCode), not here. Write one line of notes for each: which signal pointed to this pattern?

- Range Sum Query — Immutable
- Subarray Sum Equals K
- Find Pivot Index
- Continuous Subarray Sum
- Product of Array Except Self
- Range Sum Query 2D — Immutable
- Subarray Sums Divisible by K

Then complete [`practice.py`](practice.py) without looking at `examples.py`.

## My notes

TODO: Write your own explanation. Include the problem that made the pattern click and the mistake you made first.

- [ ] I can explain the pattern without notes.
- [ ] I completed `practice.py`.
- [ ] I solved at least three practice problems.
- [ ] I can state the time and space complexity.

---

[← Fast and Slow Pointers](../03-Fast-and-Slow-Pointers/README.md) · [Hashing →](../05-Hashing/README.md)
