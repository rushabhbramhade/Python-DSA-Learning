# Python — Foundations

## What is Python?

Python is a popular, high-level programming language used to give instructions to computers so they can perform tasks.

Think of Python as a language that helps you communicate with a computer. You write instructions, and the computer executes them.

## A simple example

Suppose you want a computer to add two numbers.

```python
a = 10
b = 20
result = a + b
print(result)
```

Output:

```
30
```

Here:
- `a = 10` stores the number 10.
- `b = 20` stores the number 20.
- `a + b` adds the numbers.
- `print()` displays the result.

## Core building blocks

### Variables and data types

A variable is a name that stores a value.

```python
name = "Rushabh"     # str
age = 25             # int
height = 5.9         # float
is_student = True    # bool
```

### Core data structures

| Structure | Written as | Use it for | Example |
|-----------|------------|------------|---------|
| List | `[1, 2, 3]` | Ordered, changeable collection | `scores = [90, 85, 77]` |
| Tuple | `(1, 2, 3)` | Ordered, unchangeable collection | `point = (3, 4)` |
| Set | `{1, 2, 3}` | Unique, unordered items | `ids = {1, 2, 2, 3}` → `{1, 2, 3}` |
| Dictionary | `{"a": 1}` | Key → value lookup | `user = {"name": "Rushabh", "age": 25}` |

### Control flow

```python
if age >= 18:
    print("Adult")
else:
    print("Minor")

for score in scores:
    print(score)

count = 0
while count < 3:
    count += 1
```

### Functions

A function groups reusable logic under one name.

```python
def add(a, b):
    return a + b

print(add(10, 20))  # 30
```

## What is Python used for?

1. **Data Science** — Analyse data, create charts and find useful patterns.
2. **Artificial Intelligence and Machine Learning** — Build systems that learn from data and make predictions.
3. **Web Development** — Build website backends and APIs.
4. **Automation** — Automate repetitive tasks such as file handling and data processing.

## Mental model

```
value  →  stored in  →  variable
variable  →  grouped in  →  data structure
data structure  →  processed by  →  control flow / functions
functions  →  combined into  →  programs
```

Everything you write in Python is just one of these pieces, arranged in a sensible order.
