"""Generators: lazy evaluation and memory-friendly pipelines."""

import sys


def countdown(n):
    """Yield numbers from n down to 1."""
    while n > 0:
        yield n
        n -= 1


def fibonacci(limit):
    """Yield Fibonacci numbers below limit."""
    a, b = 0, 1
    while a < limit:
        yield a
        a, b = b, a + b


def read_squares(limit):
    """Yield squares without building a list."""
    for number in range(limit):
        yield number * number


print("countdown:", list(countdown(4)))
print("fibonacci:", list(fibonacci(50)))
print("squares:", list(read_squares(6)))

# A generator expression is lazy.
squares = (x * x for x in range(1000))
print("first square:", next(squares))

# Memory comparison: a list stores every value, a generator stores one at a time.
numbers_list = [x for x in range(100000)]
numbers_gen = (x for x in range(100000))
print("list bytes:", sys.getsizeof(numbers_list))
print("generator bytes:", sys.getsizeof(numbers_gen))

# Generators are single-use.
gen = (x for x in range(3))
print("first pass:", list(gen))
print("second pass:", list(gen))

# TODO: write a generator that yields only the vowels of a string.
