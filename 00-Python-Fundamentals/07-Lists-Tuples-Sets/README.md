# 07 — Lists, Tuples and Sets

[← Back to Python Fundamentals](../README.md)

Python has three core collection types with different trade-offs: lists are ordered and mutable, tuples are ordered and immutable, sets are unordered and keep unique values.

## What you should learn

- Creating, indexing and slicing lists
- Adding, removing and sorting list items
- Tuple unpacking and when to use tuples
- Set operations and membership speed
- How aliasing and copying work

## Key concepts

### Lists

```python
scores = [90, 85, 77]
scores.append(95)        # add to the end
scores.insert(0, 60)     # insert at index 0
scores.remove(85)        # remove first matching value
last = scores.pop()      # remove and return the last item
scores.sort()            # in place, ascending
scores.sort(reverse=True)
```

Lists can hold mixed types, but keeping one type is usually clearer.

### Copying and aliasing

```python
a = [1, 2, 3]
b = a          # same list, two names
c = a.copy()   # shallow copy
a.append(4)
print(b)       # [1, 2, 3, 4]
print(c)       # [1, 2, 3]
```

### Tuples

```python
point = (3, 4)
x, y = point          # unpacking
print(point[0])
```

Tuples are immutable, so they can be used as dictionary keys and signal that a record should not change. A single-item tuple needs a comma: `(5,)`.

### Sets

```python
a = {1, 2, 3}
b = {3, 4}
print(a | b)   # union
print(a & b)   # intersection
print(a - b)   # difference
```

Sets remove duplicates and give average O(1) membership checks. They are unordered, so do not rely on position.

### Choosing

- Need order and changes? List.
- Need a fixed record? Tuple.
- Need uniqueness or fast membership? Set.
- Need key-value lookup? Dictionary (next module).

## Example

Open [`examples.py`](examples.py), predict the output, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Copying a list with `b = a` and then modifying both by accident.
- Writing a one-item tuple as `(5)` instead of `(5,)`.
- Trying to index a set: `my_set[0]` raises `TypeError`.
- Removing items from a list while looping over it.

## Practice

- Create a list of five numbers, sort it, and print the smallest and largest.
- Remove duplicates from a list using a set.
- Unpack a tuple containing a name and age.
- Find the common elements between two lists using sets.

## My notes

TODO: Summarise this topic in your own words. Record what confused you and how you resolved it.

- [ ] I can explain this topic without looking at my notes.
- [ ] I ran and modified `examples.py`.
- [ ] I completed the practice tasks.

---

[← Strings](../06-Strings/README.md) · [Dictionaries →](../08-Dictionaries/README.md)
