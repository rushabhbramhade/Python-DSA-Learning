# 07 — Mini Projects

[← Back to repository README](../README.md) · [Roadmap](../ROADMAP.md) · [Progress](../PROGRESS.md)

Projects turn isolated exercises into working software. Start with a project that is slightly smaller than you think you can finish, then extend it.

## Project folders

| Folder | Focus |
|--------|-------|
| [Python-Projects](Python-Projects/README.md) | CLI tools, files, OOP, APIs |
| [DSA-Applications](DSA-Applications/README.md) | Data structures applied to a real task |

## How to start a project

1. Choose one brief from the lists. Do not start three at once.
2. Write a one-paragraph goal and a list of features.
3. Build the smallest working version first.
4. Add one feature at a time, committing after each working change.
5. Write tests or a manual test checklist.
6. Write the project README last, when the design is clear.

## Project folder layout

```
project-name/
├── README.md
├── main.py
├── requirements.txt      # only if third-party packages are used
├── tests/                # optional but recommended
└── data/                 # small sample data only
```

Do not commit virtual environments, secrets, large datasets or generated output.

## Project README template

```markdown
# Project Name

## Goal
What problem does this project solve?

## Features
- Feature one
- Feature two

## How to run
Commands and requirements.

## Design notes
Why the data structures and modules were chosen.

## What I learned
One or two honest lessons.

## Known limitations
What is missing or fragile.
```

## Definition of done

- [ ] It runs from a clean checkout using the README instructions.
- [ ] Input is validated and errors are handled.
- [ ] The main logic is split into functions or classes, not one long script.
- [ ] At least a few tests or a manual test checklist exist.
- [ ] The README explains the design and limitations.
- [ ] I can explain every part of the code.
