# 15 — Dynamic Programming

[← Back to Patterns](../README.md)

Store the answers to overlapping subproblems so each state is computed once instead of exponentially many times.

## Definition

Dynamic programming (DP) solves problems that have overlapping subproblems and optimal substructure. You define a state, write a recurrence that combines smaller states, and compute each state once, either top-down with memoisation or bottom-up with a table.

## Working principle

1. Define the state precisely: what does `dp[i]` or `dp[i][j]` mean?
2. Write the recurrence from the choices available at that state.
3. Identify the base cases.
4. Choose top-down memoisation or bottom-up iteration.
5. Return the state that represents the full answer, then optimise space if possible.

## When to use it

- The problem asks for a count of ways or an optimal value.
- Choices affect future options, so a local greedy choice is not safe.
- The same subproblem appears in multiple branches.
- The input size is moderate, often n <= 10⁴ or n <= 500 for O(n²).
- You can describe the answer in terms of smaller answers.

## How to recognize the pattern

- The words `number of ways`, `minimum cost`, `maximum profit` or `longest` appear.
- A recursive solution recomputes the same states.
- The problem involves a sequence of decisions, such as take or skip.
- A greedy counterexample exists.
- The constraints suggest O(n²) or O(nW) is acceptable.

## Common variations

- **1D DP:** climbing stairs, house robber, coin change.
- **2D DP:** grid paths, edit distance, longest common subsequence.
- **Knapsack:** choose items under a capacity constraint.
- **Subsequence DP:** longest increasing subsequence.
- **State machine DP:** buy, sell and cooldown states for stocks.
- **Bitmask DP:** subsets of a small set, often n <= 20.

## Python implementation example

```python
def climb_stairs(n):
    if n <= 2:
        return n
    first, second = 1, 2
    for _ in range(3, n + 1):
        first, second = second, first + second
    return second
```

The complete runnable version, with several examples and assertions, is in [`examples.py`](examples.py). Run it with:

```bash
python3 examples.py
```

## Time and space complexity

Time is the number of states multiplied by the work per transition. Common results are **O(n)**, **O(n²)** or **O(nW)**. Space is the number of states, often reducible from O(n²) to O(n) when only the previous row is needed. Memoisation uses O(states) memory plus recursion depth.

## Common mistakes

- Defining the state vaguely, which makes the recurrence impossible to write.
- Missing or incorrect base cases.
- Iterating in the wrong order, so a dependency has not been computed yet.
- Updating a 1D table in the wrong direction for 0/1 knapsack.
- Forgetting the modulo in counting problems.
- Using DP when a greedy solution is provably correct and simpler.

## Practice exercises

Solve these in the separate [LeetCode repository](https://github.com/rushabhbramhade/LeetCode), not here. Write one line of notes for each: which signal pointed to this pattern?

- Climbing Stairs
- House Robber
- Coin Change
- Longest Increasing Subsequence
- Longest Common Subsequence
- 0/1 Knapsack
- Edit Distance
- Unique Paths
- Best Time to Buy and Sell Stock with Cooldown

Then complete [`practice.py`](practice.py) without looking at `examples.py`.

## My notes

TODO: Write your own explanation. Include the problem that made the pattern click and the mistake you made first.

- [ ] I can explain the pattern without notes.
- [ ] I completed `practice.py`.
- [ ] I solved at least three practice problems.
- [ ] I can state the time and space complexity.

---

[← Greedy Algorithms](../14-Greedy/README.md) · [Graph Algorithms →](../16-Graph-Algorithms/README.md)
