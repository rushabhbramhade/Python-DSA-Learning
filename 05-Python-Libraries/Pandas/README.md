# Pandas

[← Back to Python Libraries](../README.md)

Pandas adds labelled tabular data with `Series` and `DataFrame`. It is the main tool for loading, cleaning, filtering, grouping and joining real datasets.

## What you should learn

- Series and DataFrame
- Reading and writing CSV files
- Selecting rows and columns
- Filtering and creating columns
- Grouping, aggregation and missing values

## Key concepts

### Series and DataFrame

```python
import pandas as pd

scores = pd.Series([90, 85, 77], index=["Ana", "Bo", "Cy"])
people = pd.DataFrame({
    "name": ["Ana", "Bo", "Cy"],
    "age": [21, 19, 35],
    "score": [90, 85, 77],
})
```

A DataFrame is a collection of columns sharing an index.

### Inspecting data

```python
df.head()
df.info()
df.describe()
df.shape
df.columns
```

Run these before doing anything else. They reveal types, missing values and ranges.

### Selecting

```python
df["name"]              # one column (Series)
df[["name", "score"]]   # several columns (DataFrame)
df.loc[0, "name"]       # label-based
df.iloc[0, 1]           # position-based
df[df["score"] > 80]    # boolean filter
```

### Creating columns

```python
df["passed"] = df["score"] >= 80
df["bonus"] = df["score"] * 0.1
```

### Grouping

```python
df.groupby("department")["salary"].mean()
df.groupby("department").agg({"salary": ["mean", "max"], "age": "median"})
```

`groupby` is split-apply-combine: split rows by key, apply an aggregation, combine the results.

### Missing values

```python
df.isna().sum()
df.dropna()
df["score"].fillna(df["score"].mean())
```

Decide whether to drop or fill based on why the data is missing. Do not silently fill everything with zero.

### Reading and writing

```python
df = pd.read_csv("data.csv")
df.to_csv("clean.csv", index=False)
```

`index=False` prevents an extra unnamed column in the output.

## Example

Open [`examples.py`](examples.py), install the dependency, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Modifying a slice and triggering `SettingWithCopyWarning`; use `.loc` or `.copy()`.
- Confusing `loc` (labels) with `iloc` (positions).
- Filling every missing value with zero without checking why it is missing.
- Forgetting `index=False` when writing a CSV.
- Using `inplace=True` everywhere instead of reassigning.

## Practice

- Load a CSV and print shape, dtypes and missing counts.
- Filter rows by two conditions.
- Create a derived column and group by a category.
- Handle missing values and save the cleaned data.

## My notes

TODO: Write a short summary of the API you used most and one thing that surprised you.

- [ ] I installed the library and imported it successfully.
- [ ] I ran and modified the example.
- [ ] I completed the practice tasks.
- [ ] I can explain when to use this library.

---

[← Python Libraries](../README.md) · [Practice Exercises →](../../06-Practice-Exercises/README.md)
