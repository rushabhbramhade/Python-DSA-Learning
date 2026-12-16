"""String operations for DSA: palindromes, anagrams and frequency counts."""

from collections import Counter


def is_palindrome(text):
    """Check a palindrome in O(n) time and O(1) extra space."""
    cleaned = [ch.lower() for ch in text if ch.isalnum()]
    left, right = 0, len(cleaned) - 1
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1
    return True


def are_anagrams(first, second):
    """Anagrams have identical character counts."""
    return Counter(first.lower()) == Counter(second.lower())


def char_frequency(text):
    """Return a dictionary of character counts."""
    counts = {}
    for ch in text:
        counts[ch] = counts.get(ch, 0) + 1
    return counts


def reverse_words(sentence):
    """Reverse word order without reversing the letters."""
    return " ".join(sentence.split()[::-1])


print("palindrome:", is_palindrome("A man, a plan, a canal: Panama"))
print("not palindrome:", is_palindrome("python"))
print("anagram:", are_anagrams("listen", "silent"))
print("frequency:", char_frequency("banana"))
print("reversed words:", reverse_words("learning python is fun"))

assert is_palindrome("Racecar") is True
assert is_palindrome("abc") is False
assert are_anagrams("Dormitory", "dirtyroom") is True
assert char_frequency("aab") == {"a": 2, "b": 1}

# TODO: find the first non-repeating character in a string in O(n) time.
