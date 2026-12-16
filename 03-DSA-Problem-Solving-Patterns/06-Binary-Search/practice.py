"""Practice: Binary Search.

Fill in each function, then uncomment the asserts and run:
    python3 practice.py
"""


def search_insert(numbers, target):
    """Return the index where target is, or where it should be inserted.

    Expected: [1, 3, 5, 6], target=5 -> 2
    Expected: [1, 3, 5, 6], target=2 -> 1
    """
    # TODO: use a half-open range and return low.
    pass


def min_eating_speed(piles, hours):
    """Return the smallest speed that eats all piles within hours.

    At speed k, one pile takes ceil(pile / k) hours.
    Expected: piles=[3, 6, 7, 11], hours=8 -> 4
    """
    # TODO: binary search the speed from 1 to max(piles).
    pass


if __name__ == "__main__":
    # assert search_insert([1, 3, 5, 6], 5) == 2
    # assert search_insert([1, 3, 5, 6], 2) == 1
    # assert min_eating_speed([3, 6, 7, 11], 8) == 4
    print("Fill in the TODOs, then uncomment the asserts.")
