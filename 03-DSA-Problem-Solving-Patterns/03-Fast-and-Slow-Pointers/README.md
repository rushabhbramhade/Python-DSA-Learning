# 03 — Fast and Slow Pointers

[← Back to Patterns](../README.md)

Two pointers move at different speeds, allowing cycle detection and middle finding with constant extra space.

## Definition

Fast and slow pointers (also called Floyd's tortoise and hare) traverse a sequence with different step sizes. The slow pointer moves one step at a time; the fast pointer moves two. If the sequence contains a cycle, the fast pointer eventually meets the slow one.

## Working principle

1. Start both pointers at the head or first element.
2. Advance slow by one step and fast by two steps.
3. If fast reaches the end, there is no cycle.
4. If fast and slow meet, a cycle exists.
5. To find the cycle start, reset one pointer to the head and move both one step until they meet again.

## When to use it

- You need to detect a cycle in a linked list or a number sequence.
- You need the middle node without knowing the length.
- You need the k-th node from the end in one pass.
- You want O(1) extra space instead of a visited set.
- The problem involves a repeated transformation, such as digit squares.

## How to recognize the pattern

- The input is a linked list and the question mentions a cycle.
- The problem asks for the middle or a position relative to the end.
- A visited set would solve it but uses O(n) memory.
- The process repeats, such as `n -> sum of squares of digits`.
- The phrase `constant space` appears.

## Common variations

- **Cycle detection:** fast moves two steps until it meets slow or reaches None.
- **Middle node:** slow ends at the middle when fast reaches the end.
- **Cycle start:** after the meeting, reset one pointer to the head and move both one step.
- **k-th from end:** start fast k steps ahead, then move both until fast ends.
- **Palindrome list:** find the middle, reverse the second half, compare.

## Python implementation example

```python
def has_cycle(head):
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
```

The complete runnable version, with several examples and assertions, is in [`examples.py`](examples.py). Run it with:

```bash
python3 examples.py
```

## Time and space complexity

**O(n)** time: the fast pointer traverses the list at most twice. **O(1)** extra space, because only two references are stored. This is the main advantage over a visited set.

## Common mistakes

- Dereferencing `fast.next.next` without checking `fast` and `fast.next`.
- Forgetting that an even-length list has two middle nodes; choose a convention.
- Using `==` to compare nodes when identity (`is`) is intended.
- Not resetting a pointer when finding the cycle start.
- Assuming the pointers must meet at the cycle start; they meet inside the cycle.

## Practice exercises

Solve these in the separate [LeetCode repository](https://github.com/rushabhbramhade/LeetCode), not here. Write one line of notes for each: which signal pointed to this pattern?

- Linked List Cycle
- Middle of the Linked List
- Happy Number
- Palindrome Linked List
- Find the Duplicate Number
- Remove Nth Node From End of List
- Linked List Cycle II

Then complete [`practice.py`](practice.py) without looking at `examples.py`.

## My notes

TODO: Write your own explanation. Include the problem that made the pattern click and the mistake you made first.

- [ ] I can explain the pattern without notes.
- [ ] I completed `practice.py`.
- [ ] I solved at least three practice problems.
- [ ] I can state the time and space complexity.

---

[← Sliding Window](../02-Sliding-Window/README.md) · [Prefix Sum →](../04-Prefix-Sum/README.md)
