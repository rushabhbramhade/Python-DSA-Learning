"""Practice: Monotonic Stack.

Fill in each function, then uncomment the asserts and run:
    python3 practice.py
"""


def next_smaller(numbers):
    """Return the next smaller value for each position, or -1.

    Expected: [4, 2, 5, 1] -> [2, 1, 1, -1]
    """
    # TODO: use an increasing stack of indices.
    pass


def stock_span(prices):
    """Return the span of each day: consecutive days with price <= today.

    Expected: [100, 80, 60, 70, 60, 75, 85]
              -> [1, 1, 1, 2, 1, 4, 6]
    """
    # TODO: keep a decreasing stack of (price, span).
    pass


if __name__ == "__main__":
    # assert next_smaller([4, 2, 5, 1]) == [2, 1, 1, -1]
    # assert stock_span([100, 80, 60, 70, 60, 75, 85]) == [1, 1, 1, 2, 1, 4, 6]
    print("Fill in the TODOs, then uncomment the asserts.")
