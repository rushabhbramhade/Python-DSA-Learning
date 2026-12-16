# 14 — Greedy Algorithms

[← Back to Patterns](../README.md)

Take the locally best choice at each step, but only when you can argue that it leads to a global optimum.

## Definition

A greedy algorithm builds a solution by making the choice that looks best right now and never revisiting it. It is correct only when the problem has the greedy-choice property: an optimal solution exists that includes the local choice. Sorting or a heap is often used to make the best choice efficient.

## Working principle

1. Identify the choice that should be made at each step.
2. Sort the input or use a heap so the best candidate is easy to pick.
3. Take the candidate if it is compatible with the current solution.
4. Prove or test why a different choice cannot improve the result.
5. Return the accumulated answer.

## When to use it

- The problem asks for a minimum or maximum count, cost or number of resources.
- A local choice can be shown to be safe with an exchange argument.
- Sorting by end time, start time, size or ratio makes the choice obvious.
- The problem has no need to revisit earlier decisions.
- A dynamic programming solution exists but a greedy one is simpler and provably correct.

## How to recognize the pattern

- The words `minimum number of`, `maximum number of`, `earliest` or `cheapest` appear.
- The input can be sorted to expose the best choice.
- Choosing the earliest finishing or smallest item feels obviously safe.
- The constraints are large, so an O(n log n) solution is expected.
- A counterexample would break a naive greedy choice, so check carefully.

## Common variations

- **Sort by end:** activity selection and maximum non-overlapping intervals.
- **Sort by start:** merging and scheduling with a heap.
- **Heap-based greedy:** repeatedly take the smallest or largest available item.
- **Two-pointer greedy:** pair the smallest with the largest.
- **Greedy with a proof:** exchange argument or staying-ahead argument.

## Python implementation example

```python
def activity_selection(intervals):
    intervals = sorted(intervals, key=lambda pair: pair[1])
    selected = []
    last_end = float("-inf")
    for start, end in intervals:
        if start >= last_end:
            selected.append((start, end))
            last_end = end
    return selected
```

The complete runnable version, with several examples and assertions, is in [`examples.py`](examples.py). Run it with:

```bash
python3 examples.py
```

## Time and space complexity

Usually **O(n log n)** because sorting dominates, followed by an O(n) scan. Heap-based greedy is O(n log n) as well. Space is **O(1)** or **O(n)** for the output and heap. A greedy solution is typically faster than the equivalent DP.

## Common mistakes

- Assuming greedy always works; coin change with coins [1, 3, 4] is a classic counterexample.
- Sorting by the wrong key, such as start time when end time is required.
- Forgetting to prove the greedy choice, then failing on an edge case.
- Ignoring ties or equal values.
- Confusing a greedy solution with a dynamic programming one.

## Practice exercises

Solve these in the separate [LeetCode repository](https://github.com/rushabhbramhade/LeetCode), not here. Write one line of notes for each: which signal pointed to this pattern?

- Activity Selection
- Jump Game
- Jump Game II
- Gas Station
- Partition Labels
- Non-overlapping Intervals
- Minimum Number of Arrows to Burst Balloons
- Task Scheduler

Then complete [`practice.py`](practice.py) without looking at `examples.py`.

## My notes

TODO: Write your own explanation. Include the problem that made the pattern click and the mistake you made first.

- [ ] I can explain the pattern without notes.
- [ ] I completed `practice.py`.
- [ ] I solved at least three practice problems.
- [ ] I can state the time and space complexity.

---

[← Heap and Top K](../13-Heap-and-Top-K/README.md) · [Dynamic Programming →](../15-Dynamic-Programming/README.md)
