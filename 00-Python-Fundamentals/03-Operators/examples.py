"""Operators: arithmetic, comparison, logic and membership."""

a = 17
b = 5

print("sum:", a + b)
print("difference:", a - b)
print("product:", a * b)
print("true division:", a / b)
print("floor division:", a // b)
print("remainder:", a % b)
print("power:", a ** 2)

print("a is even:", a % 2 == 0)
print("b is between 1 and 10:", 1 <= b <= 10)
print("both positive:", a > 0 and b > 0)
print("either is zero:", a == 0 or b == 0)

word = "programming"
print("contains 'gram':", "gram" in word)
print("does not contain 'java':", "java" not in word)

# Assignment shortcuts.
total = 0
total += 10   # same as total = total + 10
total *= 2
print("total:", total)

# TODO: predict each output before running the file.
