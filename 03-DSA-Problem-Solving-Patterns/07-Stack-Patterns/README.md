# 07 — Stack Patterns

[← Back to Patterns](../README.md)

Use last-in, first-out order to match pairs, evaluate expressions, or keep track of nested state.

## Definition

A stack stores items in last-in, first-out order. In problem solving, the pattern means pushing items that still need to be resolved and popping when the most recent item can be matched, combined or completed. Nested structures and unmatched items naturally map to a stack.

## Working principle

1. Choose what the stack will store: characters, numbers, nodes or indices.
2. Iterate through the input.
3. Push the current item, or pop and combine with the top when it completes a pair or operation.
4. At the end, check whether leftover items are valid.
5. Return the result built during the process or the final stack state.

## When to use it

- You need to validate nested or matching pairs, such as brackets.
- You need to evaluate a postfix expression.
- You need to undo the most recent action.
- You need the most recent unresolved item, as in a min-stack.
- You need to simulate recursion iteratively.

## How to recognize the pattern

- The problem mentions `valid parentheses`, `nested` or `matching`.
- The most recent item is the first one to be processed.
- An expression must be evaluated with operators and operands.
- The problem asks for the most recent minimum or maximum.
- A recursive solution would be easy, and an iterative one needs a stack.

## Common variations

- **Matching pairs:** push openings, pop on closings.
- **Expression evaluation:** push operands, pop two on an operator.
- **Min-stack:** keep a second stack of minimums.
- **Two stacks:** implement a queue or a browser history.
- **Monotonic stack:** keep values ordered; covered in the next pattern.

## Python implementation example

```python
def is_valid(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack
```

The complete runnable version, with several examples and assertions, is in [`examples.py`](examples.py). Run it with:

```bash
python3 examples.py
```

## Time and space complexity

**O(n)** time: each element is pushed and popped at most once. **O(n)** space in the worst case, for example when every character is an opening bracket. A min-stack uses O(n) extra space for the auxiliary stack.

## Common mistakes

- Popping from an empty stack without checking.
- Forgetting to verify that the stack is empty at the end.
- Reversing the operand order for subtraction and division in expression evaluation.
- Handling multi-digit numbers incorrectly in expression parsing.
- Using `pop(0)`, which is O(n) and turns the solution quadratic.

## Practice exercises

Solve these in the separate [LeetCode repository](https://github.com/rushabhbramhade/LeetCode), not here. Write one line of notes for each: which signal pointed to this pattern?

- Valid Parentheses
- Min Stack
- Evaluate Reverse Polish Notation
- Decode String
- Simplify Path
- Remove All Adjacent Duplicates in String
- Basic Calculator II

Then complete [`practice.py`](practice.py) without looking at `examples.py`.

## My notes

TODO: Write your own explanation. Include the problem that made the pattern click and the mistake you made first.

- [ ] I can explain the pattern without notes.
- [ ] I completed `practice.py`.
- [ ] I solved at least three practice problems.
- [ ] I can state the time and space complexity.

---

[← Binary Search](../06-Binary-Search/README.md) · [Monotonic Stack →](../08-Monotonic-Stack/README.md)
