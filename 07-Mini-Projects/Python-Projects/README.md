# Python Projects

[← Back to Mini Projects](../README.md)

Pick one brief, build it in its own folder, and write the project README using the template in the parent section. These are starting points, not full specifications.

## 1. Number guessing game

**Goal:** The computer picks a random number between 1 and 100; the player guesses until correct.

**Features**

- Tell the player whether the guess is too high or too low.
- Count attempts and keep the best score in a file.
- Validate input and handle non-numbers.
- Offer a replay option.

**Concepts:** `random`, `while`, functions, exceptions, file persistence.

**Stretch:** difficulty levels, a hint that narrows the range, a two-player mode.

---

## 2. Command-line to-do list

**Goal:** Manage tasks from the terminal with persistent storage.

**Features**

- Add, list, complete and delete tasks.
- Store tasks in JSON with an ID, text, done flag and created date.
- Filter by all, open or done.
- Handle a missing or corrupted data file gracefully.

**Concepts:** `argparse` or a simple menu, JSON, file handling, OOP.

**Stretch:** priorities, due dates, search, export to CSV.

---

## 3. Password generator

**Goal:** Generate strong passwords with configurable rules.

**Features**

- Choose length and whether to include letters, digits and symbols.
- Guarantee at least one character from each selected group.
- Reject impossible configurations such as length 3 with four required groups.
- Optionally generate a passphrase from a small word list.

**Concepts:** `secrets`, `string`, validation, functions.

**Stretch:** estimate entropy, copy to clipboard, check against a list of common passwords.

---

## 4. File organiser

**Goal:** Sort files in a folder into subfolders by extension.

**Features**

- Preview the moves before applying them (`--dry-run`).
- Create target folders such as `images/`, `documents/`, `audio/`.
- Handle name collisions by renaming.
- Log every move and support an undo file.

**Concepts:** `pathlib`, `shutil`, `argparse`, logging, error handling.

**Stretch:** sort by date, ignore hidden files, a configuration file for custom categories.

**Safety:** Test on a temporary folder, never on your home directory.

---

## 5. Expense tracker

**Goal:** Record expenses and summarise spending.

**Features**

- Add an expense with date, category, amount and note.
- List expenses and filter by month or category.
- Show totals per category and a monthly total.
- Store data in CSV or SQLite.
- Handle invalid amounts and dates.

**Concepts:** data modelling, CSV/SQLite, grouping, formatting.

**Stretch:** budget limits with warnings, a simple text chart, export a report.

---

## 6. Weather CLI

**Goal:** Fetch a weather forecast for a city from a public API.

**Features**

- Accept a city name as an argument.
- Fetch data with `urllib` or `requests` and handle network errors.
- Print temperature, condition and a short forecast.
- Cache the last response to avoid repeated calls.
- Never hardcode an API key; read it from an environment variable.

**Concepts:** HTTP, JSON, environment variables, caching, error handling.

**Stretch:** multiple cities, unit conversion, a simple plot of the forecast.
