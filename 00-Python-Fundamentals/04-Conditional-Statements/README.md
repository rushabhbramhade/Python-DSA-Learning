# 04 — Conditional Statements

[← Back to Python Fundamentals](../README.md)

Conditionals let a program choose between paths. Python uses `if`, `elif` and `else`, and treats many values as true or false through truthiness.

## What you should learn

- The `if`/`elif`/`else` syntax
- How indentation defines blocks
- Truthiness and falsy values
- Chained comparisons and the conditional expression
- When to use guard clauses

## Key concepts

### Basic form

```python
score = 82

if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
else:
    grade = "C"

print(grade)
```

Only the first matching branch runs. The colon and indentation are required.

### Truthiness

These values are falsy:

```python
False, None, 0, 0.0, "", [], {}, set()
```

Everything else is truthy. So `if items:` is a Pythonic way to check for a non-empty list.

### Conditional expression

```python
status = "adult" if age >= 18 else "minor"
```

Use it for short choices. For longer logic, a normal `if` is easier to read.

### Guard clauses

Instead of nesting deeply, handle invalid cases first and return early:

```python
def divide(a, b):
    if b == 0:
        return None
    return a / b
```

### Comparing values

Use `==` for values and `is` for `None`. Do not write `if x == True:`; write `if x:`.

## Example

Open [`examples.py`](examples.py), predict the output, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Forgetting the colon at the end of the condition.
- Mixing indentation levels or using tabs and spaces together.
- Using `if x = 5:` instead of `if x == 5:`.
- Writing `if x == True` when `if x` is enough.

## Practice

- Classify a number as positive, negative or zero.
- Check whether a year is a leap year.
- Ask for a score and print a grade using `elif`.
- Rewrite a nested `if` using guard clauses.

## My notes

TODO: Summarise this topic in your own words. Record what confused you and how you resolved it.

- [ ] I can explain this topic without looking at my notes.
- [ ] I ran and modified `examples.py`.
- [ ] I completed the practice tasks.

---

[← Operators](../03-Operators/README.md) · [Loops →](../05-Loops/README.md)
