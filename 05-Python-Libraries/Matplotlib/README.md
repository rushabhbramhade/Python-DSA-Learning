# Matplotlib

[← Back to Python Libraries](../README.md)

Matplotlib turns data into charts. A clear plot has labelled axes, a title, a legend when needed, and a size that fits its purpose.

## What you should learn

- Figures and axes
- Line, bar, scatter and histogram plots
- Labels, titles, legends and limits
- Subplots
- Saving figures

## Key concepts

### Basic plot

```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4]
y = [1, 4, 9, 16]

plt.plot(x, y)
plt.title("Squares")
plt.xlabel("x")
plt.ylabel("x squared")
plt.show()
```

`plot()` draws a line. Use `scatter()` for individual points and `bar()` for categories.

### Figure and axes

```python
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(x, y, label="squares")
ax.set_title("Squares")
ax.set_xlabel("x")
ax.set_ylabel("x squared")
ax.legend()
plt.show()
```

The object-oriented API (`fig, ax`) is clearer than the global `plt` API once there is more than one plot.

### Subplots

```python
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
axes[0].plot(x, y)
axes[1].bar(x, y)
plt.tight_layout()
plt.show()
```

### Saving

```python
fig.savefig("squares.png", dpi=150, bbox_inches="tight")
```

Call `savefig` before `show`; `show` can clear the figure in some environments.

### Chart choice

- Line: change over time or a continuous relationship.
- Bar: compare categories.
- Scatter: relationship between two numeric variables.
- Histogram: distribution of one variable.

Always label the axes and include units. A chart without labels is a decoration, not communication.

## Example

Open [`examples.py`](examples.py), install the dependency, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Forgetting to label axes and units.
- Calling `savefig` after `show` and getting a blank image.
- Plotting too many categories on one chart.
- Using a line chart for unordered categories.
- Ignoring `tight_layout()`, so labels overlap.

## Practice

- Plot a line chart of monthly expenses with labels and a legend.
- Create a bar chart from a dictionary of categories.
- Make a 2×2 grid of four different chart types.
- Save a figure as PNG and verify the file exists.

## My notes

TODO: Write a short summary of the API you used most and one thing that surprised you.

- [ ] I installed the library and imported it successfully.
- [ ] I ran and modified the example.
- [ ] I completed the practice tasks.
- [ ] I can explain when to use this library.

---

[← Python Libraries](../README.md) · [Practice Exercises →](../../06-Practice-Exercises/README.md)
