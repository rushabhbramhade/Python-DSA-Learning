# Iterators and Generators

[← Back to Advanced Python](../README.md)

An iterator produces values one at a time. A generator is the easiest way to create one, and it lets a program process data that is too large to fit in memory.

## What you should learn

- The difference between an iterable and an iterator
- How `iter()` and `next()` work
- How `yield` pauses and resumes a function
- Generator expressions and lazy pipelines
- When a generator is the wrong choice

## Key concepts

### Iterable vs iterator

An **iterable** is something you can loop over: a list, string, dictionary or file. An **iterator** is the object that tracks the current position.

```python
numbers = [1, 2, 3]
it = iter(numbers)
print(next(it))   # 1
print(next(it))   # 2
print(next(it))   # 3
# next(it) now raises StopIteration
```

A `for` loop calls `iter()` once and `next()` until `StopIteration`.

### Generator functions

A function with `yield` returns a generator. It does not run immediately; it runs until the next `yield` each time a value is requested.

```python
def countdown(n):
    while n > 0:
        yield n
        n -= 1

for value in countdown(3):
    print(value)   # 3, 2, 1
```

The function's local state is preserved between calls. That is how it remembers `n`.

### Generator expressions

```python
squares = (x * x for x in range(5))
print(next(squares))   # 0
print(sum(squares))    # 30 (1 + 4 + 9 + 16)
```

The parentheses make a lazy generator. A list comprehension computes everything immediately.

### Lazy pipelines

```python
def read_lines(path):
    with open(path, encoding="utf-8") as file:
        for line in file:
            yield line.rstrip()

lines = read_lines("notes.txt")
long_lines = (line for line in lines if len(line) > 40)
```

Only one line is in memory at a time. This is the main reason generators matter.

### Infinite sequences

```python
def natural_numbers():
    n = 1
    while True:
        yield n
        n += 1
```

Combine with `itertools.islice` to take a finite part.

### Important limitation

A generator can be consumed only once. After it is exhausted, looping again yields nothing. Convert it to a list if you need to reuse the values.

## Example

Open [`examples.py`](examples.py), predict the output, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Trying to loop over a generator twice; it is already exhausted.
- Using `return` inside a generator instead of `yield`.
- Building a full list when a lazy generator would use less memory.
- Assuming a generator runs when it is created; it runs when consumed.

## Practice

- Write a generator that yields the even numbers up to `n`.
- Read a file line by line with a generator and count long lines.
- Compare the memory of a list and a generator with `sys.getsizeof`.
- Use `itertools.islice` to take the first five values of an infinite generator.

## My notes

TODO: Write your own summary. Note the situations where this feature helped and where it made the code harder to read.

- [ ] I can explain this topic without looking at my notes.
- [ ] I ran and modified the example.
- [ ] I completed the practice tasks.

---

[← Advanced Python](../README.md) · [DSA Fundamentals →](../../02-DSA-Fundamentals/README.md)
