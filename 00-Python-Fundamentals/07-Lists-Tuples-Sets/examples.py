"""Lists, tuples and sets: the right collection for the job."""

scores = [90, 85, 77]
scores.append(95)
scores.insert(0, 60)
print("scores:", scores)
print("first and last:", scores[0], scores[-1])
print("first three:", scores[:3])

scores.sort()
print("sorted:", scores)
print("highest:", scores[-1])

# Aliasing versus copying
original = [1, 2, 3]
alias = original
copy = original.copy()
original.append(4)
print("alias:", alias)
print("copy:", copy)

# Tuples are immutable records
point = (3, 4)
x, y = point
print(f"point=({x}, {y})")

# Sets remove duplicates and support fast membership
numbers = [1, 2, 2, 3, 4, 4]
unique = set(numbers)
print("unique:", unique)
print("3 in unique:", 3 in unique)

first = {1, 2, 3}
second = {3, 4}
print("union:", first | second)
print("intersection:", first & second)
print("difference:", first - second)

# TODO: use a set to find the common words in two sentences.
