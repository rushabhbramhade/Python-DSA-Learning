# Virtual Environments

[← Back to Advanced Python](../README.md)

A virtual environment is a private Python installation for one project. It keeps dependencies and versions separate so two projects cannot break each other.

## What you should learn

- Why global installs cause conflicts
- Creating and activating a virtual environment
- Installing packages with `python -m pip`
- Freezing dependencies to `requirements.txt`
- What to commit and what to ignore

## Key concepts

### The problem

Project A needs `requests==2.28`, project B needs `requests==2.31`. If both use the system Python, installing one version breaks the other. A virtual environment gives each project its own package folder.

### Create

```bash
cd my-project
python3 -m venv .venv
```

This creates a `.venv/` folder containing a copy of the Python executable and its own `site-packages`.

### Activate

macOS or Linux:

```bash
source .venv/bin/activate
```

Windows (PowerShell):

```powershell
.venv\Scripts\Activate.ps1
```

Windows (cmd):

```bat
.venv\Scripts\activate.bat
```

After activation the prompt usually starts with `(.venv)`. Check which interpreter is being used:

```bash
which python
python --version
```

### Install and freeze

```bash
python -m pip install requests
python -m pip freeze > requirements.txt
```

Use `python -m pip` rather than plain `pip`; it guarantees the package goes into the active interpreter.

Recreate the environment elsewhere:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Leave and remove

```bash
deactivate
rm -rf .venv
```

Deleting the folder removes the environment. It can always be recreated from `requirements.txt`.

### What to commit

- Commit `requirements.txt`.
- Ignore `.venv/` (it is already in `.gitignore`).
- Do not commit installed packages.

### Common workflow

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Example

This topic has no separate Python file. The commands are the lesson; practise them in a scratch project outside this repository.

## Common mistakes

- Installing packages globally and wondering why another project breaks.
- Forgetting to activate the environment before installing.
- Committing the `.venv` folder to Git.
- Using plain `pip`, which may point to a different interpreter.

## Practice

- Create a virtual environment for a scratch project and activate it.
- Install one package, freeze it, delete the environment, and recreate it from the file.
- Check `which python` before and after activation.
- Add `.venv/` to `.gitignore` in a test project.

## My notes

TODO: Write your own summary. Note the situations where this feature helped and where it made the code harder to read.

- [ ] I can explain this topic without looking at my notes.
- [ ] I ran and modified the example.
- [ ] I completed the practice tasks.

---

[← Advanced Python](../README.md) · [DSA Fundamentals →](../../02-DSA-Fundamentals/README.md)
