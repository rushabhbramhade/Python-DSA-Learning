"""Two pointers: palindromes, pair sums, partitioning and merging."""


def is_palindrome(text):
    """Ignore case and punctuation, compare from both ends."""
    cleaned = [ch.lower() for ch in text if ch.isalnum()]
    left, right = 0, len(cleaned) - 1
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1
    return True


def two_sum_sorted(numbers, target):
    """Return indices of two numbers that add to target in a sorted list."""
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return [left, right]
        if total < target:
            left += 1
        else:
            right -= 1
    return []


def move_zeroes(numbers):
    """Move every zero to the end, preserving the order of others."""
    write = 0
    for read in range(len(numbers)):
        if numbers[read] != 0:
            numbers[write], numbers[read] = numbers[read], numbers[write]
            write += 1
    return numbers


def remove_duplicates(sorted_numbers):
    """Remove duplicates in place and return the new length."""
    if not sorted_numbers:
        return 0
    write = 1
    for read in range(1, len(sorted_numbers)):
        if sorted_numbers[read] != sorted_numbers[write - 1]:
            sorted_numbers[write] = sorted_numbers[read]
            write += 1
    return write


def merge_sorted(first, second):
    """Merge two sorted lists into a new sorted list."""
    result = []
    i = j = 0
    while i < len(first) and j < len(second):
        if first[i] <= second[j]:
            result.append(first[i])
            i += 1
        else:
            result.append(second[j])
            j += 1
    result.extend(first[i:])
    result.extend(second[j:])
    return result


print("palindrome:", is_palindrome("A man, a plan, a canal: Panama"))
print("two sum:", two_sum_sorted([2, 7, 11, 15], 9))
print("move zeroes:", move_zeroes([0, 1, 0, 3, 12]))

numbers = [1, 1, 2, 2, 3]
length = remove_duplicates(numbers)
print("unique length:", length, "values:", numbers[:length])

print("merge:", merge_sorted([1, 3, 5], [2, 4, 6]))

assert is_palindrome("Racecar") is True
assert is_palindrome("python") is False
assert two_sum_sorted([2, 7, 11, 15], 9) == [0, 1]
assert move_zeroes([0, 1, 0, 3, 12]) == [1, 3, 12, 0, 0]
assert remove_duplicates([1, 1, 2]) == 2
assert merge_sorted([1, 3], [2, 4]) == [1, 2, 3, 4]

# TODO: solve 3Sum and explain in a comment why sorting is required.
