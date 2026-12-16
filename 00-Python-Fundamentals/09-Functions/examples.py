"""Functions: parameters, return values, defaults and scope."""


def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def greet(name, greeting="Hello"):
    """Return a greeting for name."""
    return f"{greeting}, {name}!"


def total(*numbers):
    """Return the sum of any number of arguments."""
    return sum(numbers)


def describe(**details):
    """Print key-value pairs passed as keyword arguments."""
    for key, value in details.items():
        print(f"{key}: {value}")


print(add(2, 3))
print(greet("Ana"))
print(greet("Bo", greeting="Hi"))
print("total:", total(1, 2, 3, 4))
describe(name="Rushabh", role="learner")


def is_even(number):
    """Return True when number is divisible by 2."""
    return number % 2 == 0


assert is_even(4) is True
assert is_even(7) is False

# TODO: write largest_of_three(a, b, c) and add asserts for it.
