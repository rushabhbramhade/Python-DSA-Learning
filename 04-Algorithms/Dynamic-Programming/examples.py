"""Dynamic programming: 0/1 knapsack, LCS and LIS."""


def knapsack_01(items, capacity):
    """Maximum value with each item used at most once.

    items: list of (value, weight) pairs.
    """
    dp = [0] * (capacity + 1)
    for value, weight in items:
        for current in range(capacity, weight - 1, -1):
            dp[current] = max(dp[current], dp[current - weight] + value)
    return dp[capacity]


def lcs_length(first, second):
    """Length of the longest common subsequence."""
    rows, columns = len(first), len(second)
    dp = [[0] * (columns + 1) for _ in range(rows + 1)]
    for i in range(1, rows + 1):
        for j in range(1, columns + 1):
            if first[i - 1] == second[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[rows][columns]


def lis_length(numbers):
    """Longest strictly increasing subsequence, O(n^2)."""
    if not numbers:
        return 0
    dp = [1] * len(numbers)
    for i in range(1, len(numbers)):
        for j in range(i):
            if numbers[j] < numbers[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)


items = [(60, 10), (100, 20), (120, 30)]
print("knapsack:", knapsack_01(items, 50))
print("LCS:", lcs_length("ABCBDAB", "BDCABA"))
print("LIS:", lis_length([10, 9, 2, 5, 3, 7, 101, 18]))

assert knapsack_01(items, 50) == 220
assert knapsack_01(items, 5) == 0
assert lcs_length("ABCBDAB", "BDCABA") == 4
assert lcs_length("abc", "def") == 0
assert lis_length([10, 9, 2, 5, 3, 7, 101, 18]) == 4

# TODO: implement edit distance and reconstruct one LCS string.
