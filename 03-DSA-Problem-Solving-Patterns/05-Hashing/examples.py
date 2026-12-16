"""Hashing: pairs, anagrams, grouping and first unique values."""

from collections import Counter


def two_sum(numbers, target):
    """Return indices of two numbers that add to target."""
    seen = {}
    for index, number in enumerate(numbers):
        complement = target - number
        if complement in seen:
            return [seen[complement], index]
        seen[number] = index
    return []


def contains_duplicate(numbers):
    """Return True when any value appears at least twice."""
    return len(numbers) != len(set(numbers))


def is_anagram(first, second):
    """Anagrams have identical character counts (case-insensitive)."""
    return Counter(first.lower()) == Counter(second.lower())


def group_anagrams(words):
    """Group words that are anagrams of each other."""
    groups = {}
    for word in words:
        key = "".join(sorted(word))
        groups.setdefault(key, []).append(word)
    return list(groups.values())


def first_unique_index(text):
    """Return the index of the first non-repeating character, or -1."""
    counts = Counter(text)
    for index, ch in enumerate(text):
        if counts[ch] == 1:
            return index
    return -1


print("two sum:", two_sum([2, 7, 11, 15], 9))
print("duplicate:", contains_duplicate([1, 2, 3, 1]))
print("anagram:", is_anagram("listen", "silent"))
print("groups:", group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
print("first unique:", first_unique_index("loveleetcode"))

assert two_sum([2, 7, 11, 15], 9) == [0, 1]
assert contains_duplicate([1, 2, 3]) is False
assert is_anagram("Dormitory", "dirtyroom") is True
assert sorted(sorted(group) for group in group_anagrams(["eat", "tea", "tan", "ate"])) == [
    ["ate", "eat", "tea"],
    ["tan"],
]
assert first_unique_index("aabb") == -1

# TODO: find the longest consecutive sequence in O(n) using a set.
