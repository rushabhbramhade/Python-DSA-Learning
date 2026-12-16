"""Searching: linear, binary, bounds and binary search on the answer."""


def linear_search(items, target):
    """Return the index of target, or -1. Works on unsorted data."""
    for index, item in enumerate(items):
        if item == target:
            return index
    return -1


def binary_search(items, target):
    """Return the index of target in a sorted list, or -1."""
    low, high = 0, len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def lower_bound(items, target):
    """Return the first index whose value is >= target."""
    low, high = 0, len(items)
    while low < high:
        mid = (low + high) // 2
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid
    return low


def first_true(low, high, predicate):
    """Return the smallest value in [low, high] where predicate is True."""
    while low < high:
        mid = (low + high) // 2
        if predicate(mid):
            high = mid
        else:
            low = mid + 1
    return low


numbers = [1, 3, 5, 7, 9, 11]
print("linear:", linear_search(numbers, 7))
print("binary:", binary_search(numbers, 7))
print("missing:", binary_search(numbers, 4))
print("lower bound 6:", lower_bound(numbers, 6))

# Smallest speed that finishes 10 items in 5 rounds.
items = 10
rounds = 5
speed = first_true(1, items, lambda value: -(-items // value) <= rounds)
print("minimum speed:", speed)

assert linear_search([4, 1, 7], 7) == 2
assert linear_search([4, 1, 7], 9) == -1
assert binary_search(numbers, 1) == 0
assert binary_search(numbers, 11) == 5
assert binary_search(numbers, 0) == -1
assert lower_bound(numbers, 6) == 3
assert lower_bound(numbers, 12) == 6
assert speed == 2

# TODO: implement `upper_bound(items, target)` and test it on duplicates.
