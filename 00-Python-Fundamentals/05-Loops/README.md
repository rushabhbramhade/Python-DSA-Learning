# 05 — Loops

[← Back to Python Fundamentals](../README.md)

Loops repeat work. `for` iterates over a sequence, while `while` repeats until a condition becomes false. Most data processing is a loop plus an accumulator.

## What you should learn

- `for` loops over lists, strings and `range()`
- `while` loops and how to avoid infinite loops
- `break`, `continue` and the loop `else`
- `enumerate()` and `zip()`
- The accumulator pattern

## Key concepts

### for loops

```python
for i in range(5):        # 0, 1, 2, 3, 4
    print(i)

for ch in "abc":
    print(ch)

for name in ["Ana", "Bo"]:
    print(name)
```

`range(start, stop, step)` excludes `stop`.

### while loops

```python
count = 3
while count > 0:
    print(count)
    count -= 1
```

The condition must eventually become false. Forgetting to update the variable creates an infinite loop.

### break and continue

```python
for n in range(10):
    if n == 3:
        continue   # skip this iteration
    if n == 7:
        break      # leave the loop
    print(n)
```

### enumerate and zip

```python
names = ["Ana", "Bo"]
for index, name in enumerate(names):
    print(index, name)

for name, score in zip(names, [90, 85]):
    print(name, score)
```

### Accumulator pattern

```python
total = 0
for n in [1, 2, 3, 4]:
    total += n
print(total)
```

The same pattern counts, builds a list, or finds a maximum.

## Example

Open [`examples.py`](examples.py), predict the output, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Forgetting to update the `while` condition, causing an infinite loop.
- Off-by-one errors: `range(1, 5)` stops at 4.
- Modifying a list while iterating over it.
- Using `break` when `continue` was intended.

## Practice

- Print the multiplication table of a number.
- Sum all even numbers from 1 to 100.
- Print a countdown using `while`, then the same countdown with `for`.
- Find the largest number in a list without using `max()`.

## My notes

TODO: Summarise this topic in your own words. Record what confused you and how you resolved it.

- [ ] I can explain this topic without looking at my notes.
- [ ] I ran and modified `examples.py`.
- [ ] I completed the practice tasks.

---

[← Conditional Statements](../04-Conditional-Statements/README.md) · [Strings →](../06-Strings/README.md)
