# 09 — Intervals

[← Back to Patterns](../README.md)

Sort ranges by start or end, then merge, insert, count or schedule them in one pass.

## Definition

An interval is a range `[start, end]`. Many interval problems become simple after sorting: overlapping ranges sit next to each other, so one pass can merge them, count conflicts or assign rooms. The sort is usually the only expensive step.

## Working principle

1. Decide the sort key: start for merging, end for scheduling the most activities.
2. Compare the current interval with the last accepted or merged interval.
3. Merge when they overlap, or accept and move on when they do not.
4. For resource counting, use a min-heap of end times.
5. Return the merged list, the count, or the required resources.

## When to use it

- The input is a list of start-end pairs.
- You need to merge overlapping ranges.
- You need to insert a range into a sorted list of ranges.
- You need the minimum number of rooms or resources.
- You need the maximum number of non-overlapping activities.

## How to recognize the pattern

- The words `interval`, `overlap`, `merge`, `meeting` or `schedule` appear.
- The input is a list of `[start, end]` pairs.
- The answer depends on whether ranges intersect.
- A greedy choice after sorting by end solves the problem.
- The problem asks for the minimum number of removals to make ranges disjoint.

## Common variations

- **Merge intervals:** sort by start, extend the last interval when it overlaps.
- **Insert interval:** find the position, then merge with neighbours.
- **Meeting rooms:** sort by start and use a min-heap of end times.
- **Non-overlapping intervals:** sort by end and greedily keep the earliest finishing.
- **Sweep line:** convert each interval into start and end events, then scan.

## Python implementation example

```python
def merge_intervals(intervals):
    if not intervals:
        return []
    intervals = sorted(intervals, key=lambda pair: pair[0])
    merged = [list(intervals[0])]
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged
```

The complete runnable version, with several examples and assertions, is in [`examples.py`](examples.py). Run it with:

```bash
python3 examples.py
```

## Time and space complexity

Sorting dominates: **O(n log n)** time. The scan is O(n), and the heap version is O(n log n) because each interval is pushed and popped at most once. Space is **O(n)** for the output or the heap.

## Common mistakes

- Forgetting to sort the intervals first.
- Using the wrong overlap condition; decide whether touching intervals count as overlapping.
- Failing to merge when one interval contains another.
- Sorting by start when the greedy solution requires sorting by end.
- Mutating the caller's list when a new result list is expected.

## Practice exercises

Solve these in the separate [LeetCode repository](https://github.com/rushabhbramhade/LeetCode), not here. Write one line of notes for each: which signal pointed to this pattern?

- Merge Intervals
- Insert Interval
- Non-overlapping Intervals
- Meeting Rooms
- Meeting Rooms II
- Interval List Intersections
- Minimum Number of Arrows to Burst Balloons

Then complete [`practice.py`](practice.py) without looking at `examples.py`.

## My notes

TODO: Write your own explanation. Include the problem that made the pattern click and the mistake you made first.

- [ ] I can explain the pattern without notes.
- [ ] I completed `practice.py`.
- [ ] I solved at least three practice problems.
- [ ] I can state the time and space complexity.

---

[← Patterns](../README.md) · [Recursion and Backtracking →](../10-Recursion-and-Backtracking/README.md)
