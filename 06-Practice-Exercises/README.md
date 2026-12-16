# 06 — Practice Exercises

[← Back to repository README](../README.md) · [Roadmap](../ROADMAP.md) · [Progress](../PROGRESS.md)

Reading notes is not practice. This section contains a small, curated set of exercises for each stage. Solve them in this repository, then solve related problems in the [LeetCode repository](https://github.com/rushabhbramhade/LeetCode).

## Sections

| Folder | Level | Focus |
|--------|-------|-------|
| [Python-Basics](Python-Basics/README.md) | Beginner | Syntax, collections, loops, functions |
| [Python-Intermediate](Python-Intermediate/README.md) | Intermediate | Files, OOP, generators, decorators, modules |
| [DSA-Exercises](DSA-Exercises/README.md) | Intermediate | Data structures, searching, sorting, recursion, graphs |

## How to record a solution

1. Create a file named after the exercise, for example `01_temperature_converter.py`.
2. Put the exercise statement in a comment at the top.
3. Write the solution yourself.
4. Add at least three tests, including one edge case.
5. Add a short note at the bottom: what was hard, and what you would change.

Example structure:

```python
"""Exercise: Temperature converter.

Convert Celsius to Fahrenheit and back.
"""


def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


if __name__ == "__main__":
    assert celsius_to_fahrenheit(0) == 32
    assert celsius_to_fahrenheit(100) == 212
    assert round(fahrenheit_to_celsius(32), 2) == 0
    print("All checks passed")
```

## Rules

- Do not copy a solution from the internet or from another repository.
- If you get stuck for more than 30 minutes, read a hint, close it, and try again.
- Keep failed attempts in a `notes` comment instead of deleting them.
- Prefer a clear solution over a clever one.
- Revisit one old exercise each week.

## Definition of done

- [ ] The program runs without errors.
- [ ] It handles empty or invalid input where relevant.
- [ ] It has at least three tests.
- [ ] I can explain every line.
- [ ] I wrote a short reflection.
