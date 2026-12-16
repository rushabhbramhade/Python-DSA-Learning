"""Backtracking: subsets, permutations and combination sums."""


def subsets(numbers):
    """Return every subset of numbers."""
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


def permutations(numbers):
    """Return every ordering of numbers."""
    result = []

    def backtrack(path, remaining):
        if not remaining:
            result.append(path.copy())
            return
        for index in range(len(remaining)):
            path.append(remaining[index])
            backtrack(path, remaining[:index] + remaining[index + 1:])
            path.pop()

    backtrack([], numbers)
    return result


def combination_sum(candidates, target):
    """Return combinations that sum to target; reuse is allowed."""
    result = []
    path = []

    def backtrack(start, remaining):
        if remaining == 0:
            result.append(path.copy())
            return
        if remaining < 0:
            return
        for index in range(start, len(candidates)):
            path.append(candidates[index])
            backtrack(index, remaining - candidates[index])
            path.pop()

    backtrack(0, target)
    return result


print("subsets:", subsets([1, 2, 3]))
print("permutations:", permutations([1, 2, 3]))
print("combination sum:", combination_sum([2, 3, 6, 7], 7))

assert len(subsets([1, 2, 3])) == 8
assert sorted(permutations([1, 2])) == [[1, 2], [2, 1]]
assert combination_sum([2, 3, 6, 7], 7) == [[2, 2, 3], [7]]

# TODO: generate all valid combinations of n pairs of parentheses.
