# 12 — Exception Handling

[← Back to Python Fundamentals](../README.md)

Errors happen: files are missing, input is invalid, networks fail. Exception handling lets a program recover gracefully instead of crashing.

## What you should learn

- The difference between syntax errors and exceptions
- `try`, `except`, `else` and `finally`
- Catching specific exception types
- Raising exceptions and creating custom ones
- When not to catch an error

## Key concepts

### Basic structure

```python
try:
    number = int("abc")
except ValueError:
    print("That was not a number")
```

Only the code that can fail belongs in `try`. Keep the block small.

### else and finally

```python
try:
    file = open("data.txt", encoding="utf-8")
except FileNotFoundError:
    print("missing file")
else:
    print("opened successfully")
    file.close()
finally:
    print("always runs")
```

`else` runs when no exception occurred. `finally` runs either way, which is useful for cleanup.

### Raising

```python
def set_age(age):
    if age < 0:
        raise ValueError("age cannot be negative")
    return age
```

### Custom exceptions

```python
class InsufficientFunds(Exception):
    pass

raise InsufficientFunds("balance too low")
```

Custom exceptions make error handling more expressive and let callers catch a specific problem.

### EAFP

Python often prefers "easier to ask forgiveness than permission":

```python
try:
    value = data["key"]
except KeyError:
    value = default
```

But `data.get("key", default)` is clearer for this exact case. Use the simplest correct approach.

### Do not swallow errors

```python
try:
    risky()
except Exception:
    pass   # hides bugs
```

Catch what you can handle, and let everything else surface.

## Example

Open [`examples.py`](examples.py), predict the output, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Using a bare `except:` that hides every error, including typos.
- Putting too much code inside `try`, so unrelated errors are caught.
- Catching an exception and doing nothing.
- Using exceptions for ordinary control flow when a simple `if` is clearer.

## Practice

- Ask for a number and keep asking until the input is valid.
- Write a function that reads a file and returns a default when it is missing.
- Create a custom exception for an invalid age.
- Add `else` and `finally` to one of your `try` blocks and explain the order.

## My notes

TODO: Summarise this topic in your own words. Record what confused you and how you resolved it.

- [ ] I can explain this topic without looking at my notes.
- [ ] I ran and modified `examples.py`.
- [ ] I completed the practice tasks.

---

[← File Handling](../11-File-Handling/README.md) · [Modules and Packages →](../13-Modules-and-Packages/README.md)
