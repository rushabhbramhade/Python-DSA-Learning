# 02 — Variables and Data Types

[← Back to Python Fundamentals](../README.md)

A variable is a name bound to a value. Python figures out the type from the value, so understanding types is the key to predicting how operations behave.

## What you should learn

- How assignment and naming work
- The core built-in types: `int`, `float`, `str`, `bool`, `None`
- How to inspect a type with `type()`
- How to convert between types
- Why `input()` always returns a string

## Key concepts

### Assignment

```python
name = "Rushabh"
age = 20
height = 5.9
is_online = True
nothing = None
```

The `=` sign binds the name on the left to the object on the right. It is not a mathematical equation.

### Types

| Type | Example | Used for |
|------|---------|----------|
| `int` | `42` | Whole numbers |
| `float` | `3.14` | Decimal numbers |
| `str` | `"hello"` | Text |
| `bool` | `True`, `False` | Conditions |
| `NoneType` | `None` | "No value yet" |

```python
print(type(42))        # <class 'int'>
print(type(3.14))      # <class 'float'>
print(type("hello"))   # <class 'str'>
```

### Conversion

```python
int("10")      # 10
float("2.5")   # 2.5
str(99)        # "99"
bool(0)        # False
bool("")       # False
bool("0")      # True  (non-empty string)
```

`int("hello")` raises `ValueError` because the text is not a number.

### Input

```python
age = input("Your age: ")   # always a str
age = int(age)              # convert before arithmetic
```

### Naming rules

- Use `snake_case`: `total_score`, not `TotalScore`.
- Start with a letter or underscore, never a digit.
- Names are case-sensitive: `age` and `Age` are different.
- Avoid shadowing built-ins such as `list`, `dict` or `sum`.

## Example

Open [`examples.py`](examples.py), predict the output, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Writing `1,000` instead of `1000` (it creates a tuple).
- Using `=` in a comparison; comparison uses `==`.
- Doing arithmetic directly on `input()` without converting it.
- Naming a variable `list` or `sum`, which hides the built-in function.

## Practice

- Create variables for your name, age and height and print them with `type()`.
- Ask for two numbers with `input()`, convert them, and print their sum.
- Try `int("3.5")` and explain the error. Then fix it with `float()`.
- Swap two variables without using a third variable.

## My notes

TODO: Summarise this topic in your own words. Record what confused you and how you resolved it.

- [ ] I can explain this topic without looking at my notes.
- [ ] I ran and modified `examples.py`.
- [ ] I completed the practice tasks.

---

[← Introduction to Python](../01-Introduction/README.md) · [Operators →](../03-Operators/README.md)
