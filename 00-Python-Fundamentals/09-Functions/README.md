# 09 — Functions

[← Back to Python Fundamentals](../README.md)

Functions package a piece of logic behind a name so it can be reused and tested. They are the main tool for keeping a program readable as it grows.

## What you should learn

- Defining and calling functions
- Parameters, arguments and return values
- Default, keyword and variable-length arguments
- Local and global scope
- Docstrings and pure functions

## Key concepts

### Definition and call

```python
def add(a, b):
    """Return the sum of a and b."""
    return a + b

result = add(2, 3)
```

A function without `return` returns `None`.

### Arguments

```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

greet("Ana")                  # Hello, Ana!
greet("Ana", greeting="Hi")   # Hi, Ana!
greet(greeting="Hey", name="Bo")
```

Default values are evaluated once when the function is defined. Never use a mutable default such as `[]`:

```python
def bad(item, items=[]):   # shared between calls
    items.append(item)
    return items
```

Use `None` and create the list inside instead.

### Variable-length arguments

```python
def total(*numbers):
    return sum(numbers)

def show(**details):
    for key, value in details.items():
        print(key, value)
```

`*args` collects positional arguments into a tuple; `**kwargs` collects keyword arguments into a dictionary.

### Scope

Variables created inside a function are local. Reading a global is possible, but modifying it requires `global`, which is usually a design smell. Pass values in and return results out.

### Pure functions

A pure function depends only on its arguments and does not change outside state. It is easier to test and reason about.

## Example

Open [`examples.py`](examples.py), predict the output, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Using a mutable default argument such as `items=[]`.
- Forgetting `return`, so the function returns `None`.
- Confusing printing a value with returning it.
- Relying on global variables instead of parameters and return values.

## Practice

- Write `is_even(n)` and test it with several values.
- Write a function that returns the largest of three numbers.
- Write `count_vowels(text)` and call it from a loop.
- Add a docstring and three asserts to one of your functions.

## My notes

TODO: Summarise this topic in your own words. Record what confused you and how you resolved it.

- [ ] I can explain this topic without looking at my notes.
- [ ] I ran and modified `examples.py`.
- [ ] I completed the practice tasks.

---

[← Dictionaries](../08-Dictionaries/README.md) · [Object-Oriented Programming →](../10-OOP/README.md)
