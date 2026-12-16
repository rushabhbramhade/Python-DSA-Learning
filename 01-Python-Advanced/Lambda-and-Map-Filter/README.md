# Lambda, Map and Filter

[← Back to Advanced Python](../README.md)

A lambda is a small anonymous function. `map` and `filter` apply a function to a sequence, but comprehensions are often easier to read.

## What you should learn

- Lambda syntax and its limits
- Using `map()` and `filter()`
- Sorting with a `key` function
- When a comprehension is clearer
- How laziness works in Python 3

## Key concepts

### Lambda syntax

```python
square = lambda x: x * x
print(square(5))   # 25
```

A lambda contains one expression and returns its value. It cannot contain statements, assignments or multiple lines.

PEP 8 says not to assign a lambda to a name; use `def` instead. Lambdas are useful as short throwaway arguments.

### map and filter

```python
numbers = [1, 2, 3, 4]

squared = list(map(lambda x: x * x, numbers))
evens = list(filter(lambda x: x % 2 == 0, numbers))
```

In Python 3, both return lazy iterators. Wrap them in `list()` to see all values.

The same result with comprehensions:

```python
squared = [x * x for x in numbers]
evens = [x for x in numbers if x % 2 == 0]
```

Most Python developers find the comprehension easier to read.

### Sorting with key

This is the most common real use of lambdas:

```python
words = ["banana", "kiwi", "apple"]
print(sorted(words, key=len))

people = [("Ana", 30), ("Bo", 25)]
print(sorted(people, key=lambda person: person[1]))
```

### reduce

```python
from functools import reduce

product = reduce(lambda a, b: a * b, [1, 2, 3, 4])   # 24
```

`reduce` is less readable than a loop for most beginners. Use it only when the operation is genuinely simple and familiar.

### Rule of thumb

- One short expression passed to another function: lambda is fine.
- Anything longer or reused: write a named function.
- Transforming a collection: prefer a comprehension.

## Example

Open [`examples.py`](examples.py), predict the output, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Assigning a lambda to a name; use `def` instead.
- Forgetting that `map` and `filter` return iterators in Python 3.
- Writing a lambda with side effects or complex logic.
- Using `reduce` where a simple loop is clearer.

## Practice

- Sort a list of tuples by the second element.
- Use `map` and `filter` to square the even numbers in a list.
- Rewrite the same pipeline with a comprehension and compare readability.
- Use `sorted(..., key=lambda ...)` on a list of dictionaries.

## My notes

TODO: Write your own summary. Note the situations where this feature helped and where it made the code harder to read.

- [ ] I can explain this topic without looking at my notes.
- [ ] I ran and modified the example.
- [ ] I completed the practice tasks.

---

[← Advanced Python](../README.md) · [DSA Fundamentals →](../../02-DSA-Fundamentals/README.md)
