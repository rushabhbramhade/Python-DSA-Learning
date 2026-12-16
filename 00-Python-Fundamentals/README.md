# 00 — Python Fundamentals

[← Back to repository README](../README.md) · [Roadmap](../ROADMAP.md) · [Progress](../PROGRESS.md)

This section builds the base of everything else. The goal is not to memorise syntax, but to become comfortable reading, writing and debugging small Python programs.

## Modules

| # | Topic | What it covers |
|---|-------|----------------|
| 01 | [Introduction](01-Introduction/README.md) | Installing Python, running scripts, `print()`, comments, errors |
| 02 | [Variables and Data Types](02-Variables-and-Datatypes/README.md) | Names, types, conversion, `input()` |
| 03 | [Operators](03-Operators/README.md) | Arithmetic, comparison, logical, membership, precedence |
| 04 | [Conditional Statements](04-Conditional-Statements/README.md) | `if`/`elif`/`else`, truthiness, guard clauses |
| 05 | [Loops](05-Loops/README.md) | `for`, `while`, `range`, `break`, `continue` |
| 06 | [Strings](06-Strings/README.md) | Indexing, slicing, methods, formatting |
| 07 | [Lists, Tuples and Sets](07-Lists-Tuples-Sets/README.md) | Mutable vs immutable collections, set operations |
| 08 | [Dictionaries](08-Dictionaries/README.md) | Key-value data, iteration, frequency counting |
| 09 | [Functions](09-Functions/README.md) | Parameters, return values, scope, docstrings |
| 10 | [Object-Oriented Programming](10-OOP/README.md) | Classes, objects, inheritance, dunder methods |
| 11 | [File Handling](11-File-Handling/README.md) | Reading, writing, `with`, `pathlib`, CSV |
| 12 | [Exception Handling](12-Exception-Handling/README.md) | `try`/`except`, raising errors, custom exceptions |
| 13 | [Modules and Packages](13-Modules-and-Packages/README.md) | Imports, `__name__`, `pip`, project layout |

## How to study a module

1. Read the README once without trying to memorise anything.
2. Open `examples.py`, predict the output, then run it.
3. Change one thing at a time and observe what happens.
4. Do the practice tasks in a new file.
5. Write your own summary in the `My notes` section.
6. Tick the module in `PROGRESS.md`.

```bash
cd 00-Python-Fundamentals/01-Introduction
python3 examples.py
```

## Suggested order

Follow the numbers. Later modules assume the earlier ones: loops need conditionals, functions need variables, OOP needs functions, and file handling needs exceptions.

## What "done" looks like

- You can write a 30-line program without copying from a tutorial.
- You can explain the difference between a list, tuple, set and dictionary.
- You can read an error message and find the line that caused it.
- You can break a problem into small functions.

## Next section

[01 — Advanced Python →](../01-Python-Advanced/README.md)
