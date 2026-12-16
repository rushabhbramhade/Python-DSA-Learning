"""Async programming: coroutines and concurrent tasks."""

import asyncio
import time


async def fetch(name, delay):
    """Pretend to fetch data that takes `delay` seconds."""
    print(f"start {name}")
    await asyncio.sleep(delay)
    print(f"end {name}")
    return f"{name} result"


async def main():
    start = time.perf_counter()

    # Sequential: each await waits for the previous task.
    first = await fetch("one", 0.3)
    second = await fetch("two", 0.3)
    sequential = time.perf_counter() - start
    print("results:", first, second)
    print(f"sequential time: {sequential:.2f}s")

    start = time.perf_counter()

    # Concurrent: both tasks wait at the same time.
    results = await asyncio.gather(
        fetch("three", 0.3),
        fetch("four", 0.3),
    )
    concurrent = time.perf_counter() - start
    print("results:", results)
    print(f"concurrent time: {concurrent:.2f}s")


if __name__ == "__main__":
    asyncio.run(main())

# TODO: add a timeout with asyncio.wait_for and handle asyncio.TimeoutError.
