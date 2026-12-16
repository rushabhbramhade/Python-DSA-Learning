"""NumPy basics: arrays, shapes, vectorisation and aggregation."""

import numpy as np

numbers = np.array([1, 2, 3, 4, 5])
print("array:", numbers)
print("shape:", numbers.shape)
print("dtype:", numbers.dtype)

print("double:", numbers * 2)
print("squared:", numbers ** 2)
print("sum:", numbers.sum())
print("mean:", numbers.mean())

matrix = np.array([[1, 2, 3], [4, 5, 6]])
print("matrix shape:", matrix.shape)
print("column sums:", matrix.sum(axis=0))
print("row means:", matrix.mean(axis=1))

print("first row, second column:", matrix[0, 1])
print("values above 3:", numbers[numbers > 3])

row = np.array([10, 20, 30])
print("broadcast add:", matrix + row)

rng = np.random.default_rng(seed=42)
sample = rng.integers(1, 100, size=5)
print("random sample:", sample)

assert numbers.shape == (5,)
assert numbers.sum() == 15
assert list(matrix.sum(axis=0)) == [5, 7, 9]
assert list(numbers[numbers > 3]) == [4, 5]

# TODO: create a 3x3 array and normalise each column to mean 0.
