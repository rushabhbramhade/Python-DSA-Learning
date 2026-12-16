"""Conditional statements: branches, truthiness and guard clauses."""


def grade(score):
    if score >= 90:
        return "A"
    elif score >= 75:
        return "B"
    elif score >= 60:
        return "C"
    else:
        return "F"


print("Score 95:", grade(95))
print("Score 80:", grade(80))
print("Score 61:", grade(61))
print("Score 40:", grade(40))

# Truthiness: empty collections and zero are falsy.
items = []
if not items:
    print("The list is empty")

count = 0
print("count is truthy:", bool(count))

# Conditional expression for a short choice.
age = 20
status = "adult" if age >= 18 else "minor"
print("status:", status)


def safe_divide(a, b):
    """Return a / b, or None when b is zero."""
    if b == 0:          # guard clause: handle the invalid case first
        return None
    return a / b


print("10 / 2 =", safe_divide(10, 2))
print("10 / 0 =", safe_divide(10, 0))

# TODO: add a leap-year check and test it with 2024 and 2023.
