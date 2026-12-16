# 08 — Monotonic Stack

[← Back to Patterns](../README.md)

Keep stack values in sorted order so each element is pushed and popped once while finding next greater or smaller values.

## Definition

A monotonic stack maintains its elements in increasing or decreasing order. When a new value violates the order, elements are popped and their answer is resolved. This finds the next greater or next smaller element for every position in O(n) time instead of O(n²).

## Working principle

1. Choose a decreasing stack for next greater, or an increasing stack for next smaller.
2. Iterate through the input, usually storing indices.
3. While the stack is not empty and the current value breaks the order, pop the top and record its answer.
4. Push the current index.
5. After the loop, remaining elements have no next greater or smaller value.

## When to use it

- You need the next greater or next smaller element.
- You need the previous greater or smaller element.
- You need the span until a larger value appears, such as daily temperatures.
- You need the largest rectangle in a histogram.
- You need to compute contributions of subarrays based on nearest smaller values.

## How to recognize the pattern

- The words `next greater`, `previous smaller` or `nearest larger` appear.
- Each element needs a comparison with the closest element that beats it.
- The brute-force solution scans left or right for every index, giving O(n²).
- A stack is mentioned in the hints, or the problem has a linear-time target.
- Distances between indices matter, such as number of days.

## Common variations

- **Next greater to the right:** decreasing stack of indices.
- **Next smaller to the right:** increasing stack of indices.
- **Previous greater or smaller:** process left to right and inspect the stack top.
- **Circular array:** iterate twice over the array using modulo indices.
- **Histogram:** use a sentinel zero at the end to flush the stack.

## Python implementation example

```python
def next_greater(numbers):
    result = [-1] * len(numbers)
    stack = []                     # indices, values decreasing
    for index, number in enumerate(numbers):
        while stack and numbers[stack[-1]] < number:
            previous = stack.pop()
            result[previous] = number
        stack.append(index)
    return result
```

The complete runnable version, with several examples and assertions, is in [`examples.py`](examples.py). Run it with:

```bash
python3 examples.py
```

## Time and space complexity

**O(n)** time: every index is pushed once and popped at most once. **O(n)** space for the stack in the worst case, such as a strictly decreasing array. The input is not modified.

## Common mistakes

- Using the wrong comparison for duplicates; decide whether equal values should pop.
- Forgetting to resolve the elements left in the stack at the end.
- Storing values when the distance requires indices.
- Using a monotonic stack when the problem needs both directions or a different structure.
- Off-by-one errors in distance and width calculations.

## Practice exercises

Solve these in the separate [LeetCode repository](https://github.com/rushabhbramhade/LeetCode), not here. Write one line of notes for each: which signal pointed to this pattern?

- Daily Temperatures
- Next Greater Element I
- Next Greater Element II
- Largest Rectangle in Histogram
- Trapping Rain Water
- Online Stock Span
- Sum of Subarray Minimums

Then complete [`practice.py`](practice.py) without looking at `examples.py`.

## My notes

TODO: Write your own explanation. Include the problem that made the pattern click and the mistake you made first.

- [ ] I can explain the pattern without notes.
- [ ] I completed `practice.py`.
- [ ] I solved at least three practice problems.
- [ ] I can state the time and space complexity.

---

[← Stack Patterns](../07-Stack-Patterns/README.md) · [Patterns →](../README.md)
