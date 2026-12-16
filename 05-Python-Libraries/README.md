# 05 — Python Libraries for Data Science

[← Back to repository README](../README.md) · [Roadmap](../ROADMAP.md) · [Progress](../PROGRESS.md)

NumPy, Pandas, Matplotlib and Jupyter form the standard Python data stack. This section is an introduction, not a full data-science course. The goal is to load, inspect, transform and plot a small dataset confidently.

## Topics

| Library | What it is for |
|---------|----------------|
| [NumPy](NumPy/README.md) | Fast numerical arrays and vectorised operations |
| [Pandas](Pandas/README.md) | Tabular data, cleaning, grouping and joins |
| [Matplotlib](Matplotlib/README.md) | Charts and plots |
| [Jupyter Notebook](Jupyter-Notebook/README.md) | Interactive notebooks for exploration |

## Setup

These libraries are not part of the standard library. Install them in a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install numpy pandas matplotlib jupyterlab
```

The example files will not run until the packages are installed. That is expected.

## Order

1. NumPy: arrays, shapes and vectorisation.
2. Pandas: Series, DataFrame, filtering, `groupby`.
3. Matplotlib: line, bar and scatter plots.
4. Jupyter: put the three together in a notebook.

## What "done" looks like

- You can explain why vectorised NumPy code is faster than a Python loop.
- You can load a CSV, inspect it, clean missing values and group it.
- You can create a labelled plot and save it as an image.
- You can run and organise a Jupyter notebook.

## Next section

[06 — Practice Exercises →](../06-Practice-Exercises/README.md)
