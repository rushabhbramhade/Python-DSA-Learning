# 01 — Advanced Python

[← Back to repository README](../README.md) · [Roadmap](../ROADMAP.md) · [Progress](../PROGRESS.md)

These topics make Python code shorter, clearer and more memory-efficient. They are not required to start DSA, but they appear constantly in professional code and in library source code.

## Topics

| Topic | Why it matters |
|-------|----------------|
| [Iterators and Generators](Iterators-and-Generators/README.md) | Process large or infinite data lazily |
| [Decorators](Decorators/README.md) | Add logging, timing, caching or checks without changing a function |
| [Lambda, Map and Filter](Lambda-and-Map-Filter/README.md) | Short function values and functional-style pipelines |
| [Comprehensions](Comprehensions/README.md) | Build collections in one readable expression |
| [Virtual Environments](Virtual-Environments/README.md) | Keep project dependencies isolated and reproducible |
| [Async Programming](Async-Programming/README.md) | Handle many I/O-bound tasks concurrently |

## How to study this section

1. Start with comprehensions and lambda; they are the easiest and appear everywhere.
2. Move to iterators and generators, then decorators.
3. Learn virtual environments before installing any third-party package.
4. Study async last; it only helps with I/O-bound work.

## What "done" looks like

- You can explain the difference between an iterable and an iterator.
- You can write a generator that reads a file lazily.
- You can write a decorator with and without arguments.
- You can create a virtual environment and freeze its dependencies.
- You know that `async` does not make CPU-heavy code faster.

## Next section

[02 — DSA Fundamentals →](../02-DSA-Fundamentals/README.md)
