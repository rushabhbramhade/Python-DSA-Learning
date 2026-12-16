"""Binary search: exact search, bounds and a rotated array."""


def binary_search(numbers, target):
    """Return the index of target in a sorted list, or -1."""
    low, high = 0, len(numbers) - 1
    while low <= high:
        mid = (low + high) // 2
        if numbers[mid] == target:
            return mid
        if numbers[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def lower_bound(numbers, target):
    """Return the first index whose value is >= target."""
    low, high = 0, len(numbers)
    while low < high:
        mid = (low + high) // 2
        if numbers[mid] < target:
            low = mid + 1
        else:
            high = mid
    return low


def first_occurrence(numbers, target):
    """Return the first index of target, or -1."""
    index = lower_bound(numbers, target)
    if index < len(numbers) and numbers[index] == target:
        return index
    return -1


def search_rotated(numbers, target):
    """Search in a sorted array that was rotated at an unknown pivot."""
    low, high = 0, len(numbers) - 1
    while low <= high:
        mid = (low + high) // 2
        if numbers[mid] == target:
            return mid

        if numbers[low] <= numbers[mid]:          # left half is sorted
            if numbers[low] <= target < numbers[mid]:
                high = mid - 1
            else:
                low = mid + 1
        else:                                      # right half is sorted
            if numbers[mid] < target <= numbers[high]:
                low = mid + 1
            else:
                high = mid - 1
    return -1


numbers = [1, 3, 3, 5, 8, 8, 8, 12]
print("search 8:", binary_search(numbers, 8))
print("lower bound 8:", lower_bound(numbers, 8))
print("first 8:", first_occurrence(numbers, 8))
print("rotated:", search_rotated([5, 6, 7, 1, 2, 3, 4], 2))

assert binary_search(numbers, 12) == 7
assert binary_search(numbers, 4) == -1
assert lower_bound(numbers, 4) == 3
assert first_occurrence(numbers, 8) == 4
assert search_rotated([5, 6, 7, 1, 2, 3, 4], 2) == 4

# TODO: implement `min_eating_speed(piles, hours)` with binary search on the answer.
