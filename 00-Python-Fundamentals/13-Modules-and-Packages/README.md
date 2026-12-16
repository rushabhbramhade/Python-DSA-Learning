# 13 — Modules and Packages

[← Back to Python Fundamentals](../README.md)

A module is a Python file; a package is a folder of modules. Splitting code into modules keeps programs readable and lets you reuse the standard library and third-party packages.

## What you should learn

- Importing modules and specific names
- The `if __name__ == "__main__"` guard
- Creating and importing your own module
- Installing packages with `pip`
- A sensible project layout

## Key concepts

### Importing

```python
import math
print(math.sqrt(16))

from math import sqrt, pi
print(sqrt(25))

import datetime as dt
print(dt.date.today())
```

Prefer explicit imports. `from module import *` pollutes the namespace and hides where names come from.

### The main guard

```python
def main():
    print("running")

if __name__ == "__main__":
    main()
```

When a file is run directly, `__name__` is `"__main__"`. When it is imported, `__name__` is the module name. The guard prevents side effects on import.

### Your own module

`greetings.py`:

```python
def hello(name):
    return f"Hello, {name}!"
```

`examples.py`:

```python
import greetings
print(greetings.hello("Ana"))
```

The files must be in the same directory, or the directory must be on `sys.path`.

### Packages

A package is a directory with an `__init__.py` file (namespace packages work without it in Python 3.3+, but an explicit `__init__.py` is clearer for beginners).

```
my_project/
├── main.py
└── utils/
    ├── __init__.py
    └── text.py
```

```python
from utils.text import clean
```

### pip and requirements

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
python3 -m pip install requests
python3 -m pip freeze > requirements.txt
```

Install from a requirements file:

```bash
python3 -m pip install -r requirements.txt
```

### Useful standard-library modules

`math`, `random`, `datetime`, `pathlib`, `collections`, `itertools`, `json`, `csv`, `re`, `sys`, `os`.

## Example

Open [`examples.py`](examples.py), predict the output, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Naming a file after a standard module, such as `random.py`, which shadows it.
- Running `pip` instead of `python3 -m pip`, which may install into another interpreter.
- Forgetting the `__main__` guard, so importing a module runs its code.
- Committing the virtual environment folder to Git.

## Practice

- Create a `math_helpers.py` module with two functions and import it.
- Add a `main()` function and a `__main__` guard to the module.
- Use three different standard-library modules in one script.
- Create a virtual environment, install one package, and freeze it.

## My notes

TODO: Summarise this topic in your own words. Record what confused you and how you resolved it.

- [ ] I can explain this topic without looking at my notes.
- [ ] I ran and modified `examples.py`.
- [ ] I completed the practice tasks.

---

[← Exception Handling](../12-Exception-Handling/README.md) · [Advanced Python →](../../01-Python-Advanced/README.md)
