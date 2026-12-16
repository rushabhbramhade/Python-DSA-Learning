# NumPy

[← Back to Python Libraries](../README.md)

NumPy provides the `ndarray`, a fast, fixed-type multidimensional array. Most of its speed comes from performing operations on whole arrays in compiled code instead of looping in Python.

## What you should learn

- Creating arrays and inspecting shape, size and dtype
- Indexing, slicing and boolean masks
- Vectorised arithmetic and broadcasting
- Aggregations along an axis
- Random number generation and reproducibility

## Key concepts

### Arrays

```python
import numpy as np

numbers = np.array([1, 2, 3, 4])
matrix = np.array([[1, 2], [3, 4]])

print(numbers.shape)   # (4,)
print(matrix.shape)    # (2, 2)
print(numbers.dtype)   # int64 (platform dependent)
```

A NumPy array has one dtype, which is why operations are fast. A Python list can mix types and stores references.

### Vectorisation

```python
numbers = np.array([1, 2, 3, 4])
print(numbers * 2)          # [2 4 6 8]
print(numbers + numbers)    # [2 4 6 8]
```

The loop happens in compiled code. Avoid writing a Python `for` loop over array elements unless the operation is genuinely sequential.

### Indexing and masks

```python
matrix[0, 1]          # row 0, column 1
numbers[1:3]          # slice
numbers[numbers > 2]  # boolean mask: [3, 4]
```

### Broadcasting

Shapes are compared from the right. Dimensions of size 1 stretch to match.

```python
matrix = np.array([[1, 2, 3], [4, 5, 6]])
row = np.array([10, 20, 30])
print(matrix + row)   # row is added to each row
```

### Aggregations

```python
matrix.sum()          # all values
matrix.sum(axis=0)    # sum each column
matrix.mean(axis=1)   # mean of each row
```

`axis=0` moves down the rows (produces one value per column); `axis=1` moves across the columns (one value per row).

### Random numbers

```python
rng = np.random.default_rng(seed=42)
rng.integers(0, 10, size=5)
```

Use a seeded generator when results must be reproducible.

## Example

Open [`examples.py`](examples.py), install the dependency, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Looping over a NumPy array in Python instead of vectorising.
- Confusing `axis=0` and `axis=1`.
- Assuming slicing returns a copy; it returns a view.
- Using `np.random.seed` and global state when a local generator is clearer.
- Ignoring dtype, which can silently truncate values.

## Practice

- Create a 4×4 array of random integers and print row and column sums.
- Normalise an array to the range 0–1.
- Use a boolean mask to replace negative values with 0.
- Compare the runtime of a Python loop and a vectorised operation.

## My notes

TODO: Write a short summary of the API you used most and one thing that surprised you.

- [ ] I installed the library and imported it successfully.
- [ ] I ran and modified the example.
- [ ] I completed the practice tasks.
- [ ] I can explain when to use this library.

---

[← Python Libraries](../README.md) · [Practice Exercises →](../../06-Practice-Exercises/README.md)
