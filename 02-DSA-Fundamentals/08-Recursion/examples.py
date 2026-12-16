"""Recursion: base cases, the call stack and memoisation."""

from functools import lru_cache


def factorial(n):
    """Return n! using recursion."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def total(items, index=0):
    """Sum a list without slicing."""
    if index == len(items):
        return 0
    return items[index] + total(items, index + 1)


@lru_cache(maxsize=None)
def fibonacci(n):
    """Return the n-th Fibonacci number with memoisation."""
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def reverse_text(text):
    """Reverse a string recursively."""
    if len(text) <= 1:
        return text
    return reverse_text(text[1:]) + text[0]


print("5! =", factorial(5))
print("sum =", total([1, 2, 3, 4]))
print("fib(10) =", fibonacci(10))
print("reversed =", reverse_text("python"))

assert factorial(5) == 120
assert total([1, 2, 3]) == 6
assert fibonacci(10) == 55
assert reverse_text("abc") == "cba"

# TODO: write a recursive binary search and compare it with the iterative version.
