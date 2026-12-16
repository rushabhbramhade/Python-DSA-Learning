"""Decorators: logging, timing and decorators with arguments."""

import time
from functools import wraps


def log_calls(func):
    """Print the function name before calling it."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"calling {func.__name__}")
        return func(*args, **kwargs)

    return wrapper


def timed(func):
    """Print how long the function takes."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.6f}s")
        return result

    return wrapper


def repeat(times):
    """Call the decorated function `times` times."""

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = None
            for _ in range(times):
                result = func(*args, **kwargs)
            return result

        return wrapper

    return decorator


@log_calls
@timed
def slow_add(a, b):
    """Add two numbers after a short pause."""
    time.sleep(0.01)
    return a + b


@repeat(3)
def say_hi():
    print("hi")


print("result:", slow_add(2, 3))
say_hi()
print("slow_add name:", slow_add.__name__)
print("slow_add docstring:", slow_add.__doc__)

# TODO: write a decorator that prints the arguments and return value of a function.
