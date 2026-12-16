# 11 — File Handling

[← Back to Python Fundamentals](../README.md)

Programs need to persist data beyond a single run. This module covers reading and writing text files safely, working with paths, and handling CSV data.

## What you should learn

- Opening files and the available modes
- Why the `with` statement is required
- Reading line by line and writing text
- Encoding and paths with `pathlib`
- Reading and writing CSV files

## Key concepts

### Opening a file

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()
```

Modes:

| Mode | Meaning |
|------|---------|
| `"r"` | read (default), error if missing |
| `"w"` | write, truncates existing content |
| `"a"` | append |
| `"x"` | create, error if it exists |
| `"rb"` / `"wb"` | binary read/write |

Always pass `encoding="utf-8"` for text files. The `with` block closes the file even if an error occurs.

### Reading patterns

```python
with open("data.txt", encoding="utf-8") as file:
    for line in file:
        print(line.rstrip())
```

Iterating is memory-friendly for large files. `read()` loads everything at once.

### Writing

```python
with open("output.txt", "w", encoding="utf-8") as file:
    file.write("first line\n")
    file.write("second line\n")
```

`write()` does not add a newline automatically.

### Paths

```python
from pathlib import Path

path = Path(__file__).with_name("data.txt")
print(path.exists())
```

`pathlib` avoids fragile string concatenation and works across operating systems.

### CSV

```python
import csv

with open("scores.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        print(row["name"], row["score"])
```

Use the `csv` module rather than splitting on commas; quoted fields and newlines make manual parsing unreliable.

## Example

Open [`examples.py`](examples.py), predict the output, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Opening a file with `"w"` and accidentally erasing its content.
- Forgetting `encoding="utf-8"`, causing errors with non-English text.
- Not closing the file; use `with` instead of manual `close()`.
- Splitting CSV lines on commas instead of using the `csv` module.

## Practice

- Write three lines to a file, then read and print them.
- Count the number of lines and words in a text file.
- Append a timestamped line to a log file.
- Read a CSV of names and scores and print the average score.

## My notes

TODO: Summarise this topic in your own words. Record what confused you and how you resolved it.

- [ ] I can explain this topic without looking at my notes.
- [ ] I ran and modified `examples.py`.
- [ ] I completed the practice tasks.

---

[← Object-Oriented Programming](../10-OOP/README.md) · [Exception Handling →](../12-Exception-Handling/README.md)
