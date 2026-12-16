# 08 — Dictionaries

[← Back to Python Fundamentals](../README.md)

A dictionary stores key-value pairs and gives average O(1) lookup by key. It is the workhorse for counting, grouping and representing structured records.

## What you should learn

- Creating and accessing dictionaries
- The difference between `[]` and `get()`
- Adding, updating and deleting keys
- Iterating over keys, values and items
- Frequency counting and nested dictionaries

## Key concepts

### Basics

```python
student = {"name": "Ana", "age": 21, "score": 90}
print(student["name"])
print(student.get("email", "not provided"))
```

`student["email"]` raises `KeyError` when the key is missing. `get()` returns a default instead.

### Add, update, delete

```python
student["email"] = "ana@example.com"
student["age"] = 22
del student["score"]
email = student.pop("email", None)
```

Keys must be hashable: strings, numbers and tuples are fine; lists are not.

### Iteration

```python
for key in student:
    print(key)

for value in student.values():
    print(value)

for key, value in student.items():
    print(key, value)
```

### Frequency counting

```python
counts = {}
for word in ["a", "b", "a"]:
    counts[word] = counts.get(word, 0) + 1
```

`collections.Counter` does the same in one line when the standard library is allowed.

### Nested dictionaries

```python
users = {
    "ana": {"age": 21, "active": True},
    "bo": {"age": 19, "active": False},
}
print(users["ana"]["age"])
```

Since Python 3.7, dictionaries keep insertion order, but they are still accessed by key, not position.

## Example

Open [`examples.py`](examples.py), predict the output, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Using `d[key]` for a key that may not exist, causing `KeyError`.
- Assuming a dictionary is sorted; use `sorted(d.items())` when needed.
- Using a list as a dictionary key.
- Modifying a dictionary while iterating over it.

## Practice

- Count how often each word appears in a sentence.
- Build a dictionary of student names and scores, then print the highest scorer.
- Merge two dictionaries and sum the values of shared keys.
- Create a nested dictionary for two users and print one field from each.

## My notes

TODO: Summarise this topic in your own words. Record what confused you and how you resolved it.

- [ ] I can explain this topic without looking at my notes.
- [ ] I ran and modified `examples.py`.
- [ ] I completed the practice tasks.

---

[← Lists, Tuples and Sets](../07-Lists-Tuples-Sets/README.md) · [Functions →](../09-Functions/README.md)
