# Async Programming

[← Back to Advanced Python](../README.md)

Async programming lets one thread switch between tasks while waiting for slow I/O. It improves throughput for network and file operations, but it does not speed up CPU-heavy code.

## What you should learn

- Concurrency versus parallelism
- The event loop and coroutines
- `async def`, `await` and `asyncio.run()`
- Running tasks concurrently with `asyncio.gather()`
- When async is the wrong tool

## Key concepts

### The idea

A normal function blocks while waiting for a network response. An async function can pause at an `await` and let the event loop run another task. When the response arrives, it resumes.

This is concurrency, not parallelism: one thread interleaves tasks. CPU-bound work still needs multiprocessing or a faster algorithm.

### Basic syntax

```python
import asyncio

async def fetch(name, delay):
    print("start", name)
    await asyncio.sleep(delay)
    print("end", name)
    return name

async def main():
    result = await fetch("a", 1)
    print(result)

asyncio.run(main())
```

`asyncio.run()` creates the event loop, runs the main coroutine and closes the loop.

### Concurrent tasks

```python
async def main():
    results = await asyncio.gather(
        fetch("a", 1),
        fetch("b", 1),
        fetch("c", 1),
    )
    print(results)
```

All three tasks wait at the same time, so the total is about one second instead of three.

### Common async operations

```python
await asyncio.sleep(1)
await asyncio.wait_for(task, timeout=5)
await asyncio.gather(task1, task2)
```

Libraries such as `aiohttp` and `httpx` provide async HTTP clients. Database drivers often have async versions too.

### Do not block the loop

```python
async def bad():
    time.sleep(5)        # blocks every task
    await asyncio.sleep(5)  # yields to other tasks
```

Blocking calls such as `time.sleep`, heavy computation or synchronous file I/O stop the event loop. Use `asyncio.to_thread()` for blocking library calls when necessary.

### When to use async

- Many network requests
- Web servers and chat applications
- Reading many files or database rows
- Waiting on APIs

### When not to use it

- CPU-bound work such as image processing or number crunching
- Small scripts where a simple synchronous version is clearer
- Code that uses blocking libraries throughout

For CPU-bound work, use `multiprocessing` or optimise the algorithm.

## Example

Open [`examples.py`](examples.py), predict the output, then run it:

```bash
python3 examples.py
```

## Common mistakes

- Calling an async function without `await`, which returns a coroutine object.
- Using `time.sleep` inside async code and blocking the event loop.
- Expecting async to speed up CPU-bound work.
- Forgetting to handle timeouts and cancelled tasks.

## Practice

- Run three simulated requests sequentially and then with `gather`; compare the time.
- Add a timeout to a task and handle `asyncio.TimeoutError`.
- Explain why async is useful for a web server but not for image resizing.
- Rewrite a blocking sleep as `await asyncio.sleep`.

## My notes

TODO: Write your own summary. Note the situations where this feature helped and where it made the code harder to read.

- [ ] I can explain this topic without looking at my notes.
- [ ] I ran and modified the example.
- [ ] I completed the practice tasks.

---

[← Advanced Python](../README.md) · [DSA Fundamentals →](../../02-DSA-Fundamentals/README.md)
