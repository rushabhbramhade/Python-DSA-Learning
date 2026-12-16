# 01 — Introduction to Python

[← Back to Python Fundamentals](../README.md)

Python is a high-level, interpreted programming language known for readable syntax and a large standard library. This module covers what Python is, how to run it, and how to read your first error messages.

## What you should learn

- What Python is and where it is used
- How to check the installed version
- The difference between the REPL and a script
- How to print output and write comments
- How to read a simple traceback

## Key concepts

### Running Python

Check the version:

```bash
python3 --version
```

Open the interactive shell (REPL):

```bash
python3
```

Inside it, Python evaluates each line immediately. Exit with `exit()` or `Ctrl+D`.

A script is a `.py` file that runs from top to bottom:

```bash
python3 examples.py
```

On Windows the command is often `python` or `py` instead of `python3`.

### Printing and comments

```python
print("Hello, world!")
print("Two plus three is", 2 + 3)   # commas add a space
# This is a comment. Python ignores it.
```

`print()` is a function. It converts its arguments to text and writes them to the terminal.

### Errors are part of learning

```python
print("hello" + 5)
```

This raises `TypeError: can only concatenate str (not "int") to str`. Read the last line first: it names the error. The line above it shows where the error happened.

### Indentation matters

Python uses indentation to group code. A consistent four spaces is the standard. Mixing tabs and spaces causes `IndentationError`.

## Example

Open [`examples.py`](examples.py), predict the output, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Typing `python` when only `python3` is installed (or the reverse on Windows).
- Forgetting quotes around text: `print(hello)` looks for a variable named `hello`.
- Copying code without running it, so typos stay hidden.
- Ignoring the last line of a traceback, which usually contains the real error.

## Practice

- Print your name and age on one line.
- Print a three-line poem using three `print()` calls.
- Remove a closing quote on purpose, run the file, and read the error.
- Write one comment above each `print()` explaining what it does.

## My notes

TODO: Summarise this topic in your own words. Record what confused you and how you resolved it.

- [ ] I can explain this topic without looking at my notes.
- [ ] I ran and modified `examples.py`.
- [ ] I completed the practice tasks.

---

[← Python Fundamentals](../README.md) · [Variables and Data Types →](../02-Variables-and-Datatypes/README.md)
