"""Queue: FIFO operations with collections.deque."""

from collections import deque


class Queue:
    """A queue built on deque for O(1) operations at both ends."""

    def __init__(self):
        self._items = deque()

    def enqueue(self, value):
        self._items.append(value)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from an empty queue")
        return self._items.popleft()

    def front(self):
        if self.is_empty():
            raise IndexError("front of an empty queue")
        return self._items[0]

    def is_empty(self):
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)


queue = Queue()
queue.enqueue("ana")
queue.enqueue("bo")
queue.enqueue("cy")
print("front:", queue.front())
print("dequeue:", queue.dequeue())
print("dequeue:", queue.dequeue())
print("remaining:", len(queue))

# A simple scheduling simulation.
tasks = deque(["write notes", "solve problem", "review code"])
while tasks:
    task = tasks.popleft()
    print("working on:", task)

assert queue.is_empty() is False
assert queue.dequeue() == "cy"
assert queue.is_empty() is True

# TODO: implement a circular queue with a fixed-size list and two indices.
