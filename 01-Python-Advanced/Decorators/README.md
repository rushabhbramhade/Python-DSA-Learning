# Decorators

[← Back to Advanced Python](../README.md)

A decorator is a function that takes another function and returns a new function with extra behaviour. Decorators keep logging, timing and caching out of the core logic.

## What you should learn

- Functions as first-class objects
- Closures and why they are needed
- Writing a basic decorator
- Using `functools.wraps`
- Decorators that accept arguments

## Key concepts

### Functions are objects

```python
def greet():
    return "hello"

say = greet          # assign without calling
print(say())         # hello
```

A function can be passed as an argument and returned from another function.

### Closures

A closure remembers variables from the scope where it was created.

```python
def make_multiplier(factor):
    def multiply(number):
        return number * factor
    return multiply

double = make_multiplier(2)
print(double(5))   # 10
```

### A basic decorator

```python
from functools import wraps

def log_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@log_calls
def add(a, b):
    return a + b

print(add(2, 3))
```

`@log_calls` is shorthand for `add = log_calls(add)`.

### Why `@wraps` matters

Without `functools.wraps`, the decorated function loses its name, docstring and signature metadata. Tools that inspect functions will see `wrapper` instead of `add`.

### Decorators with arguments

A decorator with arguments is three layers deep: the argument layer, the decorator layer and the wrapper layer.

```python
def repeat(times):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = None
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def say_hi():
    print("hi")
```

### Real uses

- Timing and logging
- `functools.lru_cache` for memoisation
- Permission checks in web frameworks
- Retrying failed operations
- Input validation

### Cautions

Decorators add a layer of indirection. Use them for cross-cutting concerns, not for ordinary business logic. Stacking many decorators makes debugging harder.

## Example

Open [`examples.py`](examples.py), predict the output, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Forgetting `@wraps(func)`, which loses the function's metadata.
- Forgetting to return the wrapper function.
- Writing a decorator with arguments but returning the wrong layer.
- Using decorators for business logic that belongs in the function itself.

## Practice

- Write a decorator that prints the arguments and return value.
- Write a `repeat(n)` decorator and test it.
- Add `functools.lru_cache` to a slow recursive function and measure the difference.
- Explain why `@wraps` is needed.

## My notes

TODO: Write your own summary. Note the situations where this feature helped and where it made the code harder to read.

- [ ] I can explain this topic without looking at my notes.
- [ ] I ran and modified the example.
- [ ] I completed the practice tasks.

---

[← Advanced Python](../README.md) · [DSA Fundamentals →](../../02-DSA-Fundamentals/README.md)
