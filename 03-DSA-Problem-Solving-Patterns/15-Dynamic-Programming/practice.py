"""Practice: Dynamic Programming.

Fill in each function, then uncomment the asserts and run:
    python3 practice.py
"""


def house_robber(values):
    """Return the maximum sum without taking two adjacent houses.

    Expected: [2, 7, 9, 3, 1] -> 12 (2 + 9 + 1)
    """
    # TODO: dp[i] = max(dp[i-1], dp[i-2] + values[i]).
    pass


def lcs_length(first, second):
    """Return the length of the longest common subsequence.

    Expected: "abcde", "ace" -> 3
    """
    # TODO: build a 2D table; a match extends the diagonal.
    pass


if __name__ == "__main__":
    # assert house_robber([2, 7, 9, 3, 1]) == 12
    # assert house_robber([2, 1, 1, 2]) == 4
    # assert lcs_length("abcde", "ace") == 3
    print("Fill in the TODOs, then uncomment the asserts.")
