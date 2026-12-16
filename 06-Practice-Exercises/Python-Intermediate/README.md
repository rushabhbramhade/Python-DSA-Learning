# Python Intermediate — Exercises

[← Back to Practice Exercises](../README.md)

These exercises assume you are comfortable with functions, lists, dictionaries and classes. Each one should become a small, runnable file with tests or a clear manual test checklist.

## Exercises

### 1. File word counter

Read a text file and print the number of lines, words and characters. Handle a missing file with a friendly message instead of a traceback.

**Practice:** file handling, exceptions, `pathlib`.

### 2. CSV score summary

Read a CSV with `name,score` columns. Print the average score, the highest scorer and the number of scores below 60. Use the `csv` module, not `split(",")`.

**Practice:** CSV, dictionaries, aggregation.

### 3. Bank account class

Create a `BankAccount` class with `deposit`, `withdraw`, `balance` and a transaction history. Raise clear exceptions for invalid amounts and insufficient funds. Add a `SavingsAccount` subclass with interest.

**Practice:** OOP, inheritance, exceptions.

### 4. Timing decorator

Write a decorator that prints how long a function takes. Apply it to a slow function and to a recursive function. Use `functools.wraps`.

**Practice:** decorators, closures, `time.perf_counter`.

### 5. Lazy log reader

Write a generator that yields non-empty lines from a large log file without loading the whole file. Count how many lines contain the word `ERROR`.

**Practice:** generators, files, lazy evaluation.

### 6. JSON settings loader

Read a JSON settings file. Provide defaults for missing keys and validate that `port` is an integer between 1 and 65535. Write a small test with a temporary file.

**Practice:** `json`, `pathlib`, validation, exceptions.

### 7. Retry helper

Write a function that retries an operation up to three times with a short delay, and re-raises the last error if all attempts fail. Test it with an operation that succeeds on the third attempt.

**Practice:** exceptions, loops, functions as arguments.

### 8. Comprehension pipeline

Given a list of dictionaries representing people, build:

- a list of names of adults,
- a dictionary of name to age,
- a set of unique cities,
- a generator of emails.

Use comprehensions and explain when a loop would be clearer.

**Practice:** comprehensions, collections.

### 9. Local module

Create a `text_utils.py` module with `clean`, `word_count` and `is_palindrome`. Add a `main()` function and a `__main__` guard. Import it from a separate `app.py`.

**Practice:** modules, `__name__`, imports.

### 10. Command-line inventory

Build a CLI inventory manager with `argparse` and JSON persistence. Support `add`, `list`, `remove` and `total`. Keep the data in a file next to the script.

**Practice:** `argparse`, JSON, file handling, functions.

## Reflection

For each exercise, write down:

- the design decision you are least sure about,
- one thing you would test if this were used by someone else,
- one simplification you could make.
