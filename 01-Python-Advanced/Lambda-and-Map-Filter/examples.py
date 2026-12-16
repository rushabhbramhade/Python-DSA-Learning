"""Lambda, map, filter and key functions."""

from functools import reduce

numbers = [1, 2, 3, 4, 5, 6]

squared = list(map(lambda x: x * x, numbers))
evens = list(filter(lambda x: x % 2 == 0, numbers))
print("squared:", squared)
print("evens:", evens)

# The comprehension version is usually easier to read.
squared_comp = [x * x for x in numbers]
evens_comp = [x for x in numbers if x % 2 == 0]
print("squared (comprehension):", squared_comp)
print("evens (comprehension):", evens_comp)

words = ["banana", "kiwi", "apple"]
print("by length:", sorted(words, key=len))

people = [("Ana", 30), ("Bo", 25), ("Cy", 35)]
print("by age:", sorted(people, key=lambda person: person[1]))

product = reduce(lambda a, b: a * b, numbers)
print("product:", product)

# A named function is clearer when the logic grows.
def is_positive(number):
    return number > 0

print("positive:", list(filter(is_positive, [-2, -1, 0, 1, 2])))

# TODO: sort a list of dictionaries by the "score" key using a lambda.
