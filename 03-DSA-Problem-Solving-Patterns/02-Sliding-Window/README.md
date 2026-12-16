# 02 — Sliding Window

[← Back to Patterns](../README.md)

Maintain a contiguous window that grows to include new data and shrinks until the window is valid.

## Definition

A sliding window is a contiguous range `[left, right]` over a sequence. The right edge adds new elements, and the left edge removes elements when the window breaks a condition. The window slides instead of being rebuilt, so each element enters and leaves at most once.

## Working principle

1. Place both pointers at the start of the sequence.
2. Expand the window by moving `right` and updating the window state.
3. While the window violates the condition, move `left` and undo its contribution.
4. Record the best answer after each valid window.
5. Continue until `right` reaches the end.

## When to use it

- The problem asks about a contiguous subarray or substring.
- You need the longest, shortest, maximum or minimum window satisfying a condition.
- The window has a fixed size k.
- The condition becomes easier when the window shrinks (monotonic validity).
- You need at most or exactly k distinct values.

## How to recognize the pattern

- The words `subarray`, `substring`, `contiguous` or `window` appear.
- The problem asks for a longest or shortest range with a property.
- A brute-force check of every subarray is O(n²) or worse.
- Adding elements can only make the condition harder (or easier), not both.
- There is a limit such as `at most k` or `sum >= target`.

## Common variations

- **Fixed window:** the window size is k; add one element and remove one each step.
- **Variable window:** expand until invalid, then shrink until valid again.
- **At most K:** shrink while the number of distinct values exceeds K.
- **Exactly K:** often computed as `atMost(K) - atMost(K - 1)`.
- **Window with a deque:** maintain the maximum or minimum in O(1) per step.

## Python implementation example

```python
def longest_unique_substring(text):
    last_seen = {}
    left = 0
    best = 0
    for right, ch in enumerate(text):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best
```

The complete runnable version, with several examples and assertions, is in [`examples.py`](examples.py). Run it with:

```bash
python3 examples.py
```

## Time and space complexity

**O(n)** time. Although there is an inner `while` loop, each index is added once and removed at most once. Space is **O(k)** or **O(alphabet size)** for the frequency map, and O(1) for numeric sums.

## Common mistakes

- Using `if` instead of `while` when shrinking, leaving the window invalid.
- Forgetting to update the window state when the left edge moves.
- Applying a sliding window to a non-contiguous subsequence problem.
- Using a sliding window with negative numbers for a sum condition, where validity is not monotonic.
- Off-by-one errors in the window length: `right - left + 1`.

## Practice exercises

Solve these in the separate [LeetCode repository](https://github.com/rushabhbramhade/LeetCode), not here. Write one line of notes for each: which signal pointed to this pattern?

- Maximum Average Subarray I
- Longest Substring Without Repeating Characters
- Minimum Window Substring
- Longest Repeating Character Replacement
- Permutation in String
- Sliding Window Maximum
- Max Consecutive Ones III
- Fruit Into Baskets

Then complete [`practice.py`](practice.py) without looking at `examples.py`.

## My notes

TODO: Write your own explanation. Include the problem that made the pattern click and the mistake you made first.

- [ ] I can explain the pattern without notes.
- [ ] I completed `practice.py`.
- [ ] I solved at least three practice problems.
- [ ] I can state the time and space complexity.

---

[← Two Pointers](../01-Two-Pointers/README.md) · [Fast and Slow Pointers →](../03-Fast-and-Slow-Pointers/README.md)
