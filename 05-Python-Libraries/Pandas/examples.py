"""Pandas basics: DataFrame, filtering, grouping and missing values."""

import pandas as pd

data = {
    "name": ["Ana", "Bo", "Cy", "Di", "Eli"],
    "department": ["eng", "eng", "sales", "sales", "eng"],
    "salary": [120, 100, 90, None, 110],
    "years": [5, 3, 4, 2, 6],
}
df = pd.DataFrame(data)

print("shape:", df.shape)
print("columns:", list(df.columns))
print(df.head())

print("missing salaries:", df["salary"].isna().sum())

# Fill missing values with the department median.
df["salary"] = df.groupby("department")["salary"].transform(
    lambda column: column.fillna(column.median())
)
print(df)

engineers = df[df["department"] == "eng"]
print("engineers:", engineers["name"].tolist())

averages = df.groupby("department")["salary"].mean()
print("average salary by department:")
print(averages)

df["senior"] = df["years"] >= 5
print(df[["name", "senior"]])

assert df.shape[0] == 5
assert df["salary"].isna().sum() == 0
assert set(df["department"]) == {"eng", "sales"}
assert not bool(df.loc[df["name"] == "Di", "senior"].iloc[0])

# TODO: read a CSV, drop rows with missing target values, and summarise by a category.
