# 10 — Recursion and Backtracking

[← Back to Patterns](../README.md)

Explore a decision tree one choice at a time, undo each choice, and collect every valid result.

## Definition

Backtracking is recursive search over choices. At each step you choose an option, recurse, then undo the choice so another option can be tried. It is used when the problem asks for all valid configurations, and pruning can cut off branches that cannot succeed.

## Working principle

1. Define the state: current path, remaining target, start index or visited set.
2. Write the base case that records a complete solution or stops an invalid branch.
3. Loop over the available choices.
4. Apply a choice, recurse, then undo the choice.
5. Prune early when the remaining choices cannot produce a valid answer.

## When to use it

- The problem asks for all subsets, permutations or combinations.
- You need to generate valid configurations such as parentheses or boards.
- The search space is a decision tree with constraints.
- The input size is small, often n <= 20.
- A greedy choice cannot guarantee the answer.

## How to recognize the pattern

- The words `all possible`, `generate`, `permutation`, `combination` or `subset` appear.
- The answer is a list of lists or a count of configurations.
- Each element can be chosen, skipped or placed under constraints.
- A brute-force search is acceptable but must avoid duplicates.
- The constraints are small enough for exponential exploration.

## Common variations

- **Subsets:** include or exclude each element, with a start index.
- **Permutations:** choose any unused element at each level.
- **Combinations:** use a start index to avoid reordering.
- **Pruning:** sort the candidates and stop when the remaining sum is too large.
- **Grid backtracking:** mark a cell visited, recurse in four directions, then unmark it.

## Python implementation example

```python
def subsets(numbers):
    result = []
    path = []

    def backtrack(start):
        result.append(path.copy())
        for index in range(start, len(numbers)):
            path.append(numbers[index])
            backtrack(index + 1)
            path.pop()

    backtrack(0)
    return result
```

The complete runnable version, with several examples and assertions, is in [`examples.py`](examples.py). Run it with:

```bash
python3 examples.py
```

## Time and space complexity

Subsets take **O(n · 2ⁿ)** time including copying each subset. Permutations take **O(n · n!)**. Combination problems depend on the number of valid results. Space is **O(n)** for the recursion path plus the output size.

## Common mistakes

- Forgetting to undo a choice before the next iteration.
- Appending the path itself instead of a copy, so every result changes later.
- Using the wrong start index and producing duplicates.
- Not pruning, so the search explores impossible branches.
- Modifying the input grid and forgetting to restore it.

## Practice exercises

Solve these in the separate [LeetCode repository](https://github.com/rushabhbramhade/LeetCode), not here. Write one line of notes for each: which signal pointed to this pattern?

- Subsets
- Permutations
- Combination Sum
- Generate Parentheses
- Word Search
- N-Queens
- Palindrome Partitioning
- Letter Combinations of a Phone Number

Then complete [`practice.py`](practice.py) without looking at `examples.py`.

## My notes

TODO: Write your own explanation. Include the problem that made the pattern click and the mistake you made first.

- [ ] I can explain the pattern without notes.
- [ ] I completed `practice.py`.
- [ ] I solved at least three practice problems.
- [ ] I can state the time and space complexity.

---

[← Intervals](../09-Intervals/README.md) · [Tree Traversal →](../11-Tree-Traversal/README.md)
