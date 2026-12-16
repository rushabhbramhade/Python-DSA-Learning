"""Practice: Recursion and Backtracking.

Fill in each function, then uncomment the asserts and run:
    python3 practice.py
"""


def generate_parentheses(n):
    """Return all valid strings with n pairs of parentheses.

    Expected: n=2 -> ["(())", "()()"] in some order.
    """
    # TODO: track open_count, close_count and the current path.
    pass


def combination_sum(candidates, target):
    """Return unique combinations that sum to target.

    Each candidate may be used at most once. Sort the result.
    Expected: [10, 1, 2, 7, 6, 1, 5], target=8
              -> [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]
    """
    # TODO: sort candidates, use a start index, and skip duplicates.
    pass


if __name__ == "__main__":
    # assert sorted(generate_parentheses(2)) == ["(())", "()()"]
    # assert combination_sum([10, 1, 2, 7, 6, 1, 5], 8) == [
    #     [1, 1, 6], [1, 2, 5], [1, 7], [2, 6]
    # ]
    print("Fill in the TODOs, then uncomment the asserts.")
