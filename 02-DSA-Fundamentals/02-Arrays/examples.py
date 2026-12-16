"""Array basics with Python lists: access, update, insert, delete and traverse."""


def find_max(items):
    """Return the largest item in O(n) time."""
    if not items:
        raise ValueError("find_max() requires a non-empty list")
    largest = items[0]
    for item in items[1:]:
        if item > largest:
            largest = item
    return largest


def reverse_in_place(items):
    """Reverse a list using two pointers and O(1) extra space."""
    left, right = 0, len(items) - 1
    while left < right:
        items[left], items[right] = items[right], items[left]
        left += 1
        right -= 1
    return items


numbers = [10, 20, 30, 40]
print("first:", numbers[0])
print("last:", numbers[-1])

numbers[1] = 25
numbers.append(50)
numbers.insert(0, 5)
print("after changes:", numbers)

removed = numbers.pop()          # O(1) from the end
print("removed:", removed)
numbers.remove(25)               # O(n): search and shift
print("after remove:", numbers)

print("max:", find_max(numbers))
print("reversed:", reverse_in_place(numbers))

matrix = [[1, 2, 3], [4, 5, 6]]
print("matrix[1][2]:", matrix[1][2])

# A common mistake: this shares the same row object.
shared = [[0] * 3] * 2
shared[0][0] = 9
print("shared rows:", shared)

# Correct: build each row separately.
independent = [[0] * 3 for _ in range(2)]
independent[0][0] = 9
print("independent rows:", independent)

assert find_max([3, 1, 7]) == 7
assert reverse_in_place([1, 2, 3, 4]) == [4, 3, 2, 1]

# TODO: write `rotate_left(items, k)` and analyse its time complexity.
