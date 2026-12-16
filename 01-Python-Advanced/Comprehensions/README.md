# Comprehensions

[← Back to Advanced Python](../README.md)

Comprehensions build a list, set, dictionary or generator from an iterable in a single expression. Used well, they replace several lines of loop with one readable line.

## What you should learn

- List, set, dictionary and generator comprehensions
- Filtering with `if`
- Conditional expressions inside a comprehension
- Nested comprehensions and flattening
- When a normal loop is more readable

## Key concepts

### List comprehension

```python
squares = [x * x for x in range(6)]
# [0, 1, 4, 9, 16, 25]
```

The equivalent loop appends to an empty list. The comprehension is shorter because the result is the point.

### Filtering

```python
evens = [x for x in range(10) if x % 2 == 0]
words = [word for word in text.split() if len(word) > 4]
```

The `if` at the end keeps only matching items.

### Conditional expression

```python
labels = ["even" if x % 2 == 0 else "odd" for x in range(4)]
```

This is different from filtering: every item produces a value.

### Set and dictionary comprehensions

```python
unique_lengths = {len(word) for word in ["a", "bb", "cc"]}

squares = {x: x * x for x in range(5)}
```

### Generator comprehension

```python
total = sum(x * x for x in range(1000))
```

No square brackets, so values are produced lazily and memory stays low.

### Nested comprehensions

```python
matrix = [[1, 2], [3, 4]]
flat = [value for row in matrix for value in row]
```

The order matches nested loops: first `for row`, then `for value`. A comprehension with more than two `for` clauses is usually harder to read than a loop.

### Readability first

```python
# Hard to read
result = [f(x) for x in data if p1(x) if p2(x) if p3(x)]

# Easier
result = []
for x in data:
    if p1(x) and p2(x) and p3(x):
        result.append(f(x))
```

Use a comprehension when it reads like a sentence. Otherwise use a loop.

## Example

Open [`examples.py`](examples.py), predict the output, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Confusing a filter (`if` at the end) with a conditional expression.
- Nesting too many loops, making the line unreadable.
- Using a comprehension only for side effects; use a loop instead.
- Assuming a generator comprehension is reusable.

## Practice

- Build a list of squares for even numbers only.
- Build a dictionary of word lengths from a sentence.
- Flatten a 2D list with a nested comprehension.
- Rewrite a comprehension as a loop and decide which is clearer.

## My notes

TODO: Write your own summary. Note the situations where this feature helped and where it made the code harder to read.

- [ ] I can explain this topic without looking at my notes.
- [ ] I ran and modified the example.
- [ ] I completed the practice tasks.

---

[← Advanced Python](../README.md) · [DSA Fundamentals →](../../02-DSA-Fundamentals/README.md)
