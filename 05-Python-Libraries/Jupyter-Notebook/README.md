# Jupyter Notebook

[← Back to Python Libraries](../README.md)

Jupyter Notebook runs code in cells and keeps the output next to it. It is useful for exploration, but notebooks need discipline to stay reproducible.

## What you should learn

- Installing and launching JupyterLab
- Cells, kernels and execution order
- Markdown cells for explanations
- Common magics
- Keeping a notebook reproducible

## Key concepts

### Install and launch

```bash
python -m pip install jupyterlab
jupyter lab
```

Jupyter opens in the browser. A notebook is a `.ipynb` file containing code cells, Markdown cells and outputs.

### Cells and kernels

- **Code cell:** runs Python in the selected kernel.
- **Markdown cell:** documentation, headings, formulas and images.
- **Kernel:** the Python process executing the notebook.

The kernel keeps state between cells. Running cells out of order can produce results that cannot be reproduced later.

### Restart and run all

Before sharing or committing a notebook, use **Restart Kernel and Run All Cells**. If it fails, the notebook is not reproducible.

### Magics

```python
%timeit sum(range(1000))     # time a statement
%matplotlib inline           # display plots in the notebook
!pip list                     # run a shell command
```

### Notebook or script?

- Notebook: exploration, teaching, visual analysis.
- Script/module: reusable logic, tests, production code.

Move stable functions into a `.py` module and import them into the notebook. Do not leave important logic only in a notebook.

### Housekeeping

- Put imports in the first cell.
- Use Markdown headings to explain each section.
- Clear large outputs before committing.
- Keep data paths relative to the notebook.
- Record the package versions used.

## Example

This topic has no separate Python file. The commands and workflow are the lesson.

## Common mistakes

- Running cells out of order and assuming the notebook is reproducible.
- Leaving important functions only in a notebook.
- Committing huge outputs or sensitive data.
- Using absolute file paths that only work on one machine.
- Forgetting to record package versions.

## Practice

- Create a notebook that loads a CSV, cleans it and plots one chart.
- Restart the kernel and run all cells; fix anything that breaks.
- Move a repeated function into a `.py` file and import it.
- Export the notebook to HTML.

## My notes

TODO: Write a short summary of the API you used most and one thing that surprised you.

- [ ] I installed the library and imported it successfully.
- [ ] I ran and modified the example.
- [ ] I completed the practice tasks.
- [ ] I can explain when to use this library.

---

[← Python Libraries](../README.md) · [Practice Exercises →](../../06-Practice-Exercises/README.md)
