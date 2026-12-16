# 03 — Operators

[← Back to Python Fundamentals](../README.md)

Operators combine values into expressions. Python groups them into arithmetic, comparison, logical, assignment, membership and identity operators, each with a precedence rule.

## What you should learn

- Arithmetic operators, including floor division and modulo
- Comparison and logical operators
- Membership and identity operators
- Assignment shortcuts
- How precedence and parentheses affect results

## Key concepts

### Arithmetic

```python
7 + 2    # 9
7 - 2    # 5
7 * 2    # 14
7 / 2    # 3.5   true division, always float
7 // 2   # 3     floor division
7 % 2    # 1     remainder
2 ** 3   # 8     power
```

Modulo is useful for even/odd checks and cyclic patterns: `n % 2 == 0`.

### Comparison

```python
3 == 3      # True
3 != 4      # True
3 < 4       # True
3 <= 3      # True
0 <= x <= 10  # chained comparison
```

### Logical

```python
True and False   # False
True or False    # True
not True         # False
```

`and` and `or` short-circuit: the right side is not evaluated when the result is already known. This is why `if user and user.is_active:` is safe.

### Membership and identity

```python
"a" in "cat"        # True
3 in [1, 2, 3]      # True
3 not in {1, 2}     # True

x is None           # identity: same object
x == None           # value comparison, avoid
```

Use `is` for `None`, `True` and `False`, not for numbers or strings.

### Precedence

`**` before `*`, `/`, `//`, `%`, then `+` and `-`, then comparisons, then `not`, `and`, `or`. When in doubt, add parentheses; they cost nothing and remove ambiguity.

## Example

Open [`examples.py`](examples.py), predict the output, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Expecting `7 / 2` to be `3`; true division returns `3.5`.
- Using `=` instead of `==` inside a condition.
- Assuming `and` returns a boolean; it returns one of its operands.
- Using `is` to compare numbers or strings instead of `==`.

## Practice

- Compute the area and perimeter of a rectangle from its sides.
- Check whether a number is even and divisible by 5.
- Predict the result of `not True or True and False`, then verify.
- Use `//` and `%` to convert a number of minutes into hours and minutes.

## My notes

TODO: Summarise this topic in your own words. Record what confused you and how you resolved it.

- [ ] I can explain this topic without looking at my notes.
- [ ] I ran and modified `examples.py`.
- [ ] I completed the practice tasks.

---

[← Variables and Data Types](../02-Variables-and-Datatypes/README.md) · [Conditional Statements →](../04-Conditional-Statements/README.md)
