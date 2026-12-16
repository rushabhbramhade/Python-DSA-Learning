"""Dynamic programming: stairs, coin change and longest increasing subsequence."""


def climb_stairs(n):
    """Return the number of ways to climb n stairs, 1 or 2 steps at a time."""
    if n <= 2:
        return n
    first, second = 1, 2
    for _ in range(3, n + 1):
        first, second = second, first + second
    return second


def coin_change(coins, amount):
    """Return the fewest coins that make amount, or -1."""
    infinity = float("inf")
    dp = [infinity] * (amount + 1)
    dp[0] = 0
    for coin in coins:
        for value in range(coin, amount + 1):
            dp[value] = min(dp[value], dp[value - coin] + 1)
    return -1 if dp[amount] == infinity else dp[amount]


def longest_increasing_subsequence(numbers):
    """Return the length of the longest strictly increasing subsequence."""
    if not numbers:
        return 0
    dp = [1] * len(numbers)
    for index in range(1, len(numbers)):
        for previous in range(index):
            if numbers[previous] < numbers[index]:
                dp[index] = max(dp[index], dp[previous] + 1)
    return max(dp)


print("stairs 5:", climb_stairs(5))
print("coins 11:", coin_change([1, 2, 5], 11))
print("LIS:", longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]))

assert climb_stairs(5) == 8
assert coin_change([1, 2, 5], 11) == 3
assert coin_change([2], 3) == -1
assert longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]) == 4

# TODO: solve 0/1 knapsack and explain why the inner loop runs backwards.
