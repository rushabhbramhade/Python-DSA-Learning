# 02 — Arrays

[← Back to DSA Fundamentals](../README.md)

An array stores elements in contiguous memory, so any element can be reached by index in constant time. Python's list is a dynamic array that grows automatically.

## What you should learn

- Indexing, traversal and updating
- Why append is amortised O(1)
- Why inserting or deleting in the middle is O(n)
- Two-dimensional arrays and nested lists
- When to use a Python list versus another structure

## Key concepts

### Core operations

```python
numbers = [10, 20, 30, 40]

print(numbers[0])      # 10, O(1)
numbers[1] = 25        # update, O(1)
print(len(numbers))    # 4
numbers.append(50)     # add at the end, amortised O(1)
numbers.insert(1, 15)  # shift elements right, O(n)
numbers.remove(30)     # find and shift, O(n)
```

### Traversal

```python
for number in numbers:
    print(number)

for index in range(len(numbers)):
    print(index, numbers[index])
```

Prefer direct iteration unless the index is needed. Use `enumerate()` when both are needed.

### Dynamic arrays

A Python list stores references to objects and keeps extra capacity. When it fills up, Python allocates a larger block and copies the references. That resize is O(n), but it happens rarely, so appends are amortised O(1).

### Two-dimensional lists

```python
grid = [
    [1, 2, 3],
    [4, 5, 6],
]

print(grid[1][2])   # 6
```

Create rows separately:

```python
rows, cols = 3, 4
grid = [[0] * cols for _ in range(rows)]
```

`[[0] * cols] * rows` shares the same row objects, so changing one cell changes every row.

### Searching

Linear search is O(n). If the array is sorted, binary search is O(log n).

### When an array is a good choice

- You need fast access by position.
- You mostly add and remove at the end.
- You want cache-friendly sequential iteration.
- You know the data will be traversed often.

## Complexity

| Operation | Time | Why |
|-----------|------|-----|
| Access by index | O(1) | Direct address calculation |
| Update by index | O(1) | Same location |
| Search (unsorted) | O(n) | May inspect every element |
| Append | Amortised O(1) | Occasional resize is spread out |
| Insert/delete at position i | O(n) | Elements must shift |
| Traverse | O(n) | Visits every element |
| Copy/slice | O(k) | Copies k elements |
| Space | O(n) | Stores n references plus capacity |

Python lists store references, so the memory of the objects themselves is separate.

## Example

Open [`examples.py`](examples.py), run it, then change the tests:

```bash
python3 examples.py
```

## Common mistakes

- Using `pop(0)` expecting O(1); removing from the front shifts every element.
- Creating a 2D list with `[[0] * cols] * rows`, which shares rows.
- Inserting into the middle of a large list in a hot loop.
- Forgetting that slicing creates a copy and uses extra memory.

## Practice

- Find the second largest element in one pass.
- Rotate a list left by k positions.
- Merge two sorted lists into one sorted list.
- Measure the time of 10,000 appends and 10,000 inserts at index 0.

## My notes

TODO: Summarise this topic in your own words. Include the operations you implemented, their complexity, and one problem where the structure was the right choice.

- [ ] I can implement the core operations without notes.
- [ ] I can state the complexity of each operation.
- [ ] I completed the practice tasks.
- [ ] I can explain when to use Python's built-in alternative instead.

---

[← Complexity Analysis](../01-Complexity-Analysis/README.md) · [Strings →](../03-Strings/README.md)
