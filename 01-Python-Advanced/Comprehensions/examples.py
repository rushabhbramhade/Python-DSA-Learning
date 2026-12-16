"""Comprehensions: list, set, dictionary and generator forms."""

numbers = range(1, 11)

squares = [x * x for x in numbers]
evens = [x for x in numbers if x % 2 == 0]
labels = ["even" if x % 2 == 0 else "odd" for x in numbers]
print("squares:", squares)
print("evens:", evens)
print("labels:", labels)

words = ["apple", "banana", "kiwi", "pear"]
lengths = {word: len(word) for word in words}
unique_lengths = {len(word) for word in words}
print("lengths:", lengths)
print("unique lengths:", unique_lengths)

matrix = [[1, 2, 3], [4, 5, 6]]
flat = [value for row in matrix for value in row]
print("flat:", flat)

# A generator expression avoids building a list.
total = sum(x * x for x in range(1, 1001))
print("sum of squares:", total)

# TODO: build a dictionary of only the words longer than four letters.
