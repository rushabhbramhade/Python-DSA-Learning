# Dynamic Programming

[← Back to Algorithms](../README.md)

Dynamic programming turns exponential recursion into polynomial time by storing the answer to each subproblem once. The difficulty is defining the state and the recurrence.

## What you should learn

- Overlapping subproblems and optimal substructure
- Top-down memoisation versus bottom-up tabulation
- 0/1 knapsack
- Longest common subsequence
- Longest increasing subsequence
- Space optimisation

## Key concepts

### The two requirements

1. **Overlapping subproblems:** the same smaller problem is solved many times.
2. **Optimal substructure:** the optimal answer can be built from optimal answers to subproblems.

If a problem has both, DP may apply.

### Top-down memoisation

Write the natural recursion and cache results:

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)
```

Easy to write, but recursion depth and cache memory matter.

### Bottom-up tabulation

Fill a table from the smallest states:

```python
def fib(n):
    if n < 2:
        return n
    previous, current = 0, 1
    for _ in range(2, n + 1):
        previous, current = current, previous + current
    return current
```

No recursion limit, and space can often be reduced.

### 0/1 knapsack

State: `dp[w]` is the best value with capacity w. For each item, iterate capacities **backwards** so the item is used at most once.

```python
for value, weight in items:
    for capacity in range(max_capacity, weight - 1, -1):
        dp[capacity] = max(dp[capacity], dp[capacity - weight] + value)
```

### Longest common subsequence

`dp[i][j]` is the LCS length of the first i characters of A and the first j of B.

- Match: `dp[i][j] = dp[i-1][j-1] + 1`
- No match: `dp[i][j] = max(dp[i-1][j], dp[i][j-1])`

### Longest increasing subsequence

`dp[i]` is the length of the LIS ending at i. The O(n²) version checks every earlier index; an O(n log n) version uses patience sorting with binary search.

### Space optimisation

If a row depends only on the previous row, keep two rows or one row updated in the correct direction. This can reduce O(n²) space to O(n).

## Complexity

| Problem | States | Time | Space |
|---------|--------|------|-------|
| Fibonacci | n | O(n) | O(1) with two variables |
| 0/1 knapsack | n × W | O(nW) | O(W) |
| Longest common subsequence | n × m | O(nm) | O(nm), or O(min(n, m)) |
| Longest increasing subsequence | n | O(n²) | O(n) |
| LIS with patience sorting | n | O(n log n) | O(n) |
| Edit distance | n × m | O(nm) | O(nm), or O(min(n, m)) |

Time is usually the number of states multiplied by the work per transition.

## Example

Open [`examples.py`](examples.py), trace it by hand, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Iterating the knapsack capacity forwards, which allows an item to be reused.
- Defining a state that does not contain enough information.
- Forgetting base cases such as the empty prefix.
- Using O(n²) space when only the previous row is needed.
- Assuming DP is needed when a greedy solution is provably correct.

## Practice

- Solve 0/1 knapsack and print the chosen items.
- Reconstruct one longest common subsequence.
- Implement the O(n log n) LIS with binary search.
- Solve edit distance and explain the three transitions.

## My notes

TODO: Summarise the algorithm in your own words. Include the key invariant, the complexity and one bug you fixed.

- [ ] I can implement the algorithm without notes.
- [ ] I can explain why it is correct.
- [ ] I can state and justify the complexity.
- [ ] I completed the practice tasks.

---

[← Algorithms](../README.md) · [Python Libraries →](../../05-Python-Libraries/README.md)
