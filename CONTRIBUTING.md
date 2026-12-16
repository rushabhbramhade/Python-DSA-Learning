# Repository Conventions

[← Back to README](README.md)

This is a personal learning repository, but it should still be consistent and easy to navigate. These are the rules I follow when adding notes, code or projects.

## Definition of done for a topic

A topic is complete only when all of these are true:

- [ ] I read the topic README and any linked resources.
- [ ] I ran `examples.py` and understood every line.
- [ ] I changed the example or wrote my own version without copying.
- [ ] I completed the practice tasks.
- [ ] I wrote a short summary in the `My notes` section.
- [ ] I can explain the topic and its complexity without notes.
- [ ] I ticked the topic in [PROGRESS.md](PROGRESS.md).

## Notes

- Write in my own words. Short and correct beats long and copied.
- Explain *why*, not only *what*.
- Record mistakes and how I fixed them; they are the most useful notes later.
- Use `TODO:` for anything not written yet instead of leaving a fake summary.
- Keep one topic per README. Do not mix unrelated ideas.
- Use relative links between files so they work on GitHub and locally.

## Code

- Target Python 3.9 or newer.
- Follow PEP 8: 4-space indentation, `snake_case` for functions and variables, `PascalCase` for classes.
- Prefer clear names over short names.
- Add a docstring to public functions and a comment only where the reason is not obvious.
- Include a small `if __name__ == "__main__":` block or asserts so the file can be run.
- Do not add a dependency for something the standard library already does.
- Do not paste solutions from other repositories. Write the implementation myself.

## Practice files

- Name practice files after the exercise, for example `01_temperature_converter.py`.
- Keep the problem statement as a comment at the top.
- Add at least three test cases, including an edge case.
- Never delete a failed attempt immediately; add a short note about why it failed.

## Projects

Each project gets its own folder with:

- `README.md` — goal, features, how to run, what I learned.
- `main.py` or a package folder.
- `requirements.txt` only if third-party packages are used.
- Tests or a short manual test checklist.

## Commits

Use short, clear messages:

```text
docs: add two pointers notes
feat: implement linked list with tests
fix: handle empty input in word counter
chore: add gitignore for virtual environments
```

One logical change per commit. Do not commit virtual environments, `__pycache__`, secrets or large data files.

## Branches

- `main` stays readable.
- Use a branch for larger notes or projects: `notes/two-pointers`, `project/expense-tracker`.
- Merge back when the work is understandable and tested.

## What not to add

- LeetCode solution folders or copied solutions.
- Fake completion claims.
- Hundreds of generated exercises without explanations.
- Placeholder files that contain only a title.
- Large datasets or generated files that can be recreated.

## Review checklist before pushing

- [ ] All relative links open.
- [ ] All Python examples run.
- [ ] Markdown renders correctly.
- [ ] `PROGRESS.md` reflects reality.
- [ ] No secrets, virtual environments or cache files are staged.
