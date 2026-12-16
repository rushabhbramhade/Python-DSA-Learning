# Greedy Algorithms

[← Back to Algorithms](../README.md)

A greedy algorithm makes the best local choice at every step. It is fast and simple when correct, but the hard part is proving that the local choice never ruins the global optimum.

## What you should learn

- The greedy-choice property and exchange argument
- Activity selection
- Fractional knapsack
- When greedy fails: the coin-change counterexample
- Greedy versus dynamic programming

## Key concepts

### What makes a greedy algorithm correct

Two conditions:

1. **Greedy-choice property:** an optimal solution exists that includes the local choice.
2. **Optimal substructure:** after making the choice, the remaining problem has the same form.

An **exchange argument** proves correctness: take an optimal solution that does not use the greedy choice, and show it can be transformed into one that does without becoming worse.

### Activity selection

Choose the maximum number of non-overlapping activities. Sort by finishing time and always take the next activity that starts after the last chosen one ends. Choosing the earliest finish leaves the most room for later activities.

### Fractional knapsack

Items can be split. Sort by value/weight ratio and take the best ratio first. This is greedy and correct. The 0/1 knapsack cannot split items, and greedy by ratio can fail; it needs dynamic programming.

### When greedy fails

Coins `[1, 3, 4]`, amount 6. Greedy takes 4, then 1, then 1: three coins. The optimum is 3 + 3: two coins. Always test a counterexample before trusting a greedy rule.

### Greedy versus DP

- Greedy: one choice per step, never reconsidered.
- DP: explores multiple choices and stores the best result for each state.

If a local choice can be proven safe, greedy is simpler and faster. If not, use DP.

## Complexity

| Problem | Time | Why |
|---------|------|-----|
| Activity selection | O(n log n) | Sort by end time |
| Fractional knapsack | O(n log n) | Sort by ratio |
| Interval merging | O(n log n) | Sort by start |
| Huffman coding | O(n log n) | Heap operations |
| Greedy coin change (canonical systems) | O(n log A) | One pass per coin |

The scan after sorting is usually O(n). Greedy solutions are typically faster than the corresponding DP.

## Example

Open [`examples.py`](examples.py), trace it by hand, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Assuming greedy works without a proof or counterexample test.
- Sorting by the wrong key for the problem.
- Confusing fractional knapsack (greedy works) with 0/1 knapsack (DP needed).
- Forgetting that equal ratios or ties need a consistent rule.
- Ignoring the cost of sorting when comparing with a linear DP solution.

## Practice

- Solve activity selection and prove why sorting by end is safe.
- Solve fractional knapsack.
- Find a counterexample to greedy coin change.
- Solve Jump Game II and explain the greedy choice.

## My notes

TODO: Summarise the algorithm in your own words. Include the key invariant, the complexity and one bug you fixed.

- [ ] I can implement the algorithm without notes.
- [ ] I can explain why it is correct.
- [ ] I can state and justify the complexity.
- [ ] I completed the practice tasks.

---

[← Algorithms](../README.md) · [Python Libraries →](../../05-Python-Libraries/README.md)
